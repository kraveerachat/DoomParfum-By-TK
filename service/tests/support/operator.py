"""Simulated operator for the disposable database (test-only; U03 r7 §5A R1 to R8, W-R7; U03-T08, T45, T47
I-ROT). It never runs against a live server: it uses the dbharness Cluster, whose isolation guard refuses any
cluster but this run's disposable one. NOT the C-PROV operator procedure (that stays separately owned).

S2 direction D3 — W-R7 with controlled configuration stability. IV-1 (PostgreSQL 16.16) showed that an
in-flight authentication keeps the `authentication_timeout` in force when its backend started, so the value
read at t_N alone does not bound authentications already in progress. The fence bound used here is

    B = max(t_N + V_N, L + V_max)

  t_N    the server time observed right after the latest effective transition to NOLOGIN (W-R7 (i));
  V_N    `authentication_timeout` read from the server at t_N (W-R7 (ii));
  L      `pg_conf_load_time()` read at t_N on a NEW connection (the postmaster's last configuration load);
         every authentication that started after L used V_N, so it ends by t_N + V_N;
  V_max  the server-reported upper limit of the setting (`pg_settings.max_val`, unit `s`), not a remembered
         or historical value: an authentication that started before L ended by L + V_max.

Stability is checked on every fence check: if `pg_conf_load_time()` changes during the window, the count
restarts and B becomes max(B, L' + V_max'). If any of t_N, V_N, L or V_max cannot be read and validated, or B
lies beyond the operator's wait budget, the fence is NOT established: the LOGIN stays NOLOGIN, the activation
record stays DISABLED (quarantine) and the ledger records why. A check counts only if t > B (strict; W-R7 (iii));
two consecutive counted zero checks complete R7 (W-R7 (iv)); any backend found is terminated (T2) and the count
restarts. All times are server times (clock_timestamp()), so no client/server clock mapping is assumed.
"""
from __future__ import annotations

import datetime
import json
import os
import time
from dataclasses import asdict, dataclass, field

from psycopg import sql

from service.tests.support.pgwire import scram_verifier


class FenceUnestablished(Exception):
    """The W-R7 bound cannot be established (or would exceed the wait budget): the binding stays disabled."""


class RotationRefused(Exception):
    pass


FACTS_SQL = ("SELECT clock_timestamp(), pg_conf_load_time(), current_setting('authentication_timeout'),"
             " s.max_val, s.unit FROM pg_settings s WHERE s.name = 'authentication_timeout'")


@dataclass
class Anchor:
    login: str
    kind: str                 # creation | R1 | R8_return
    t_n: datetime.datetime
    v_n_s: int
    l_load: datetime.datetime
    v_max_s: int
    bound: datetime.datetime
    history: list = field(default_factory=list)

    def public(self) -> dict:
        d = asdict(self)
        d.pop("login")
        return {k: (v.isoformat() if isinstance(v, datetime.datetime) else v) for k, v in d.items()}


def _seconds(setting: str) -> int:
    if not setting.endswith("s") or not setting[:-1].isdigit():
        raise FenceUnestablished("authentication_timeout not in whole seconds")
    return int(setting[:-1])


def counted(t: datetime.datetime, bound: datetime.datetime) -> bool:
    """W-R7 (iii) with the D3 bound: strictly after B."""
    return t > bound


class Operator:
    def __init__(self, cluster, ledger_path: str, *, max_wait_s: float = 30.0, interval_s: float = 0.3,
                 fault: str | None = None) -> None:
        self.cl = cluster
        self.ledger_path = ledger_path
        self.max_wait_s = max_wait_s
        self.interval_s = interval_s
        self.fault = fault        # test-only fault injection: conf_load_unreadable | unit_mismatch | max_unreadable
        self.checks: list = []

    # -- ledger (append-only; written before any ACTIVE record, §5A currency fence item 3) -------------------
    def ledger(self, **entry) -> str:
        entry["at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        line = json.dumps(entry, sort_keys=True, default=str)
        with open(self.ledger_path, "a", encoding="utf-8") as fh:
            fh.write(line + "\n")
        return f"ledger:{entry['step']}-{sum(1 for _ in open(self.ledger_path, encoding='utf-8'))}"

    def ledger_entries(self, login: str | None = None) -> list:
        if not os.path.exists(self.ledger_path):
            return []
        rows = [json.loads(x) for x in open(self.ledger_path, encoding="utf-8")]
        return [r for r in rows if login is None or r.get("login") == login]

    def highest_generation(self, login: str) -> int:
        return max([r.get("generation", 0) for r in self.ledger_entries(login)] or [0])

    # -- server facts ----------------------------------------------------------------------------------------
    def facts(self):
        with self.cl.admin() as c:   # a NEW connection: pg_conf_load_time() is then the postmaster's last load
            now, load, setting, max_val, unit = c.execute(FACTS_SQL).fetchone()
        if self.fault == "conf_load_unreadable":
            load = None
        if self.fault == "unit_mismatch":
            unit = "ms"
        if self.fault == "max_unreadable":
            max_val = None
        if load is None or not isinstance(load, datetime.datetime):
            raise FenceUnestablished("pg_conf_load_time unreadable")
        if unit != "s" or max_val is None or not str(max_val).isdigit():
            raise FenceUnestablished("authentication_timeout maximum not verifiable")
        return now, load, _seconds(setting), int(max_val)

    def anchor(self, login: str, kind: str) -> Anchor:
        t_n, load, v_n, v_max = self.facts()
        if load > t_n:
            raise FenceUnestablished("configuration loaded after t_N was observed")
        bound = max(t_n + datetime.timedelta(seconds=v_n), load + datetime.timedelta(seconds=v_max))
        a = Anchor(login, kind, t_n, v_n, load, v_max, bound)
        self.ledger(step="anchor", login=login, kind=kind, t_n=t_n, v_n_s=v_n, conf_load=load, v_max_s=v_max,
                    bound=bound)
        return a

    # -- steps -----------------------------------------------------------------------------------------------
    def set_login(self, login: str, can_login: bool) -> None:
        with self.cl.admin() as c:
            c.execute(sql.SQL("ALTER ROLE {} " + ("LOGIN" if can_login else "NOLOGIN")).format(sql.Identifier(login)))

    def nologin(self, login: str, kind: str) -> Anchor:
        self.set_login(login, False)                         # R1 (a) / R8 return
        return self.anchor(login, kind)

    def rotate_secret(self, login: str, secret: str, generation: int) -> None:
        if generation <= self.highest_generation(login):
            raise RotationRefused("a re-enable needs a credential generation above the ledger's highest")
        with self.cl.admin() as c:                           # R5 while NOLOGIN
            if c.execute("SELECT rolcanlogin FROM pg_roles WHERE rolname=%s", (login,)).fetchone()[0]:
                raise RotationRefused("R5 only while NOLOGIN")
            c.execute(sql.SQL("ALTER ROLE {} PASSWORD {}").format(sql.Identifier(login),
                                                                   sql.Literal(scram_verifier(secret))))
        self.ledger(step="R5", login=login, generation=generation)

    def fence(self, login: str, a: Anchor) -> list:
        """R7 under W-R7 with the D3 bound. Raises FenceUnestablished (binding stays disabled)."""
        checks, consecutive = [], 0
        started = time.monotonic()
        while consecutive < 2:
            # Reload detection runs before the budget check, so a reload in the window is always recorded
            # (history + ledger) even when the fence is then refused.
            with self.cl.admin() as c:
                t, load = c.execute("SELECT clock_timestamp(), pg_conf_load_time()").fetchone()
                can = c.execute("SELECT rolcanlogin FROM pg_roles WHERE rolname=%s", (login,)).fetchone()[0]
                pids = [r[0] for r in c.execute("SELECT pid FROM pg_stat_activity WHERE usename=%s", (login,))]
                if self.fault == "conf_load_unreadable":
                    load = None
                if load is None:
                    raise FenceUnestablished("pg_conf_load_time unreadable during the window")
                if can:
                    raise FenceUnestablished("LOGIN re-enabled during the window: the anchor is void")
                if load != a.l_load:                         # configuration reloaded during the window
                    _, l2, v2, vmax2 = self.facts()
                    a.history.append({"reload_at": l2.isoformat(), "v_s": v2})
                    a.l_load = l2
                    a.bound = max(a.bound, t + datetime.timedelta(seconds=v2), l2 + datetime.timedelta(seconds=vmax2))
                    consecutive = 0
                    checks.append({"t": t.isoformat(), "event": "reload_restart"})
                    self.ledger(step="R7_reload_restart", login=login, conf_load=l2, bound=a.bound)
                    continue
                if a.bound > a.t_n + datetime.timedelta(seconds=self.max_wait_s):
                    self.ledger(step="R7_unestablished", login=login, bound=a.bound, reason="bound beyond wait budget")
                    raise FenceUnestablished("bound beyond the operator wait budget")
                for pid in pids:
                    c.execute("SELECT pg_terminate_backend(%s, 1000)", (pid,))   # T2 termination
            ok = counted(t, a.bound)
            zero = not pids
            checks.append({"t_minus_tN_s": round((t - a.t_n).total_seconds(), 3), "zero": zero, "counted": ok,
                           "terminated": len(pids)})
            consecutive = consecutive + 1 if (ok and zero) else 0
            if time.monotonic() - started > self.max_wait_s + 5:
                raise FenceUnestablished("wait budget exhausted")
            if consecutive < 2:
                time.sleep(self.interval_s)
        self.ledger(step="R7", login=login, checks=len(checks), bound=a.bound)
        self.checks = checks
        return checks

    def reenable(self, login: str, new_secret: str, old_secret: str | None, generation: int, *,
                 interrupt: bool = False) -> dict:
        """R8 (a) LOGIN, (b) old refused / new succeeds; any ambiguity → NOLOGIN at once (R-k)."""
        self.set_login(login, True)
        if interrupt:
            return {"interrupted": True}
        probe = {}
        if old_secret is not None:
            try:
                self.cl.connect_as(login, old_secret).close()
                probe["old"] = "accepted"
            except Exception:  # noqa: BLE001
                probe["old"] = "refused"
        else:
            probe["old"] = "no earlier secret"
        try:
            self.cl.connect_as(login, new_secret).close()
            probe["new"] = "accepted"
        except Exception:  # noqa: BLE001
            probe["new"] = "refused"
        if probe["old"] == "accepted" or probe["new"] != "accepted":
            self.set_login(login, False)                     # R-k: back to NOLOGIN at once
            self.ledger(step="R8_ambiguous", login=login, generation=generation)
            raise RotationRefused("ambiguous R8 probe")
        ref = self.ledger(step="R8", login=login, generation=generation, probe=probe)
        return {"probe": probe, "ledger_ref": ref}

    def quarantine(self, login: str) -> None:
        self.set_login(login, False)
        self.ledger(step="quarantine", login=login)

    def is_nologin(self, login: str) -> bool:
        with self.cl.admin() as c:
            return not c.execute("SELECT rolcanlogin FROM pg_roles WHERE rolname=%s", (login,)).fetchone()[0]

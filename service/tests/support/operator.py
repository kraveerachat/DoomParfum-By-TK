"""Simulated operator for the disposable database (test-only; U03 r7 §5A R1 to R8, W-R7; U03-T08, T36, T45,
T47 I-ROT). It never runs against a live server: it uses the dbharness Cluster, whose isolation guard refuses
any cluster but this run's disposable one. NOT the C-PROV operator procedure (that stays separately owned).

Three R7 rules are implemented, and every test names the one it runs under:

* ``r7`` (ACCEPTED, U03 r7 §5A W-R7 as written): bound B = t_N + V_N, V_N = `authentication_timeout` read at
  t_N; a zero-backend check counts only if t > B; two consecutive counted checks complete R7.
* ``d3_s2`` (EXPERIMENTAL, the S2 alternative, superseded): B = max(t_N + V_N, L + V_max) with L =
  `pg_conf_load_time()` and V_max = `pg_settings.max_val`; a reload in the window restarts the count. Kept so
  that the S2 evidence stays reproducible.
* ``a1`` (EXPERIMENTAL, proposed Amendment A1, NOT EFFECTIVE): the strict boundary t > t_N + V_N is kept, and
  in addition the **startup set** S_N is captured at t_N: every backend process that holds a `virtualxid`
  lock in `pg_locks` but is not yet reported in `pg_stat_activity` (PostgreSQL 16.16 `InitPostgres` starts
  its transaction before authentication and reports the backend only after the post-authentication steps).
  A check counts only if no member of S_N is still unreported, and no backend of the LOGIN exists. Members of
  S_N are never terminated by the operator (no cross-subject interruption); a member that reports as the
  LOGIN is a backend of the LOGIN and is terminated (T2). If S_N does not drain within the wait budget, the
  fence is not established and the binding stays disabled (quarantine).

S3 findings (see test_db_wr7_amendment.py; PostgreSQL REL_16_16 source): a backend whose `rolcanlogin` check
passed stays unreported in `pg_stat_activity` until `pgstat_bestart`. On the normal path that window ends by
authentication start + `authentication_timeout`: `disable_timeout()` leaves the authentication SIGALRM armed
(timeout.c), and it interrupts the client-requested `post_auth_delay` sleep (`pg_usleep` = `nanosleep(&d, NULL)`,
pgsleep.c, not resumed). The window is NOT bounded by `authentication_timeout` when (i) the value was reduced
while the authentication was in flight (the alarm keeps the old value), or (ii) the backend waits on the
untimed database lock (`LockSharedObject`, after the `rolcanlogin` check) past the alarm, after which the
`post_auth_delay` sleep runs in full (PGC_BACKEND, up to 2147 s). No bound built only from
`authentication_timeout` (``r7`` or ``d3_s2``) covers (ii).

All times are server times (clock_timestamp()), so no client/server clock mapping is assumed.
"""
from __future__ import annotations

import datetime
import json
import os
import time
from dataclasses import asdict, dataclass, field

from psycopg import sql

from service.tests.support.pgwire import scram_verifier

RULES = ("r7", "d3_s2", "a1")


class FenceUnestablished(Exception):
    """The W-R7 fence cannot be established (or would exceed the wait budget): the binding stays disabled."""


class RotationRefused(Exception):
    pass


FACTS_SQL = ("SELECT clock_timestamp(), pg_conf_load_time(), current_setting('authentication_timeout'),"
             " s.max_val, s.unit FROM pg_settings s WHERE s.name = 'authentication_timeout'")
# Read pg_locks FIRST, then pg_stat_activity (separate statements): a backend that reports between the two
# reads appears in both and is then handled as a reported backend; the reverse order could miss it.
LOCKS_SQL = "SELECT DISTINCT pid FROM pg_locks WHERE locktype = 'virtualxid' AND pid IS NOT NULL"
REPORTED_SQL = "SELECT pid, usename::text FROM pg_stat_activity"


@dataclass
class Anchor:
    login: str
    kind: str                 # creation | R1 | R8_return
    t_n: datetime.datetime
    v_n_s: int
    l_load: datetime.datetime | None
    v_max_s: int | None
    bound: datetime.datetime
    rule: str = "r7"
    startup_set: list = field(default_factory=list)
    history: list = field(default_factory=list)

    def public(self) -> dict:
        d = asdict(self)
        d.pop("login")
        d["startup_set_size"] = len(d.pop("startup_set"))   # pids are not evidence; only the size
        return {k: (v.isoformat() if isinstance(v, datetime.datetime) else v) for k, v in d.items()}


def _seconds(setting: str) -> int:
    if not isinstance(setting, str) or not setting.endswith("s") or not setting[:-1].isdigit():
        raise FenceUnestablished("authentication_timeout not in whole seconds")
    return int(setting[:-1])


def counted(t: datetime.datetime, bound: datetime.datetime) -> bool:
    """W-R7 (iii): strictly after the bound."""
    return t > bound


def startup_backends(c) -> tuple[set, dict]:
    """(unreported pids holding a virtualxid lock, {reported pid: usename}). Locks first (see LOCKS_SQL)."""
    locks = {r[0] for r in c.execute(LOCKS_SQL)}
    reported = {r[0]: r[1] for r in c.execute(REPORTED_SQL)}
    return locks - set(reported), reported


class Operator:
    def __init__(self, cluster, ledger_path: str, *, rule: str = "r7", max_wait_s: float = 30.0,
                 interval_s: float = 0.3, fault: str | None = None, r8_bound_s: float = 120.0,
                 admin_db: str = "postgres") -> None:
        if rule not in RULES:
            raise ValueError(rule)
        self.cl = cluster
        self.ledger_path = ledger_path
        self.rule = rule
        self.max_wait_s = max_wait_s
        self.interval_s = interval_s
        # test-only fault injection: setting_unreadable | conf_load_unreadable | unit_mismatch | max_unreadable
        # | slow_r8 (the R8 probe step takes longer than r8_bound_s)
        self.fault = fault
        self.r8_bound_s = r8_bound_s   # E18: fixed at implementation authorization (candidate ≤ 120 s); not fixed here
        self.checks: list = []
        # The operator's own connections use the maintenance database, so that an operator-side lock on the
        # application database (test_db_wr7_amendment) never blocks the operator's own checks and steps.
        self.admin_db = admin_db

    # -- ledger (append-only; written before any ACTIVE record, §5A currency fence item 3) -------------------
    def ledger(self, **entry) -> str:
        entry["at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
        line = json.dumps(entry, sort_keys=True, default=str)
        with open(self.ledger_path, "a", encoding="utf-8") as fh:
            fh.write(line + "\n")
        with open(self.ledger_path, encoding="utf-8") as fh:
            n = sum(1 for _ in fh)
        return f"ledger:{entry['step']}-{n}"

    def ledger_entries(self, login: str | None = None) -> list:
        if not os.path.exists(self.ledger_path):
            return []
        with open(self.ledger_path, encoding="utf-8") as fh:
            rows = [json.loads(x) for x in fh]
        return [r for r in rows if login is None or r.get("login") == login]

    def highest_generation(self, login: str) -> int:
        return max([r.get("generation", 0) for r in self.ledger_entries(login)] or [0])

    # -- server facts ----------------------------------------------------------------------------------------
    def facts(self):
        with self.cl.admin(self.admin_db) as c:   # a NEW connection: pg_conf_load_time() is then the postmaster's last load
            now, load, setting, max_val, unit = c.execute(FACTS_SQL).fetchone()
        if self.fault == "setting_unreadable":
            setting = None
        if self.fault == "conf_load_unreadable":
            load = None
        if self.fault == "unit_mismatch":
            unit = "ms"
        if self.fault == "max_unreadable":
            max_val = None
        if unit != "s":
            raise FenceUnestablished("authentication_timeout unit not verifiable")
        v_n = _seconds(setting)
        if self.rule == "d3_s2":
            if load is None or not isinstance(load, datetime.datetime):
                raise FenceUnestablished("pg_conf_load_time unreadable")
            if max_val is None or not str(max_val).isdigit():
                raise FenceUnestablished("authentication_timeout maximum not verifiable")
        return now, load, v_n, (int(max_val) if max_val is not None and str(max_val).isdigit() else None)

    def anchor(self, login: str, kind: str) -> Anchor:
        t_n, load, v_n, v_max = self.facts()
        s_n: list = []
        if self.rule == "d3_s2":
            if load > t_n:
                raise FenceUnestablished("configuration loaded after t_N was observed")
            bound = max(t_n + datetime.timedelta(seconds=v_n), load + datetime.timedelta(seconds=v_max))
        else:
            bound = t_n + datetime.timedelta(seconds=v_n)
            if self.rule == "a1":
                with self.cl.admin(self.admin_db) as c:
                    unreported, _ = startup_backends(c)
                s_n = sorted(unreported)
        a = Anchor(login, kind, t_n, v_n, load, v_max, bound, self.rule, s_n)
        self.ledger(step="anchor", login=login, kind=kind, rule=self.rule, t_n=t_n, v_n_s=v_n, conf_load=load,
                    v_max_s=v_max, bound=bound, startup_set_size=len(s_n))
        return a

    # -- steps -----------------------------------------------------------------------------------------------
    def set_login(self, login: str, can_login: bool) -> None:
        with self.cl.admin(self.admin_db) as c:
            c.execute(sql.SQL("ALTER ROLE {} " + ("LOGIN" if can_login else "NOLOGIN")).format(sql.Identifier(login)))

    def nologin(self, login: str, kind: str) -> Anchor:
        self.set_login(login, False)                         # R1 (a) / R8 return
        return self.anchor(login, kind)

    def rotate_secret(self, login: str, secret: str, generation: int) -> None:
        if generation <= self.highest_generation(login):
            raise RotationRefused("a re-enable needs a credential generation above the ledger's highest")
        with self.cl.admin(self.admin_db) as c:                           # R5 while NOLOGIN
            if c.execute("SELECT rolcanlogin FROM pg_roles WHERE rolname=%s", (login,)).fetchone()[0]:
                raise RotationRefused("R5 only while NOLOGIN")
            c.execute(sql.SQL("ALTER ROLE {} PASSWORD {}").format(sql.Identifier(login),
                                                                   sql.Literal(scram_verifier(secret))))
        self.ledger(step="R5", login=login, generation=generation)

    def record_version(self, login: str, generation: int, binding_version: int, scope_digest: str,
                       evidence: str) -> None:
        """Currency fence item 1: one credential generation per approved (binding version, scope digest,
        activation evidence). A change of any of them under an existing generation, i.e. without R5, is
        refused; so is a version recorded for a generation that R5 never issued (except generation 1)."""
        prior = [r for r in self.ledger_entries(login) if r["step"] == "version" and r["generation"] == generation]
        triple = (binding_version, scope_digest, evidence)
        if prior and (prior[-1]["binding_version"], prior[-1]["scope_digest"], prior[-1]["evidence"]) != triple:
            raise RotationRefused("binding-version, scope or evidence change without R5")
        issued = {r.get("generation") for r in self.ledger_entries(login) if r["step"] in ("R5", "initial")}
        if generation not in issued:
            raise RotationRefused("no R5 issued this credential generation")
        if not prior:
            self.ledger(step="version", login=login, generation=generation, binding_version=binding_version,
                        scope_digest=scope_digest, evidence=evidence)

    def fence(self, login: str, a: Anchor) -> list:
        """R7 under the anchor's rule. Raises FenceUnestablished (the binding stays disabled)."""
        checks, consecutive = [], 0
        started = time.monotonic()
        pending = set(a.startup_set)
        while consecutive < 2:
            with self.cl.admin(self.admin_db) as c:
                t, load = c.execute("SELECT clock_timestamp(), pg_conf_load_time()").fetchone()
                can = c.execute("SELECT rolcanlogin FROM pg_roles WHERE rolname=%s", (login,)).fetchone()[0]
                unreported, reported = startup_backends(c)
                pids = [p for p, u in reported.items() if u == login]
                if can:
                    raise FenceUnestablished("LOGIN re-enabled during the window: the anchor is void")
                if a.rule == "d3_s2":
                    if self.fault == "conf_load_unreadable":
                        load = None
                    if load is None:
                        raise FenceUnestablished("pg_conf_load_time unreadable during the window")
                    if load != a.l_load:                     # configuration reloaded during the window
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
                elif a.l_load is not None and load != a.l_load and not any(h.get("reload_at") == load.isoformat() for h in a.history):
                    a.history.append({"reload_at": load.isoformat()})   # recorded only; r7 and a1 do not restart on it
                for pid in pids:
                    c.execute("SELECT pg_terminate_backend(%s, 1000)", (pid,))   # T2 termination (the LOGIN only)
                if a.rule == "a1":
                    pending &= unreported                    # drained = exited or reported
            ok = counted(t, a.bound)
            zero = not pids and not (a.rule == "a1" and pending)
            checks.append({"t_minus_tN_s": round((t - a.t_n).total_seconds(), 3), "zero": zero, "counted": ok,
                           "terminated": len(pids), "startup_pending": len(pending) if a.rule == "a1" else None})
            consecutive = consecutive + 1 if (ok and zero) else 0
            if time.monotonic() - started > self.max_wait_s:
                reason = "startup set not drained" if pending else "wait budget exhausted"
                self.ledger(step="R7_unestablished", login=login, bound=a.bound, reason=reason)
                raise FenceUnestablished(reason)
            if consecutive < 2:
                time.sleep(self.interval_s)
        self.ledger(step="R7", login=login, rule=a.rule, checks=len(checks), bound=a.bound)
        self.checks = checks
        return checks

    def reenable(self, login: str, new_secret: str, old_secret: str | None, generation: int, *,
                 interrupt: bool = False) -> dict:
        """R8 (a) LOGIN, (b) old refused / new succeeds, within the E18 bound; any ambiguity, or the bound
        exceeded → NOLOGIN at once (R-k), before any other step."""
        started = time.monotonic()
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
        if self.fault == "slow_r8":
            time.sleep(self.r8_bound_s + 0.2)
        if time.monotonic() - started > self.r8_bound_s:
            self.set_login(login, False)                     # bound exceeded: back to NOLOGIN at once
            self.ledger(step="R8_bound_exceeded", login=login, generation=generation)
            raise RotationRefused("R8 bound exceeded")
        if probe["old"] == "accepted" or probe["new"] != "accepted":
            self.set_login(login, False)                     # R-k: back to NOLOGIN at once
            self.ledger(step="R8_ambiguous", login=login, generation=generation)
            raise RotationRefused("ambiguous R8 probe")
        ref = self.ledger(step="R8", login=login, generation=generation, probe=probe)
        return {"probe": probe, "ledger_ref": ref}

    def quarantine(self, login: str) -> None:
        self.set_login(login, False)
        self.ledger(step="quarantine", login=login)

    def restore_quarantine(self, logins: list) -> None:
        """Currency fence item 4: a restore of the database and/or the mount is a quarantine event: every
        application LOGIN NOLOGIN before any application connection; return only through R5 to R8 above the
        ledger's highest generation (rotate_secret enforces the generation rule)."""
        for login in logins:
            self.set_login(login, False)
            self.ledger(step="restore_quarantine", login=login)

    def is_nologin(self, login: str) -> bool:
        with self.cl.admin(self.admin_db) as c:
            return not c.execute("SELECT rolcanlogin FROM pg_roles WHERE rolname=%s", (login,)).fetchone()[0]

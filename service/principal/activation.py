"""Restart-safe binding activation (U03 r7 §5A; §14 E18; U03-T36, T37; I-ROT R-m, R-n, R-p, R-q).

Mount layout (operator-only, read-only to the service), one directory per LOGIN:

    <activation_dir>/<login>/binding.json      dpt.binding.v1     (Owner-approved subject → actor binding)
    <activation_dir>/<login>/activation.json   dpt.activation.v1  (operator-written activation record)
    <activation_dir>/<login>/credential.<n>    the SCRAM password of credential generation n (one line)

The service validates format, required evidence references and consistency. It never treats the marker
as proof that the operator actions happened (marker authenticity is custody, S6f); rollback rejection
rests on the server-held facts (NOLOGIN while disabled; a new credential generation on every re-enable)
and on the per-connection exact-LOGIN and role-OID check (§7.4), which the broker performs.

Snapshot states: DISABLED, UNVERIFIED (newly loaded, with a fresh load sequence number) and VERIFIED
(promoted atomically after bootstrap verification of the *same, still-current* snapshot).
"""
from __future__ import annotations

import hashlib
import os
import re
from dataclasses import dataclass, field

from service.principal.strict_json import StrictJSONError, check_closed, parse_strict, parse_timestamp

_REF = re.compile(r"[A-Za-z0-9._:-]{1,64}")
_LOGIN = re.compile(r"dpta_[a-z2-7]{16,32}")  # opaque: dpta_ + random base32 (§5)
_HEX64 = re.compile(r"[0-9a-f]{64}")
MAX_RECORD_BYTES = 4096

EVIDENCE_KEYS = {
    "initial": ("r7_zero_backends", "r8_probe", "ledger"),
    "rotation": ("r1_nologin", "r7_zero_backends", "r8_probe", "ledger"),
}


class ActivationError(Exception):
    """Any defect in the mounted records: the binding stays disabled (fail closed)."""


def scope_digest(scope_refs: list[str]) -> str:
    return hashlib.sha256("\n".join(sorted(scope_refs)).encode()).hexdigest()


@dataclass(frozen=True)
class BindingRecord:
    binding_version: int
    issuer: str
    subject: str
    actor_ref: str
    login: str
    role_oid: int
    credential_generation: int
    scope_refs: tuple
    scope_digest: str


@dataclass(frozen=True)
class ActivationRecord:
    record_version: int
    binding_version: int
    login: str
    role_oid: int
    credential_generation: int
    scope_digest: str
    state: str


@dataclass
class Snapshot:
    login: str
    load_seq: int
    record_version: int
    binding_version: int
    scope_digest: str
    credential_generation: int
    role_oid: int
    actor_ref: str
    issuer: str
    subject: str
    scope_refs: tuple
    secret: str = field(repr=False)
    state: str = "UNVERIFIED"   # UNVERIFIED | VERIFIED | SUPERSEDED (replaced or cleared; never VERIFIED again)


def _pos_int(v) -> int:
    if type(v) is not int or v < 1:
        raise StrictJSONError()
    return v


def parse_binding(raw: bytes) -> BindingRecord:
    o = check_closed(parse_strict(raw, max_bytes=MAX_RECORD_BYTES), {
        "schema": str, "binding_version": int, "issuer": str, "subject": str, "actor_ref": str, "login": str,
        "role_oid": int, "credential_generation": int, "scope_refs": list, "scope_digest": str})
    if o["schema"] != "dpt.binding.v1" or not _LOGIN.fullmatch(o["login"]) or not _HEX64.fullmatch(o["scope_digest"]):
        raise StrictJSONError()
    if not o["issuer"].startswith("https://") or not o["subject"] or len(o["subject"]) > 255:
        raise StrictJSONError()
    if not _REF.fullmatch(o["actor_ref"]):
        raise StrictJSONError()
    refs = o["scope_refs"]
    if not refs or any(type(r) is not str or not _REF.fullmatch(r) for r in refs) or len(set(refs)) != len(refs):
        raise StrictJSONError()
    if scope_digest(refs) != o["scope_digest"]:
        raise StrictJSONError()
    return BindingRecord(_pos_int(o["binding_version"]), o["issuer"], o["subject"], o["actor_ref"], o["login"],
                         _pos_int(o["role_oid"]), _pos_int(o["credential_generation"]), tuple(refs), o["scope_digest"])


def parse_activation(raw: bytes) -> ActivationRecord:
    o = parse_strict(raw, max_bytes=MAX_RECORD_BYTES)
    if type(o) is not dict:
        raise StrictJSONError()
    base = {"schema": str, "record_version": int, "binding_version": int, "login": str, "role_oid": int,
            "credential_generation": int, "scope_digest": str, "state": str}
    if o.get("state") == "ACTIVE":
        check_closed(o, {**base, "marker": dict})
        m = check_closed(o["marker"], {"kind": str, "evidence": dict, "recorded_at": str})
        keys = EVIDENCE_KEYS.get(m["kind"])
        if keys is None:
            raise StrictJSONError()
        ev = check_closed(m["evidence"], {k: str for k in keys})
        if any(not _REF.fullmatch(v) for v in ev.values()):
            raise StrictJSONError()
        parse_timestamp(m["recorded_at"])
    elif o.get("state") == "DISABLED":
        check_closed(o, base)
    else:
        raise StrictJSONError()
    if o["schema"] != "dpt.activation.v1" or not _LOGIN.fullmatch(o["login"]) or not _HEX64.fullmatch(o["scope_digest"]):
        raise StrictJSONError()
    return ActivationRecord(_pos_int(o["record_version"]), _pos_int(o["binding_version"]), o["login"],
                            _pos_int(o["role_oid"]), _pos_int(o["credential_generation"]), o["scope_digest"], o["state"])


def _read_custodied(path: str) -> bytes:
    """Custody: the file must not be writable by the service (S6f); a writable mount is a custody doubt."""
    if os.access(path, os.W_OK):
        raise ActivationError("custody")
    with open(path, "rb") as fh:
        data = fh.read(MAX_RECORD_BYTES + 1)
    if len(data) > MAX_RECORD_BYTES:
        raise ActivationError("format")
    return data


class ActivationManager:
    """The in-memory activation state of one binding (one LOGIN). Every method is one synchronous step."""

    def __init__(self, activation_dir: str, login: str) -> None:
        if not _LOGIN.fullmatch(login):
            raise ActivationError("login")
        self._dir = os.path.join(activation_dir, login)
        self.login = login
        self._load_seq = 0
        self._loaded_digest = None     # mount digest at the last load (S4: per-binding reload)
        self._max_record_version = 0   # within one process lifetime only (§5A custody)
        self.snapshot: Snapshot | None = None
        self.state = "DISABLED"        # DISABLED | UNVERIFIED | VERIFIED
        self.disabled_reason = "not_loaded"
        self.stopped = False           # an admission-check failure stops further connections (§5 Safe failure)
        self.on_change = None          # set by the Authority: advances the binding-registry epoch (AT-17 (5))

    # -- load -----------------------------------------------------------------------------------------
    def _mount_digest(self) -> str | None:
        """SHA-256 over the mount directory's file names and bytes (custody-checked reads), or None when the
        mount cannot be read under custody. Used only to decide whether an operator reload changed THIS
        binding's records (S4, review R1: no cross-subject reload)."""
        h = hashlib.sha256()
        try:
            if os.access(self._dir, os.W_OK):
                return None
            for name in sorted(os.listdir(self._dir)):
                h.update(name.encode("utf-8", "surrogateescape") + b"\0")
                h.update(hashlib.sha256(_read_custodied(os.path.join(self._dir, name))).digest())
        except (ActivationError, OSError):
            return None
        return h.hexdigest()

    def mount_changed(self) -> bool:
        """True when the mounted records differ from the ones of the last load, or cannot be read under
        custody (then a reload disables the binding, fail closed)."""
        current = self._mount_digest()
        return current is None or current != self._loaded_digest

    def load(self) -> None:
        """Read and validate the mount. Success → a fresh UNVERIFIED snapshot; any defect → DISABLED. Either
        way the previous snapshot is SUPERSEDED in this same step, so a holder of the old snapshot object can
        never pass a VERIFIED check again (S4, review R1)."""
        self._load_seq += 1
        self._loaded_digest = self._mount_digest()
        try:
            if os.access(self._dir, os.W_OK):
                raise ActivationError("custody")
            binding = parse_binding(_read_custodied(os.path.join(self._dir, "binding.json")))
            act = parse_activation(_read_custodied(os.path.join(self._dir, "activation.json")))
            if act.record_version < self._max_record_version:
                raise ActivationError("rollback")  # record version went backwards within this process
            self._max_record_version = max(self._max_record_version, act.record_version)
            if act.state != "ACTIVE":
                raise ActivationError("disabled_record")
            if (binding.login != self.login or act.login != self.login or act.binding_version != binding.binding_version
                    or act.role_oid != binding.role_oid or act.credential_generation != binding.credential_generation
                    or act.scope_digest != binding.scope_digest):
                raise ActivationError("mismatch")
            secret_path = os.path.join(self._dir, f"credential.{act.credential_generation}")
            secret = _read_custodied(secret_path).decode("ascii").strip()
            if len(secret) < 43:  # ≥ 32 random bytes, base64url
                raise ActivationError("secret")
        except (ActivationError, StrictJSONError, OSError, UnicodeDecodeError) as exc:
            self._disable(getattr(exc, "args", ["format"])[0] if isinstance(exc, ActivationError) else "format")
            return
        if self.snapshot is not None:
            self.snapshot.state = "SUPERSEDED"
        self.snapshot = Snapshot(self.login, self._load_seq, act.record_version, binding.binding_version,
                                 binding.scope_digest, act.credential_generation, binding.role_oid, binding.actor_ref,
                                 binding.issuer, binding.subject, binding.scope_refs, secret)
        self.state = "UNVERIFIED"
        self.stopped = False
        self.disabled_reason = ""
        self._changed()

    # -- bootstrap verification and atomic promotion (currency fence item 5 (a), (b)) -----------------
    def bootstrap_target(self) -> Snapshot | None:
        return self.snapshot if self.state == "UNVERIFIED" else None

    def promote(self, load_seq: int, checks_passed: bool) -> bool:
        """One non-yielding step. Promote only if every bootstrap check passed AND the snapshot verified is
        still the current one (same load sequence number, still UNVERIFIED). A failed check disables."""
        snap = self.snapshot
        if snap is None or snap.load_seq != load_seq or self.state != "UNVERIFIED":
            return False  # superseded: nothing promoted, result discarded (R-p)
        if not checks_passed:
            self._disable("bootstrap_failed")
            return False
        snap.state = "VERIFIED"
        self.state = "VERIFIED"
        self._changed()
        return True

    def disable(self, reason: str) -> None:
        self._disable(reason)

    def stop_connections(self) -> None:
        self.stopped = True
        self._disable("admission_check_failed")

    def stop_connections_for(self, snap) -> bool:
        """One non-yielding step (S5, review R1-a): stop connections only when `snap` is still this binding's
        current snapshot (the same object, same load sequence, not SUPERSEDED). A refusal raised for a snapshot
        that was replaced in the meantime belongs to that retired generation and must not stop or disable its
        successor. Returns True when the stop took effect."""
        cur = self.snapshot
        if snap is None or cur is not snap or cur.load_seq != snap.load_seq or snap.state == "SUPERSEDED":
            return False
        self.stop_connections()
        return True

    def _disable(self, reason: str) -> None:
        self.state = "DISABLED"
        self.disabled_reason = reason
        if self.snapshot is not None:
            self.snapshot.state = "SUPERSEDED"
        self.snapshot = None
        self._changed()

    def _changed(self) -> None:
        if self.on_change is not None:
            self.on_change()

    @property
    def verified(self) -> Snapshot | None:
        return self.snapshot if self.state == "VERIFIED" else None

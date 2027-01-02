"""Independent provisioning ledger for the disposable tests (S4, independent review R6).

The operator-approved LOGIN set must never be derived from the database membership that admission is
checking (U03-T01: admission refuses a group member outside the approved set). This ledger is written by the
test operator at the moment it provisions a LOGIN (support/dbharness.py Cluster.provision) and is read by the
tests as the approved set. It is never filled from pg_auth_members, pg_roles or any other catalog read, so a
member added to the group by any other path is, correctly, unapproved.

Append-only JSON lines in this run's temporary directory; disposable; no secret is written."""
from __future__ import annotations

import json
import os
import tempfile
import threading
import time


class ProvisioningLedger:
    def __init__(self, path: str | None = None) -> None:
        if path is None:
            fd, path = tempfile.mkstemp(prefix="dpt-u03-provisioning-", suffix=".jsonl")
            os.close(fd)
        self.path = path
        self._lock = threading.Lock()

    def record(self, login: str, *, step: str, role_oid: int | None = None) -> None:
        entry = {"login": login, "step": step, "role_oid": role_oid, "at_ns": time.monotonic_ns()}
        with self._lock, open(self.path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(entry, sort_keys=True) + "\n")

    def entries(self) -> list:
        with self._lock:
            if not os.path.exists(self.path):
                return []
            with open(self.path, encoding="utf-8") as fh:
                return [json.loads(line) for line in fh if line.strip()]

    def approved(self) -> set:
        """Every LOGIN the operator provisioned and did not deprovision, in ledger order."""
        live: dict = {}
        for e in self.entries():
            if e["step"] == "provisioned":
                live[e["login"]] = True
            elif e["step"] == "deprovisioned":
                live.pop(e["login"], None)
        return set(live)


LEDGER = ProvisioningLedger()

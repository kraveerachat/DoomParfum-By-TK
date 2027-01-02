"""S12 (S11 independent delta review S11-BE-02, third item; U03 r7 §9 U03-T42 r5, BC-7): the cache-owned refresh
deadline D_r decides alone whether a refresh result is applied, for EVERY waiter state the contract names: the waiter
still present, the waiter cancelled, and the waiter already past its own deadline. A result posted at D_r - 1 ms is
applied; at exactly D_r and after D_r it is discarded and counted as a transient failure (timeout), identically for
every waiter state; a discarded result creates no snapshot. The existing T77 test covers the cancelled waiter only.

The millisecond boundary cannot be produced deterministically in the running container (t39_crosswalk.NOT_DRIVEN);
the running-container waiter case is t39_stack `bc_refresh_waiters`. Manual clock, no network."""
from __future__ import annotations

import asyncio
import unittest

from service.principal import proof as P
from service.principal.clock import ManualClock
from service.tests.support.oidc_issuer import SyntheticIssuer
from service.tests.test_oidc_proof import NOW_S

OFFSETS = ((-1, True), (0, False), (1, False))
WAITERS = ("present", "cancelled", "past_own_deadline")


def _scenario(waiter_state: str, offset: int):
    clock = ManualClock(10_000_000)
    iss = SyntheticIssuer(wall_s=lambda: NOW_S)
    out = {}

    async def go():
        gate = asyncio.Event()

        async def fetch(kind, deadline_ms):
            await gate.wait()
            return iss.keyset()
        cache = P.ProviderCache(iss.cfg, clock, fetch)
        own = 4000 if waiter_state != "past_own_deadline" else 20     # ms of manual clock = ms of real wait
        d_r = clock.now_ms() + own                 # the starting waiter's deadline becomes the refresh's D_r
        waiter = asyncio.ensure_future(cache.key_for("k1", d_r))
        await asyncio.sleep(0)
        if waiter_state == "cancelled":
            waiter.cancel()
            await asyncio.sleep(0)
        elif waiter_state == "past_own_deadline":
            await asyncio.sleep(0.08)              # its own deadline has elapsed: ProofError("deadline")
            out["waiter_before_post"] = (waiter.done(), type(waiter.exception()).__name__ if waiter.done()
                                         and not waiter.cancelled() else None)
        clock.set(d_r + offset)
        gate.set()
        for _ in range(10):
            await asyncio.sleep(0)
        if waiter_state == "present":
            try:
                await asyncio.wait_for(waiter, timeout=2)
                out["waiter"] = "key"
            except P.ProofError as exc:
                out["waiter"] = "ProofError:" + str(exc)
        out["usable"] = cache.keyset_usable(allow_fallback=False)
        out["snapshot"] = cache.keyset is not None
        out["late"] = cache.counters["discarded_late"]
        out["transient"] = cache.counters["transient"]
        out["fetches"] = cache.counters["fetches"]
    asyncio.run(go())
    return out


class S12_T42_RefreshDeadlineEveryWaiterState(unittest.TestCase):
    def test_disposition_depends_only_on_D_r(self):
        results = {}
        for state in WAITERS:
            for offset, applied in OFFSETS:
                with self.subTest(waiter=state, offset=offset):
                    r = _scenario(state, offset)
                    results[(state, offset)] = (r["usable"], r["snapshot"], r["late"], r["transient"])
                    self.assertEqual(r["fetches"], 1)                      # one cache-owned refresh
                    self.assertEqual(r["usable"], applied)
                    self.assertEqual(r["snapshot"], applied)               # a discarded result creates no snapshot
                    self.assertEqual(r["late"], 0 if applied else 1)
                    self.assertEqual(r["transient"], 0 if applied else 1)  # counted as a transient failure
                    if state == "present":
                        self.assertEqual(r["waiter"], "key" if applied else "ProofError:keyset_unusable")
                    if state == "past_own_deadline":
                        self.assertEqual(r["waiter_before_post"], (True, "ProofError"))
        for offset, _ in OFFSETS:                  # identical disposition for every waiter state
            self.assertEqual(len({results[(s, offset)] for s in WAITERS}), 1, offset)


if __name__ == "__main__":
    unittest.main()

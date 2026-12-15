"""SUS-1 r8 §4B proof validation and the PV-24 cache (U03-T24, T41; APP03-T42, T65, T66, T74, T76, T77).
Deterministic: a ManualClock for cache ages and deadlines, a fixed wall clock for token times, the synthetic
issuer for keys and tokens. No network."""
from __future__ import annotations

import asyncio
import base64
import json
import unittest

from cryptography.hazmat.primitives.asymmetric import rsa
from joserfc.jwk import RSAKey

from service.principal import proof as P
from service.principal.clock import ManualClock
from service.tests.support.oidc_issuer import DROP, SyntheticIssuer, SyntheticKey, b64url, provider_config

NOW_S = 2_000_000_000
NONCE = "n" * 43


def run(coro):
    return asyncio.run(coro)


_BASE = {}


def jwk_of(bits=2048, e=65537, kid="x"):
    """A public JWK whose modulus has exactly `bits` bits (crafted from a generated key where needed: only
    eligibility is tested with it, never a signature)."""
    gen = 4096 if bits > 2048 else 2048
    if (gen, e) not in _BASE:
        _BASE[(gen, e)] = rsa.generate_private_key(public_exponent=e, key_size=gen).public_key().public_numbers()
    k = _BASE[(gen, e)]
    n = k.n
    if n.bit_length() > bits:
        n >>= n.bit_length() - bits
    elif n.bit_length() < bits:
        n |= 1 << (bits - 1)
    assert n.bit_length() == bits
    to = lambda i: b64url(i.to_bytes((i.bit_length() + 7) // 8, "big"))  # noqa: E731
    return {"kty": "RSA", "kid": kid, "n": to(n), "e": to(k.e)}


def token_resp(idt, at=""):
    d = {"token_type": "Bearer", "id_token": idt}
    if at:
        d["access_token"] = at
    return json.dumps(d).encode()


class PV_Parsing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.iss = SyntheticIssuer(wall_s=lambda: NOW_S)
        cls.cfg = cls.iss.cfg

    def tok(self, **kw):
        return self.iss.id_token(nonce=NONCE, subject="synthetic-sub-1", **kw)

    def test_id_token_size_boundary(self):
        """PV-20: 4096 bytes accepted by the parser, 4097 refused before any decoding."""
        hit = None
        for header in ({}, {"kid": "k123"}, {"kid": "k1234"}):  # base64 lengths ≡ 1 (mod 4) do not exist
            for pad in range(2000, 3200):
                t = self.tok(claims={"pad": "p" * pad}, header=header)
                if len(t) == 4096:
                    hit = t
                    break
            if hit:
                break
        self.assertIsNotNone(hit, "could not construct an exactly 4096-byte token")
        P.parse_id_token(hit)
        with self.assertRaises(P.ProofError) as cm:
            P.parse_id_token(hit + "A")
        self.assertEqual(cm.exception.reason, "size")

    def test_header_rules(self):
        for header, reason in (({"crit": ["exp"]}, "header"), ({"jku": "https://x"}, "header"),
                               ({"x5c": ["a"]}, "header"), ({"jwk": {}}, "header"), ({"extra": 1}, "header"),
                               ({"alg": "none"}, "alg"), ({"alg": "HS256"}, "alg"), ({"alg": "PS256"}, "alg"),
                               ({"typ": "at+jwt"}, "typ"), ({"kid": DROP}, "kid"), ({"kid": ""}, "kid"),
                               ({"kid": "k" * 129}, "kid")):
            with self.subTest(header=header):
                with self.assertRaises(P.ProofError) as cm:
                    P.parse_id_token(self.tok(header=header))
                self.assertEqual(cm.exception.reason, reason)
        P.parse_id_token(self.tok(header={"typ": DROP}))  # typ is optional

    def test_strict_json_duplicates_and_shapes(self):
        t = self.tok()
        h, c, s = t.split(".")
        dup_claims = b64url(base64.urlsafe_b64decode(c + "==")[:-1] + b',"sub":"other"}')
        for bad in (f"{h}.{dup_claims}.{s}", f"{h}.{c}", f"{h}.{c}.{s}.x.y", f"{h}..{s}", f"{h}.{c}.{s}=",
                    f"{h}.{c}+.{s}", "é" + t):
            with self.subTest(bad=bad[:40]):
                with self.assertRaises(P.ProofError):
                    P.parse_id_token(bad)
        for raw in (b'{"token_type":"Bearer","id_token":"a","id_token":"b"}', b'{"token_type":"MAC","id_token":"a"}',
                    b'{"token_type":"Bearer"}', b'[]', b'{"token_type":"Bearer","id_token":1}',
                    b"x" * 65537):
            with self.subTest(raw=raw[:30]):
                with self.assertRaises(P.ProofError):
                    P.parse_token_response(raw)
        self.assertEqual(P.parse_token_response(b'{"token_type":"bearer","id_token":"a","refresh_token":"r"}'),
                         ("a", None))

    def test_claims(self):
        good = lambda **c: P.validate_claims(P.parse_id_token(self.tok(claims=c)).claims, cfg=self.cfg,  # noqa: E731
                                             nonce=NONCE, access_token="", now_s=NOW_S)
        self.assertEqual(good(), "synthetic-sub-1")
        good(aud=[self.cfg.client_id])
        good(iat=NOW_S + 30, auth_time=NOW_S + 30)                     # tolerance boundary accepted
        good(auth_time=NOW_S - 300, iat=NOW_S - 300)                   # A = 300 s boundary accepted
        good(azp=DROP)
        cases = [({"iss": self.cfg.issuer + "/"}, "iss"), ({"aud": "other"}, "aud"),
                 ({"aud": [self.cfg.client_id, "x"]}, "aud"), ({"azp": "other"}, "azp"),
                 ({"nonce": "m" * 43}, "nonce"), ({"nonce": DROP}, "nonce"), ({"sub": "s" * 256}, "sub"),
                 ({"sub": ""}, "sub"), ({"typ": "Bearer"}, "typ"), ({"auth_time": DROP}, "auth_time"),
                 ({"auth_time": NOW_S - 301, "iat": NOW_S - 301}, "auth_time"),
                 ({"iat": NOW_S + 31, "auth_time": NOW_S + 31}, "auth_time"), ({"iat": NOW_S + 31}, "iat"),
                 ({"exp": NOW_S - 31}, "exp"), ({"exp": NOW_S}, "exp"), ({"nbf": NOW_S + 31}, "nbf"),
                 ({"iat": True}, "claim_type"), ({"exp": 1.5e9}, "claim_type"), ({"iat": 2 ** 53}, "claim_type"),
                 ({"auth_time": NOW_S, "iat": NOW_S - 1}, "auth_time")]
        for claims, reason in cases:
            with self.subTest(claims=claims):
                with self.assertRaises(P.ProofError) as cm:
                    good(**claims)
                self.assertEqual(cm.exception.reason, reason)

    def test_at_hash(self):
        t = self.iss.id_token(nonce=NONCE, subject="s1", access_token="AT1")
        P.validate_claims(P.parse_id_token(t).claims, cfg=self.cfg, nonce=NONCE, access_token="AT1", now_s=NOW_S)
        with self.assertRaises(P.ProofError) as cm:
            P.validate_claims(P.parse_id_token(t).claims, cfg=self.cfg, nonce=NONCE, access_token="AT2", now_s=NOW_S)
        self.assertEqual(cm.exception.reason, "at_hash")

    def test_signature(self):
        keys = P.parse_keyset(self.iss.keyset())
        k = keys["k1"]
        P.verify_signature(self.tok(), k)
        impostor = SyntheticKey("k1")
        with self.assertRaises(P.ProofError):
            P.verify_signature(self.iss.id_token(nonce=NONCE, subject="s", key=impostor), k)
        t = self.tok()
        h, c, s = t.split(".")
        # S7: flip one bit of a decoded signature byte (the former "replace the last two characters with AA"
        # was a no-op whenever the random signature already ended in "AA", about 1 run in 256)
        raw = bytearray(P.b64url_decode(s))
        raw[len(raw) // 2] ^= 0x01
        forged = f"{h}.{c}.{b64url(bytes(raw))}"
        self.assertNotEqual(forged, t)
        with self.assertRaises(P.ProofError):
            P.verify_signature(forged, k)
        with self.assertRaises(P.ProofError):   # forged alg header over a valid RS256 signature
            P.parse_id_token(self.tok(header={"alg": "HS256"}))


class PV23_KeySet(unittest.TestCase):
    def test_thumbprint_matches_independent_implementation(self):
        j = jwk_of()
        self.assertEqual(P.rfc7638_thumbprint(j["n"], j["e"]), RSAKey.import_key(j).thumbprint())

    def test_eligibility_and_whole_set_refusals(self):
        good = jwk_of(kid="a")
        self.assertEqual(set(P.parse_keyset(json.dumps({"keys": [good]}).encode())), {"a"})
        ineligible = [jwk_of(2047, kid="b"), jwk_of(e=3, kid="c"), {**jwk_of(kid="d"), "use": "enc"},
                      {**jwk_of(kid="e"), "alg": "RS512"}, {**jwk_of(kid="f"), "kty": "EC"},
                      {**jwk_of(kid="g"), "key_ops": ["sign"]}, {k: v for k, v in jwk_of(kid="h").items()}]
        ineligible[-1]["n"] = "AA" + ineligible[-1]["n"]   # leading zero octet: non-minimal modulus
        res = P.parse_keyset(json.dumps({"keys": [good, *ineligible]}).encode())
        self.assertEqual(set(res), {"a"})
        for doc in ({"keys": [good, {**good}]},                              # duplicate kid
                    {"keys": [jwk_of(kid=str(i)) for i in range(11)]},      # 11 keys
                    {"keys": [{**good, "d": "AQAB"}]},                       # private member
                    {"keys": [good], "extra": 1}, {"keys": {}}, []):
            with self.subTest(doc=str(doc)[:60]):
                with self.assertRaises(P.ProofError):
                    P.parse_keyset(json.dumps(doc).encode())

    def test_4097_bit_modulus_ineligible(self):
        self.assertEqual(P.parse_keyset(json.dumps({"keys": [jwk_of(4097, kid="z")]}).encode()), {})
        self.assertEqual(set(P.parse_keyset(json.dumps({"keys": [jwk_of(4096, kid="y")]}).encode())), {"y"})

    def test_discovery_pinning(self):
        cfg = provider_config()
        iss = SyntheticIssuer(cfg=cfg)
        P.parse_discovery(iss.discovery(), cfg)
        for key in ("issuer", "authorization_endpoint", "token_endpoint", "jwks_uri"):
            doc = json.loads(iss.discovery())
            doc[key] = doc[key] + "x"
            with self.subTest(key=key):
                with self.assertRaises(P.ProofError):
                    P.parse_discovery(json.dumps(doc).encode(), cfg)


class PV24_Cache(unittest.TestCase):
    """APP03-T74, T76, T77 against the deterministic clock."""

    def setUp(self):
        self.clock = ManualClock(10_000_000)
        self.iss = SyntheticIssuer(wall_s=lambda: NOW_S)
        self.cache = P.ProviderCache(self.iss.cfg, self.clock, self.iss.fetch)

    def key_for(self, kid="k1"):
        async def go():
            if not self.cache.discovery_usable():
                await self.cache.ensure_discovery(self.clock.now_ms() + 4000)
            return await self.cache.key_for(kid, self.clock.now_ms() + 4000)
        return run(go())

    def test_refresh_at_299_and_300_s(self):
        self.key_for()
        n = len(self.iss.fetch_log)
        self.clock.advance(299_999)
        self.key_for()
        self.assertEqual(len(self.iss.fetch_log), n)            # fresh: no refresh
        self.clock.advance(1)
        self.key_for()
        self.assertEqual(len(self.iss.fetch_log), n + 1)        # 300 s: refreshed

    def test_transient_fallback_899_900_s(self):
        self.key_for()
        self.iss.fetch_failure = "transient"
        self.clock.advance(899_999)
        self.key_for()                                          # transient, age 899.999 s: fallback allowed
        self.clock.advance(1)
        with self.assertRaises(P.ProofError) as cm:
            self.key_for()
        self.assertEqual(cm.exception.reason, "keyset_unusable")

    def test_definitive_before_300_s_marks_unusable(self):
        self.key_for()
        self.iss.keyset_override = b'{"keys":[],"x":1}'         # 200 that fails PV-23
        self.clock.advance(100_000)
        with self.assertRaises(P.ProofError):
            self.key_for("unknown")                              # unknown kid triggers a refresh
        self.assertTrue(self.cache.keyset_unusable)
        with self.assertRaises(P.ProofError):
            self.key_for()                                       # no stale fallback after a definitive result

    def test_discovery_cutoff_3599_3600(self):
        run(self.cache.ensure_discovery(self.clock.now_ms() + 4000))
        self.iss.fetch_failure = "transient"
        self.clock.advance(3_599_999)
        run(self.cache.ensure_discovery(self.clock.now_ms() + 4000))   # still usable, no fetch needed
        self.clock.advance(1)
        with self.assertRaises(P.ProofError):
            run(self.cache.ensure_discovery(self.clock.now_ms() + 4000))  # hard cutoff, no fallback

    def test_unknown_kid_rate_limit_and_single_flight(self):
        self.key_for()
        base = len(self.iss.fetch_log)

        async def ten():
            return await asyncio.gather(*[self.cache.key_for("nope", self.clock.now_ms() + 4000) for _ in range(10)],
                                        return_exceptions=True)
        res = run(ten())
        self.assertTrue(all(isinstance(r, P.ProofError) for r in res))
        self.assertEqual(len(self.iss.fetch_log), base + 1)      # one refresh for ten callbacks
        self.clock.advance(59_999)
        with self.assertRaises(P.ProofError):
            self.key_for("nope")
        self.assertEqual(len(self.iss.fetch_log), base + 1)      # inside 60 s: refused without a fetch
        self.clock.advance(1)
        self.iss.keys.append(SyntheticKey("nope"))
        self.key_for("nope")                                     # 60 s later: one refresh finds it
        self.assertEqual(len(self.iss.fetch_log), base + 2)

    def test_T76_exact_key_identity(self):
        key, _ = self.key_for()
        self.assertTrue(self.cache.key_current("k1", key.thumbprint))
        self.iss.keys = [SyntheticKey("k1")]                     # same kid, different modulus
        self.clock.advance(300_000)
        self.key_for()
        self.assertFalse(self.cache.key_current("k1", key.thumbprint))
        self.iss.keys = []                                       # key removed after refresh
        self.clock.advance(300_000)
        with self.assertRaises(P.ProofError):
            self.key_for()

    def test_T77_cache_owned_refresh_deadline(self):
        """A refresh result posted at D_r − 1 is applied; at exactly D_r or later it is discarded as
        transient; the waiter's cancellation does not cancel the cache-owned refresh."""
        for offset, applied in ((-1, True), (0, False), (1, False)):
            with self.subTest(offset=offset):
                clock = ManualClock(10_000_000)
                gate = asyncio.Event
                state = {}

                async def scenario():
                    ev = gate()

                    async def fetch(kind, deadline_ms):
                        await ev.wait()
                        return self.iss.keyset()
                    cache = P.ProviderCache(self.iss.cfg, clock, fetch)
                    d_r = clock.now_ms() + 4000
                    waiter = asyncio.ensure_future(cache.key_for("k1", d_r))
                    await asyncio.sleep(0)
                    waiter.cancel()                               # the triggering waiter goes away
                    await asyncio.sleep(0)
                    clock.set(d_r + offset)
                    ev.set()
                    for _ in range(5):
                        await asyncio.sleep(0)
                    state["usable"] = cache.keyset_usable(allow_fallback=False)
                    state["late"] = cache.counters["discarded_late"]
                run(scenario())
                self.assertEqual(state["usable"], applied)
                self.assertEqual(state["late"], 0 if applied else 1)


class FullProof(unittest.TestCase):
    def test_validate_proof_end_to_end(self):
        clock = ManualClock(10_000_000)
        iss = SyntheticIssuer(wall_s=lambda: NOW_S)
        cache = P.ProviderCache(iss.cfg, clock, iss.fetch)
        run(cache.ensure_discovery(clock.now_ms() + 4000))
        idt = iss.id_token(nonce=NONCE, subject="synthetic-sub-1", access_token="AT")
        v = run(P.validate_proof(cfg=iss.cfg, cache=cache, token_response=token_resp(idt, "AT"), nonce=NONCE,
                                 deadline_ms=clock.now_ms() + 4000, now_s=NOW_S))
        self.assertEqual((v.issuer, v.subject, v.kid), (iss.cfg.issuer, "synthetic-sub-1", "k1"))
        self.assertTrue(cache.key_current(v.kid, v.thumbprint))


if __name__ == "__main__":
    unittest.main()

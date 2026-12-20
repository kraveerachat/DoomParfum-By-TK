"""U03-T39 negative-population crosswalk (S11, S10 independent review finding S10-BE-03).

U03 r7 §9 U03-T39 requires the running container's audit custody to be inspected after driving EVERY negative test.
This table binds each required negative scenario to the exact driver case(s) that drive it through the running
runtime container and to the assertions made there:

* phase 1 (`t39_driver.py`): structural HTTP cases against the configured runtime (no database, no issuer), bound by
  class name to `t39_driver.CASE_CLASSES`;
* phase 2 (`t39_stack.py`): the provisioned disposable stack (PostgreSQL 16.16, synthetic HTTPS issuer, runtime),
  bound by case name to `t39_stack.CASE_CLASSES`.

`NOT_DRIVEN` lists the required scenarios that the running container cannot be made to reach without changing the
product or the database objects under test, each with the reason and the narrow Owner clarification requested. It is
not a pass. `test_s11_t39_crosswalk` keeps this table, both drivers and the contract's named lists in step."""
from __future__ import annotations

# The assertion kinds recorded per phase-2 case by t39_stack: HTTP status, no Set-Cookie, the closed fixed error
# envelope, timing bound where stated, and the per-case + global log oracle (DG-1 shape only, periodic events only
# while requests run, no static needle, no sensitive value of the case — handles, states, codes, nonces, PKCE values,
# session secrets, request_ref values, minted tokens and, for the database cases, the LOGIN name).
P2_ASSERTS = ("status", "no_set_cookie", "fixed_envelope", "log_oracle")
# S12 (S11-BE-02): phase-2 broker cases (`t39_stack.BROKER_CASES`, driver "phase2b") drive Runtime.broker.run in the
# stack and assert the failure mechanism: lease transitions, the server error class or cancellation outcome, timing
# against the bound that must end the operation, proven release of the connection slot, drained backends, the
# driver's own output custody and the service's log oracle for the same window.
B_ASSERTS = ("lease_states", "server_error_or_cancel_outcome", "bound_timing", "proven_release",
             "backends_drained", "driver_custody", "log_oracle")
# S12 (S11-BE-02): explicit operator predicates of every operator-driven database case (t39_stack.operator_predicates)
DB_PREDICATES = ("precondition", "activation", "drain")
P1_ASSERTS = ("status", "log_oracle")

# U03 r7 §9 U03-T42: the fault set named by the contract, in its order.
T42_NAMED = ("slow connect", "slow handshake", "slow headers", "slow-drip body", "oversized body", "redirect",
             "wrong certificate", "both worker slots busy")
# U03 r7 §9 U03-T10: the deadline paths named by the contract, in its order.
T10_NAMED = ("acquisition > 500 ms", "statement timeout", "lock timeout", "cancellation acknowledgement > 1000 ms")

# (requirement, scenario, driver, cases-or-classes, assertions)
CROSSWALK = (
    # ---- phase 1: request-shape negatives -----------------------------------------------------------------------
    ("AT-01", "start/session route negatives (origin, fetch-site, form, method)", "phase1", ("AT-01",), P1_ASSERTS),
    ("AT-04", "method and route negatives (AT-04-M1)", "phase1", ("AT-04",), P1_ASSERTS),
    ("AT-08", "callback structural negatives (missing/duplicate/oversize parameters)", "phase1", ("AT-08",),
     P1_ASSERTS),
    ("AT-14", "start return/intent negatives", "phase1", ("AT-14",), P1_ASSERTS),
    ("ADM-6", "HTTP size admission negatives", "phase1", ("ADM-6",), P1_ASSERTS),
    ("LO-01", "session end without session", "phase1", ("LO-01",), P1_ASSERTS),
    ("LO-02", "session status without session", "phase1", ("LO-02",), P1_ASSERTS),
    ("PATH", "unknown paths and error envelope", "phase1", ("PATH",), P1_ASSERTS),
    ("START", "start positive control", "phase1", ("START",), P1_ASSERTS),
    # ---- phase 2: matched-transaction failures ------------------------------------------------------------------
    ("AT-08/T4", "provider denial, state mismatch, issuer mismatch", "phase2",
     ("m_provider_denial", "m_state_mismatch", "m_iss_mismatch"), P2_ASSERTS),
    ("AT-08/T7", "token endpoint 500, invalid grant", "phase2", ("m_token_500", "m_invalid_grant"), P2_ASSERTS),
    ("AT-08/T7", "proof failures: nonce, audience, expiry, unknown kid (cache refresh), signature", "phase2",
     ("m_wrong_nonce", "m_wrong_audience", "m_expired_token", "m_unknown_kid", "m_bad_signature"), P2_ASSERTS),
    ("AT-08/T7", "unbound subject", "phase2", ("m_unbound_subject",), P2_ASSERTS),
    ("AT-08/T7", "back-channel deadline (no response)", "phase2", ("m_backchannel_deadline",), P2_ASSERTS),
    ("AT-08/T9", "replay after COMPLETED", "phase2", ("m_replay_completed",), P2_ASSERTS),
    ("AT-08/T10", "concurrent callback while IN_EXCHANGE", "phase2", ("m_concurrent_in_exchange",), P2_ASSERTS),
    # ---- phase 2: issued-session paths --------------------------------------------------------------------------
    ("LO-01/LO-02", "end and reuse of an ended session", "phase2", ("s_end_and_reuse",), P2_ASSERTS),
    ("AT-11", "start revokes the active session", "phase2", ("s_at11_start_revokes",), P2_ASSERTS),
    ("AT-06", "fixation: callback revokes the presented session", "phase2", ("s_at06_fixation_revoked",),
     P2_ASSERTS),
    ("AT-17/T7", "issuance refused at the subject cap", "phase2", ("s_issuance_cap",), P2_ASSERTS),
    ("POSITIVE", "boot sign-in", "phase2", ("boot_sign_in",), P2_ASSERTS),
    # ---- phase 2: U03-T42 back-channel fault set (S11) ----------------------------------------------------------
    ("U03-T42 slow connect", "accept queue full: connect stalls, ended at D", "phase2", ("bc_slow_connect",),
     P2_ASSERTS + ("ends_at_D",)),
    ("U03-T42 slow handshake", "TCP accepted, TLS never answered, ended at D", "phase2", ("bc_slow_handshake",),
     P2_ASSERTS + ("ends_at_D",)),
    ("U03-T42 slow headers", "status line then stalled headers, ended at D", "phase2", ("bc_slow_headers",),
     P2_ASSERTS + ("ends_at_D",)),
    ("U03-T42 slow-drip body", "valid token body dripped past D (minted tokens searched in logs)", "phase2",
     ("bc_slow_drip",), P2_ASSERTS + ("ends_at_D",)),
    ("U03-T42 oversized body", "declared and undeclared bodies above the 65536-byte cap", "phase2",
     ("bc_oversize_declared", "bc_oversize_undeclared"), P2_ASSERTS + ("fails_fast",)),
    ("U03-T42 redirect", "302 from the token endpoint", "phase2", ("bc_redirect",), P2_ASSERTS + ("fails_fast",)),
    ("U03-T42 wrong certificate", "unpinned CA; pinned CA but wrong host name", "phase2",
     ("bc_wrong_ca", "bc_wrong_host"), P2_ASSERTS + ("fails_fast",)),
    ("U03-T42 both worker slots busy", "two stalled exchanges hold both slots; the third fails fast (S12: the "
     "holders' full envelope and request_ref are asserted too)", "phase2",
     ("bc_both_slots_busy",), P2_ASSERTS + ("fails_fast", "ends_at_D")),
    ("U03-T42 r5 refresh waiters", "two waiters share one cache-owned key-set refresh whose valid result arrives "
     "after D_r: both end at their own D, exactly one fetch, the late result discarded, cache still usable", "phase2",
     ("bc_refresh_waiters",), P2_ASSERTS + ("ends_at_D", "single_flight", "recovery_control")),
    # ---- phase 2: operator-driven database cases at reload (S11) ------------------------------------------------
    ("U03-T17", "admission check failure (CREATEDB attribute) at reload; stop holds after the attribute is restored",
     "phase2", ("db_t17_admission_attribute",), P2_ASSERTS + DB_PREDICATES + ("backends_drained", "recovery_by_reload")),
    ("U03-T10 acquisition > 500 ms", "database paused at reload", "phase2", ("db_t10_acquisition_timeout",),
     P2_ASSERTS + DB_PREDICATES + ("backends_drained", "recovery_by_reload")),
    ("U03-T10 lock timeout", "dpt.users held ACCESS EXCLUSIVE during the reload's verification (waiting observed)",
     "phase2", ("db_t10_lock_timeout",), P2_ASSERTS + DB_PREDICATES + ("backends_drained", "recovery_by_reload")),
    ("U03-T37 bootstrap verification frozen", "verification waits on the lock, then the server is frozen (S12: the "
     "S11 'cancellation acknowledgement' label was wrong: bootstrap has no request deadline and no Broker.cancel)",
     "phase2", ("db_t37_bootstrap_frozen_db",), P2_ASSERTS + DB_PREDICATES + ("backends_drained", "recovery_by_reload")),
    # ---- phase 2b: Runtime.broker.run in the stack (S12, S11-BE-02) ---------------------------------------------
    ("U03-T10 statement timeout", "in-flight pg_sleep ended by the SET LOCAL statement bound (57014 at ~3000 ms)",
     "phase2b", ("rb_t10_statement_timeout",), B_ASSERTS),
    ("U03-T10 lock timeout", "in-flight advisory-lock wait ended by lock_timeout (55P03 at ~1000 ms)", "phase2b",
     ("rb_t10_lock_timeout",), B_ASSERTS),
    ("U03-T10 cancellation acknowledgement > 1000 ms", "server frozen in flight: deadline D, cancel request "
     "unacknowledged within 1000 ms, lease DISCARDED, slot released only after proof once the server resumes",
     "phase2b", ("rb_t10_cancel_ack_unacknowledged",), B_ASSERTS),
)

NOT_DRIVEN = (
    # S12: U03-T10 statement timeout is no longer here; it is driven in the stack (phase 2b, rb_t10_statement_timeout).
    ("U03-T42 r5 refresh result at D_r - 1 ms, at D_r and after D_r",
     "Posting a refresh result at an exact millisecond relative to D_r cannot be produced deterministically from "
     "outside the running container (network and scheduling jitter exceed 1 ms). The waiter cases (present, joined, "
     "past its own deadline; result after D_r) are driven in the stack by bc_refresh_waiters. The millisecond "
     "boundary is driven in-process with a manual clock for every waiter state: test_oidc_proof "
     "PV24_Cache.test_T77_cache_owned_refresh_deadline and test_s12_t42_refresh_waiters (3 waiter states x 3 offsets).",
     "Owner clarification requested: accept the in-process manual-clock coverage for the U03-T42 r5 millisecond "
     "boundary, with the running-container waiter case above, as satisfying T39/T42 for that boundary."),
)

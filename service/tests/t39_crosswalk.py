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
    ("U03-T42 both worker slots busy", "two stalled exchanges hold both slots; the third fails fast", "phase2",
     ("bc_both_slots_busy",), P2_ASSERTS + ("fails_fast", "ends_at_D")),
    # ---- phase 2: operator-driven database cases at reload (S11) ------------------------------------------------
    ("U03-T17", "admission check failure (CREATEDB attribute) at reload; stop holds after the attribute is restored",
     "phase2", ("db_t17_admission_attribute",), P2_ASSERTS + ("backends_drained", "recovery_by_reload")),
    ("U03-T10 acquisition > 500 ms", "database paused at reload", "phase2", ("db_t10_acquisition_timeout",),
     P2_ASSERTS + ("backends_drained", "recovery_by_reload")),
    ("U03-T10 lock timeout", "dpt.users held ACCESS EXCLUSIVE during the reload's verification", "phase2",
     ("db_t10_lock_timeout",), P2_ASSERTS + ("backends_drained", "recovery_by_reload")),
    ("U03-T10 cancellation acknowledgement > 1000 ms", "verification waits on the lock, then the server is frozen",
     "phase2", ("db_t10_cancel_ack_timeout",), P2_ASSERTS + ("backends_drained", "recovery_by_reload")),
)

NOT_DRIVEN = (
    ("U03-T10 statement timeout",
     "The running runtime reaches the database only through bootstrap verification (start-up and SIGHUP reload); it "
     "has no database-backed request route in this slice. Its verification statements are catalogue reads and "
     "dpt_guard.principal_id(); the only externally inducible long wait is a heavyweight lock, which lock_timeout "
     "(1000 ms) ends before statement_timeout (3000 ms). Reaching the statement timeout would need a changed "
     "database object or product code. Driven instead against real PostgreSQL by the database-integrated suite "
     "(test_db_admission DbAdmission.test_T10_statement_and_lock_timeouts), outside the running container.",
     "Owner clarification requested: accept U03-T10 statement timeout as covered by the database-integrated suite "
     "for T39 purposes until a database-backed request route exists (U05+), or name the inducement to use."),
)

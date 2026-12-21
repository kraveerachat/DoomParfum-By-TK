"""U03-T39 phase 2 (S9, Post-PR42 independent review finding 6): audit custody of the RUNNING runtime container on a
fully provisioned disposable stack, so that matched-transaction failures, proof/cache/back-channel paths and
issued-session failure paths are driven through the inspected runtime itself (not through in-process substitutes).

    python service/tests/t39_stack.py <runid> <runtime image> <test image> <evidence dir> <source dir>

<source dir> is the exported LF tree of the exact checkpoint (it supplies database/migrations and
service/provisioning, mounted read-only into the set-up helper). Everything is disposable and uniquely named
(prefix dpt-u03-<runid>-t39s-): one internal network with a fixed private subnet and no egress, volumes for the
throw-away PKI, the service configuration, the activation mount and the synthetic issuer's key; containers for
PostgreSQL 16.16 (pinned digest), the synthetic HTTPS issuer (test image), the service (runtime image, the fixed
DG-4 log policy, read-only root, all capabilities dropped) and one short-lived driver per case (test image). The
host inspects the service's new stdout/stderr after EACH case against the closed DG-1 shape and against the static
needles plus every sensitive value that case used (transaction handles, states, codes, nonces, PKCE challenges,
issued session secrets) and, at the end, every token the synthetic issuer minted; then the persisted json-file
logs. Cases are paced so the frozen start rate (10 / 60 s) and failed-attempt budget (5 / 60 s) never refuse a case:
each failure case is followed in the same driver run by a successful sign-in, which proves the budget admitted
callbacks at that point. Synthetic values only; no real provider, account or credential."""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from service.tests.t39_driver import DG1_PERIODIC, LOG_POLICY, NEEDLES, dg1_closed, sh  # noqa: E402

DB_IMAGE = "postgres:16.16-trixie@sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a"

SETUP = r"""
import json, os, sys, time
sys.path.insert(0, '/app')
from service.tests.support.dbharness import Cluster, unique_login
from service.tests.support.pki import TestCA
from service.tests.support.oidc_issuer import SECRET
from service.tests.test_db_integrated import Mount
db_ip, idp_ip = sys.argv[1], sys.argv[2]
cl = None
for _ in range(120):
    try:
        cl = Cluster().ensure(); break
    except Exception:
        time.sleep(1)
if cl is None:
    raise SystemExit('database not ready')
login = unique_login()
secret, oid, actor = cl.provision(login)
m = Mount('/act', login, oid, actor, 't39-synthetic-sub')
m.write(binding_version=1, generation=1, state='ACTIVE', secrets={1: secret})
for root, dirs, files in os.walk('/act'):
    for n in dirs + files:
        os.chown(os.path.join(root, n), 10001, 10001)
os.chown('/act', 10001, 10001)
ca = TestCA('dpt-u03 t39 stack issuer CA')
cert, key = ca.issue(['idp.test'])
open('/idp/cert.pem', 'wb').write(cert); open('/idp/key.pem', 'wb').write(key)
other = TestCA('dpt-u03 t39 stack UNPINNED CA')                # S11 (BE-03) T42 wrong certificate: unpinned CA
c2, k2 = other.issue(['idp.test'])
open('/idp/wrongca_cert.pem', 'wb').write(c2); open('/idp/wrongca_key.pem', 'wb').write(k2)
c3, k3 = ca.issue(['other.test'])                              # pinned CA, wrong host name
open('/idp/wronghost_cert.pem', 'wb').write(c3); open('/idp/wronghost_key.pem', 'wb').write(k3)
open('/cfg/idp_ca.crt', 'wb').write(ca.cert_pem())
open('/cfg/db_ca.crt', 'wb').write(open('/pki/ca.crt', 'rb').read())
open('/cfg/client.secret', 'w').write(SECRET + '\n')
base = 'https://idp.test/realms/dpt/protocol/openid-connect'
cfg = {"database": {"host_address": db_ip, "port": 5432, "dbname": "dpt_u03", "server_hostname": "db",
                    "ca_file": "/run/dpt/config/db_ca.crt", "group_role": "dpt_catalogue_reader"},
       "activation_dir": "/run/dpt/activation", "listen_host": "0.0.0.0", "listen_port": 8080, "logins": [login],
       "oidc": {"issuer": "https://idp.test/realms/dpt", "client_id": "dpt-read-service",
                "redirect_uri": "https://app.test/v1/auth/callback", "authorization_endpoint": base + "/auth",
                "token_endpoint": base + "/token", "jwks_uri": base + "/certs",
                "discovery_url": "https://idp.test/realms/dpt/.well-known/openid-configuration", "config_version": 1,
                "client_secret_file": "/run/dpt/config/client.secret", "ca_file": "/run/dpt/config/idp_ca.crt",
                "address_map": {"idp.test:443": idp_ip + ":443"}, "canonical_origin": "https://app.test"}}
open('/cfg/service.json', 'w').write(json.dumps(cfg))
for d in ('/cfg', '/idp'):
    for f in os.listdir(d):
        os.chmod(os.path.join(d, f), 0o444)
print(json.dumps({"provisioned": True, "login_prefix_ok": login.startswith('dpta_'), "login": login}))
"""

ISSUER_SERVER = r"""
import json, socket, ssl, sys, threading, time
sys.path.insert(0, '/app')
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from service.tests.support.oidc_issuer import DROP, SyntheticIssuer, SyntheticKey, _sync
iss = SyntheticIssuer()
published = iss.signing
st = {"mode": "ok", "issued": [], "token_requests": 0, "certs_requests": 0, "fillers": []}
lock = threading.Lock()
DISC = '/realms/dpt/.well-known/openid-configuration'
CERTS = '/realms/dpt/protocol/openid-connect/certs'
TOKEN = '/realms/dpt/protocol/openid-connect/token'
HOLD_S = 6.5                                  # beyond the service's back-channel deadline (4000 ms)

def tls(cert, key):
    c = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    c.load_cert_chain(cert, key)
    return c
CTX = {'ok': tls('/idp/cert.pem', '/idp/key.pem'),
       'wrong_ca': tls('/idp/wrongca_cert.pem', '/idp/wrongca_key.pem'),        # idp.test, unpinned CA
       'wrong_host': tls('/idp/wronghost_cert.pem', '/idp/wronghost_key.pem')}  # pinned CA, other.test

class H(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    faults = False                            # only the service-facing listener (443) injects faults
    def log_message(self, *a):
        pass
    def _send(self, status, ctype, body, extra=()):
        self.send_response(status)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        for k, v in extra:
            self.send_header(k, v)
        self.send_header('Connection', 'close')
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        if self.path == DISC:
            return self._send(200, 'application/json', iss.discovery())
        if self.path == CERTS:
            if self.faults:                               # S12 (S11-BE-02): service-side key-set fetches counted
                with lock:
                    st['certs_requests'] += 1
                    mode = st['mode']
                if mode == 'certs_hang':                  # a VALID key set posted only after D_r (late result)
                    time.sleep(HOLD_S)
                    try:
                        return self._send(200, 'application/json', iss.keyset())
                    except OSError:
                        return                            # the client gave up at D_r: nothing to answer
            return self._send(200, 'application/json', iss.keyset())
        if self.path == '/t39/issued' and not self.faults:
            with lock:
                return self._send(200, 'application/json', json.dumps({"issued": st["issued"],
                                  "token_requests": st["token_requests"]}).encode())
        self._send(404, 'application/json', b'{}')
    def _token(self, body):
        with lock:
            status, ctype, raw = _sync(iss.token_post(body, {"Authorization": self.headers['Authorization']}, 0))
            if status == 200:
                t = json.loads(raw)
                st['issued'] += [t['id_token'], t['access_token']]
        return status, ctype, raw
    def do_POST(self):
        body = self.rfile.read(int(self.headers.get('Content-Length', '0')))
        if self.path == '/t39/authorize' and not self.faults:
            a = json.loads(body)
            claims = {k: (DROP if v == '__DROP__' else v) for k, v in (a.get('claims') or {}).items()}
            with lock:
                code, state = iss.authorize(a['location'], subject=a.get('subject', 't39-synthetic-sub'),
                                            claims=claims, header=a.get('header') or {})
            return self._send(200, 'application/json', json.dumps({"code": code, "state": state}).encode())
        if self.path == '/t39/counts' and not self.faults:
            with lock:
                return self._send(200, 'application/json', json.dumps(
                    {"certs_requests": st["certs_requests"], "token_requests": st["token_requests"]}).encode())
        if self.path == '/t39/mode' and not self.faults:
            mode = json.loads(body)['mode']
            set_mode(mode)
            return self._send(200, 'application/json', b'{}')
        if self.path == TOKEN and self.faults:
            with lock:
                st['token_requests'] += 1
                mode = st['mode']
            try:
                return self._fault(mode, body)
            except OSError:
                return                                    # the client gave up (deadline): nothing to answer
        self._send(404, 'application/json', b'{}')
    def _fault(self, mode, body):
        if mode == '500':
            return self._send(500, 'application/json', b'{"error":"server_error"}')
        if mode == 'hang':                                # no response within D (also: both worker slots busy)
            time.sleep(HOLD_S)
            return self._send(500, 'application/json', b'{"error":"server_error"}')
        if mode == 'redirect':
            return self._send(302, 'application/json', b'', extra=(('Location', 'https://idp.test' + TOKEN),))
        if mode == 'oversize_declared':                   # declared length above the 65536-byte cap
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', '70000')
            self.send_header('Connection', 'close')
            self.end_headers()
            self.wfile.write(b'{' + b' ' * 69998 + b'}')
            return
        if mode == 'oversize_undeclared':                 # no length, close-delimited, above the cap
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Connection', 'close')
            self.end_headers()
            self.wfile.write(b'{' + b' ' * 69998 + b'}')
            self.close_connection = True
            return
        if mode == 'slow_headers':                        # status line, then the headers stall beyond D
            self.wfile.write(b'HTTP/1.1 200 OK\r\n')
            self.wfile.flush()
            time.sleep(HOLD_S)
            return
        if mode == 'slow_drip':                           # a VALID token response whose body drips past D
            status, ctype, raw = self._token(body)
            self.send_response(status)
            self.send_header('Content-Type', ctype)
            self.send_header('Content-Length', str(len(raw)))
            self.send_header('Connection', 'close')
            self.end_headers()
            self.wfile.flush()
            end = time.monotonic() + HOLD_S
            for i in range(len(raw)):
                if time.monotonic() > end:
                    return
                self.wfile.write(raw[i:i + 1])
                self.wfile.flush()
                time.sleep(0.25)
            return
        if mode == 'slow':
            time.sleep(1.5)
        status, ctype, raw = self._token(body)
        return self._send(status, ctype, raw)

class Faulty(H):
    faults = True

class Srv(ThreadingHTTPServer):
    daemon_threads = True
    request_queue_size = 4
    def __init__(self, addr, handler, faults):
        self.faults = faults
        super().__init__(addr, handler)
    def get_request(self):
        if self.faults and st['mode'] == 'slow_connect':
            time.sleep(0.05)                              # stop accepting: the backlog stays full, SYNs drop
            raise OSError('not accepting')
        return self.socket.accept()
    def finish_request(self, request, client_address):
        mode = st['mode'] if self.faults else 'ok'
        try:
            if mode == 'slow_handshake':                  # TCP accepted, the TLS handshake never answered within D
                time.sleep(HOLD_S)
                return
            try:
                conn = CTX.get(mode, CTX['ok']).wrap_socket(request, server_side=True)
            except OSError:
                return                                    # the client refused the certificate (expected)
            try:
                conn.settimeout(15)
                self.RequestHandlerClass(conn, client_address, self)
            except OSError:
                pass                                      # the client went away (deadline): expected
            finally:
                conn.close()
        finally:
            try:
                request.close()
            except OSError:
                pass

def set_mode(mode):
    with lock:
        old = st['fillers']
        st['fillers'] = []
        st['mode'] = mode
        iss.signing = SyntheticKey('k1') if mode == 'badsig' else published   # unpublished key, same kid
    for s in old:
        s.close()
    if mode == 'slow_connect':                            # fill the accept queue so further connects stall
        for _ in range(12):
            s = socket.socket()
            s.setblocking(False)
            s.connect_ex(('127.0.0.1', 443))
            st['fillers'].append(s)

svc_side = Srv(('0.0.0.0', 443), Faulty, True)            # the service's issuer endpoint (fault injection)
control = Srv(('0.0.0.0', 8443), H, False)                # driver control and authorization, never faulted
threading.Thread(target=control.serve_forever, daemon=True).start()
print(json.dumps({"issuer": "listening"}), flush=True)
svc_side.serve_forever()
"""

DRIVER = r"""
import http.client as hc, json, os, ssl, threading, time, urllib.parse
BASE_HOST, BASE_PORT = 'svc', 8080
ISS = 'https://idp.test/realms/dpt'
ORIGIN = 'https://app.test'
ctx = ssl.create_default_context(cafile='/cfg/idp_ca.crt')
SECRETS = []                         # every sensitive value this case used (searched for in the service logs)
STEPS = []
COUNT = {"starts": 0, "failures": 0}
TIMING = []                          # S11 (BE-03): elapsed seconds of each failed callback
D_S = 4.0                            # the service's back-channel deadline D (BC-1: admission + 4000 ms)
SLOW_MIN, SLOW_MAX = D_S - 0.5, D_S + 1.0   # a stalled phase is ended AT D (not earlier, not unbounded)
FAST_MAX = 2.0                              # a refused response / certificate / full worker budget fails fast

def http(method, path, headers=None, body=None):
    c = hc.HTTPConnection(BASE_HOST, BASE_PORT, timeout=10)
    c.request(method, path, body=body, headers=headers or {})
    r = c.getresponse()
    data = r.read()
    out = (r.status, [(k.lower(), v) for k, v in r.getheaders()], data)
    c.close()
    return out

def idp(path, obj):
    c = hc.HTTPSConnection('idp.test', 8443, context=ctx, timeout=10)   # S11: control listener, never faulted
    c.request('POST', path, body=json.dumps(obj).encode(), headers={'Content-Type': 'application/json'})
    r = c.getresponse(); data = r.read(); c.close()
    return json.loads(data)

def cookies(hdrs, name):
    for k, v in hdrs:
        if k == 'set-cookie' and v.startswith(name + '='):
            return v.split(';')[0].split('=', 1)[1]
    return None

def check(label, got, want):
    STEPS.append([label, got, want, got == want])

def start(session=None):
    h = {'Origin': ORIGIN, 'Sec-Fetch-Site': 'same-origin', 'Content-Type': 'application/x-www-form-urlencoded'}
    if session:
        h['Cookie'] = '__Host-dpt-session=' + session
    s, hdrs, _ = http('POST', '/v1/auth/start/en', h, b'return=home&intent=sign_in')
    COUNT['starts'] += 1
    check('start', s, 303)
    loc = dict(hdrs).get('location', '')
    txn = cookies(hdrs, '__Host-dpt-txn')
    q = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(loc).query))
    SECRETS.extend(x for x in (txn, q.get('state'), q.get('nonce'), q.get('code_challenge')) if x)
    return loc, txn, hdrs

def authorize(loc, **kw):
    a = idp('/t39/authorize', dict(location=loc, **kw))
    SECRETS.extend([a['code'], a['state']])
    return a['code'], a['state']

def callback(txn, code, state, session=None, error=False, iss=ISS):
    q = {'error': 'access_denied', 'state': state, 'iss': iss} if error else \
        {'code': code, 'state': state, 'iss': iss, 'session_state': 't39-stack-ss'}
    c = '__Host-dpt-txn=' + txn + ('; __Host-dpt-session=' + session if session else '')
    s, hdrs, body = http('GET', '/v1/auth/callback?' + urllib.parse.urlencode(q), {'Cookie': c})
    return s, hdrs, body

def envelope(label, s, hdrs, body):
    # S12 (S11-BE-02): the full fixed failure result of EVERY failed callback response: status, no Set-Cookie, the
    # closed post30.error.v1 envelope and a present request_ref (collected as a secret for the log oracle).
    check(label, s, 401)
    check(label + ':no_set_cookie', [v for kk, v in hdrs if kk == 'set-cookie'], [])
    try:
        env = json.loads(body or b'{}')
    except ValueError:
        env = {}
    check(label + ':fixed_body', [sorted(env), env.get('schema'), env.get('code'), env.get('message')],
          [['code', 'message', 'request_ref', 'schema'], 'post30.error.v1', 'authentication_required',
           'Authentication required'])
    ref = env.get('request_ref')
    check(label + ':request_ref_present', isinstance(ref, str) and len(ref) > 0, True)
    if ref:
        SECRETS.append(ref)                    # never logged: searched for in the service's output like a secret

def fail_cb(label, *a, bound=None, **k):
    t0 = time.monotonic()
    s, hdrs, body = callback(*a, **k)
    el = round(time.monotonic() - t0, 3)
    TIMING.append([label, el])
    COUNT['failures'] += 1
    envelope(label, s, hdrs, body)
    if bound == 'slow':
        check(label + ':ends_at_D', SLOW_MIN <= el <= SLOW_MAX, True)
    elif bound == 'fast':
        check(label + ':fails_fast', el <= FAST_MAX, True)

def sign_in(label='sign_in', session=None):
    loc, txn, _ = start()
    code, state = authorize(loc)
    s, hdrs, _ = callback(txn, code, state, session=session)
    check(label, s, 200)
    secret = cookies(hdrs, '__Host-dpt-session')
    if secret:
        SECRETS.append(secret)
    return secret

def status(secret):
    s, _, body = http('GET', '/v1/session', {'Cookie': '__Host-dpt-session=' + secret})
    return s, json.loads(body).get('active') if s == 200 else None

def end(secret, want=200):
    s, hdrs, _ = http('POST', '/v1/session/end', {'Cookie': '__Host-dpt-session=' + secret, 'Origin': ORIGIN,
                                                  'Sec-Fetch-Site': 'same-origin'})
    check('end', s, want)
    return s

def mode(m):
    idp('/t39/mode', {'mode': m})

def control():
    # proves the failed-attempt budget still admits callbacks right after the case (F + O < 5 held)
    sec = sign_in('control_sign_in')
    if sec:
        end(sec)

def matched(label, *, claims=None, header=None, subject=None, token_mode=None, state_override=None,
            code_override=None, error=False, iss=ISS, bound=None):
    loc, txn, _ = start()
    kw = {}
    if claims: kw['claims'] = claims
    if header: kw['header'] = header
    if subject: kw['subject'] = subject
    code, state = authorize(loc, **kw)
    if token_mode: mode(token_mode)
    try:
        fail_cb(label, txn, code_override or code, state_override or state, error=error, iss=iss, bound=bound)
    finally:
        if token_mode: mode('ok')
    control()

CASES = {
 'boot_sign_in': lambda: (lambda s: (check('status_active', status(s), (200, True)), end(s)))(sign_in()),
 'm_provider_denial': lambda: matched('T4_provider_denial', error=True),
 'm_state_mismatch': lambda: matched('T4_state_mismatch', state_override='Z' * 43),
 'm_iss_mismatch': lambda: matched('T4_iss_mismatch', iss='https://evil.test/realms/dpt'),
 'm_token_500': lambda: matched('T7_token_endpoint_500', token_mode='500'),
 'm_invalid_grant': lambda: matched('T7_invalid_grant', code_override='G' * 32),
 'm_wrong_nonce': lambda: matched('T7_wrong_nonce', claims={'nonce': 'n' * 43}),
 'm_wrong_audience': lambda: matched('T7_wrong_audience', claims={'aud': 'other-client'}),
 'm_expired_token': lambda: matched('T7_expired_token', claims={'exp': int(time.time()) - 600,
                                                                  'iat': int(time.time()) - 900}),
 'm_unknown_kid': lambda: matched('T7_unknown_kid_cache_refresh', header={'kid': 'k-unpublished'}),
 'm_bad_signature': lambda: matched('T7_bad_signature', token_mode='badsig'),
 'm_unbound_subject': lambda: matched('T7_unbound_subject', subject='t39-unbound-sub'),
 'm_backchannel_deadline': lambda: matched('T7_backchannel_deadline', token_mode='hang', bound='slow'),
}

# S11 (S10-BE-03): the U03-T42 fault set driven through the running container. Each mode is injected by the
# synthetic issuer's service-facing listener only; status, cookie, fixed body, timing bound and logs are asserted.
T42_MODES = {'slow_connect': 'slow', 'slow_handshake': 'slow', 'slow_headers': 'slow', 'slow_drip': 'slow',
             'oversize_declared': 'fast', 'oversize_undeclared': 'fast', 'redirect': 'fast',
             'wrong_ca': 'fast', 'wrong_host': 'fast'}
for _m, _b in T42_MODES.items():
    CASES['bc_' + _m] = (lambda m=_m, b=_b: matched('T42_' + m, token_mode=m, bound=b))

def _slots_busy():
    txs = []
    for _ in range(3):
        loc, txn, _ = start()
        code, state = authorize(loc)
        txs.append((txn, code, state))
    mode('hang')
    res = {}
    def hold(i):
        t0 = time.monotonic()
        r = callback(*txs[i])
        res[i] = (r, round(time.monotonic() - t0, 3))
    th = [threading.Thread(target=hold, args=(i,)) for i in (0, 1)]
    try:
        for t in th:
            t.start()
        time.sleep(1.0)                                # both worker slots now hold a stalled token request
        fail_cb('T42_both_slots_busy_third_attempt', *txs[2], bound='fast')
    finally:
        for t in th:
            t.join()
        mode('ok')
    for i in (0, 1):
        (s, hdrs, body), el = res[i]
        COUNT['failures'] += 1
        TIMING.append(['T42_slot_holder_%d' % i, el])
        envelope('T42_slot_holder_%d' % i, s, hdrs, body)     # S12: full envelope + request_ref for the holders too
        check('T42_slot_holder_%d:ends_at_D' % i, SLOW_MIN <= el <= SLOW_MAX, True)
    control()                                          # slots were released: a sign-in succeeds again
CASES['bc_both_slots_busy'] = _slots_busy

def _refresh_waiters():
    # S12 (S11-BE-02; U03 r7 BC-7, U03-T42 r5 waiter cases): two callbacks whose ID tokens name an unpublished kid
    # trigger ONE cache-owned key-set refresh (single flight); the issuer's service-facing key-set endpoint answers
    # only after D_r. Both waiters end at their own deadline with the fixed failure; the late valid key set is
    # discarded; exactly one fetch reached the issuer; afterwards a normal sign-in succeeds (cache still usable).
    txs = []
    for _ in range(2):
        loc, txn, _ = start()
        code, state = authorize(loc, header={'kid': 'k-unpublished-waiters'})
        txs.append((txn, code, state))
    before = idp('/t39/counts', {})['certs_requests']
    mode('certs_hang')
    res = {}
    def wait_cb(i):
        t0 = time.monotonic()
        r = callback(*txs[i])
        res[i] = (r, round(time.monotonic() - t0, 3))
    th = [threading.Thread(target=wait_cb, args=(i,)) for i in (0, 1)]
    try:
        th[0].start()
        time.sleep(0.2)                                # the second waiter joins the in-flight refresh
        th[1].start()
        for t in th:
            t.join()
    finally:
        mode('ok')
    after = idp('/t39/counts', {})['certs_requests']
    check('T42_refresh_single_flight_fetches', after - before, 1)
    for i in (0, 1):
        (s, hdrs, body), el = res[i]
        COUNT['failures'] += 1
        TIMING.append(['T42_refresh_waiter_%d' % i, el])
        envelope('T42_refresh_waiter_%d' % i, s, hdrs, body)
        check('T42_refresh_waiter_%d:ends_at_D' % i, SLOW_MIN <= el <= SLOW_MAX, True)
    control()                                          # the discarded late result left the cache usable
CASES['bc_refresh_waiters'] = _refresh_waiters

# S11 (S10-BE-03): halves of the operator-driven database cases (T10, T17); the host performs the database fault,
# the mount change and the SIGHUP reload between them. Not listed as cases of their own.
def _db_refused():
    loc, txn, _ = start()
    code, state = authorize(loc)
    fail_cb(os.environ.get('T39S_LABEL', 'db_refused'), txn, code, state)

def _db_restored():
    sec = sign_in('restored_sign_in')
    check('restored_status_active', status(sec) if sec else None, (200, True))
    if sec:
        end(sec)
HELPERS = {'db_refused': _db_refused, 'db_restored': _db_restored}

def _replay():
    loc, txn, _ = start()
    code, state = authorize(loc)
    s, hdrs, _ = callback(txn, code, state)
    check('T5', s, 200)
    sec = cookies(hdrs, '__Host-dpt-session'); SECRETS.append(sec or '')
    fail_cb('T9_replay_after_completed', txn, code, state)
    end(sec)
CASES['m_replay_completed'] = _replay

def _concurrent():
    loc, txn, _ = start()
    code, state = authorize(loc)
    mode('slow')
    res = {}
    def first():
        res['a'] = callback(txn, code, state)
    t = threading.Thread(target=first); t.start()
    time.sleep(0.4)
    try:
        fail_cb('T10_concurrent_in_exchange', txn, code, state)
    finally:
        t.join(); mode('ok')
    s, hdrs, _ = res['a']
    check('T5_owner_completes', s, 200)
    sec = cookies(hdrs, '__Host-dpt-session'); SECRETS.append(sec or '')
    if sec: end(sec)
CASES['m_concurrent_in_exchange'] = _concurrent

def _end_paths():
    sec = sign_in()
    check('status_active', status(sec), (200, True))
    end(sec)
    check('status_after_end', status(sec), (200, False))
    end(sec, want=401)
CASES['s_end_and_reuse'] = _end_paths

def _at11():
    s1 = sign_in()
    loc, txn, hdrs = start(session=s1)                 # AT-11: the start revokes the active session
    check('start_clears_session_cookie', any(k == 'set-cookie' and v.startswith('__Host-dpt-session=;')
                                             for k, v in hdrs), True)
    check('old_session_inactive', status(s1), (200, False))
    code, state = authorize(loc)
    s, h2, _ = callback(txn, code, state)
    check('new_sign_in', s, 200)
    s2 = cookies(h2, '__Host-dpt-session'); SECRETS.append(s2 or '')
    if s2: end(s2)
CASES['s_at11_start_revokes'] = _at11

def _at06():
    s1 = sign_in()
    loc, txn, _ = start()
    code, state = authorize(loc)
    s, h2, _ = callback(txn, code, state, session=s1)   # AT-06: the T3 callback revokes the presented session
    check('new_sign_in', s, 200)
    s2 = cookies(h2, '__Host-dpt-session'); SECRETS.append(s2 or '')
    check('fixation_session_inactive', status(s1), (200, False))
    if s2: end(s2)
CASES['s_at06_fixation_revoked'] = _at06

def _cap():
    held = [sign_in('cap_sign_in_%d' % i) for i in range(3)]
    loc, txn, _ = start()
    code, state = authorize(loc)
    fail_cb('T7_issuance_refused_at_subject_cap', txn, code, state)
    for s in held:
        if s: end(s)
    control()
CASES['s_issuance_cap'] = _cap

name = os.environ['T39S_CASE']
if name == 'list':
    print(json.dumps(sorted(CASES)))
    raise SystemExit(0)
err = None
try:
    (CASES.get(name) or HELPERS[name])()
except Exception as e:
    err = type(e).__name__ + ': ' + str(e)[:200]
print(json.dumps({"case": name, "steps": STEPS, "secrets": SECRETS, "count": COUNT, "timing": TIMING,
                  "error": err}))
"""

# Each case's class (the accepted negative class it binds) and the budget it consumes: (starts, failures).
CASE_CLASSES = {
    "boot_sign_in": ("POSITIVE", 1, 0),
    "m_provider_denial": ("AT-08/T4 matched", 2, 1), "m_state_mismatch": ("AT-08/T4 matched", 2, 1),
    "m_iss_mismatch": ("AT-08/T4 matched", 2, 1),
    "m_token_500": ("AT-08/T7 token endpoint", 2, 1), "m_invalid_grant": ("AT-08/T7 token endpoint", 2, 1),
    "m_wrong_nonce": ("AT-08/T7 proof", 2, 1), "m_wrong_audience": ("AT-08/T7 proof", 2, 1),
    "m_expired_token": ("AT-08/T7 proof", 2, 1), "m_unknown_kid": ("AT-08/T7 proof+key cache", 2, 1),
    "m_bad_signature": ("AT-08/T7 proof", 2, 1), "m_unbound_subject": ("AT-08/T7 binding", 2, 1),
    "m_backchannel_deadline": ("AT-08/T7 back channel", 2, 1),
    "m_replay_completed": ("AT-08/T9 matched tombstone", 1, 1),
    "m_concurrent_in_exchange": ("AT-08/T10 matched", 1, 1),
    "s_end_and_reuse": ("ISSUED session end/reuse (LO-01, LO-02)", 1, 0),
    "s_at11_start_revokes": ("ISSUED AT-11", 2, 0), "s_at06_fixation_revoked": ("ISSUED AT-06", 2, 0),
    "s_issuance_cap": ("ISSUED issuance failure (cap)", 5, 1),
    # S11 (S10-BE-03): U03-T42 back-channel fault set, each a matched T7 failure followed by a control sign-in
    "bc_slow_connect": ("U03-T42 back channel: slow connect", 2, 1),
    "bc_slow_handshake": ("U03-T42 back channel: slow handshake", 2, 1),
    "bc_slow_headers": ("U03-T42 back channel: slow headers", 2, 1),
    "bc_slow_drip": ("U03-T42 back channel: slow-drip body", 2, 1),
    "bc_oversize_declared": ("U03-T42 back channel: oversized body (declared)", 2, 1),
    "bc_oversize_undeclared": ("U03-T42 back channel: oversized body (undeclared)", 2, 1),
    "bc_redirect": ("U03-T42 back channel: redirect", 2, 1),
    "bc_wrong_ca": ("U03-T42 back channel: wrong certificate (unpinned CA)", 2, 1),
    "bc_wrong_host": ("U03-T42 back channel: wrong certificate (host name)", 2, 1),
    "bc_both_slots_busy": ("U03-T42 back channel: both worker slots busy", 4, 3),
    # S12 (S11-BE-02): waiters of one cache-owned refresh whose result arrives after D_r
    "bc_refresh_waiters": ("U03-T42 r5 refresh waiters: single flight, late result discarded", 3, 2),
    # S11 (S10-BE-03): operator-driven database cases on the running container (bootstrap verification at reload)
    "db_t17_admission_attribute": ("U03-T17 admission check failure (attribute change)", 2, 1),
    "db_t10_acquisition_timeout": ("U03-T10 acquisition > 500 ms", 2, 1),
    "db_t10_lock_timeout": ("U03-T10 lock timeout", 2, 1),
    # S12 (S11-BE-02): S11 labelled this case "cancellation acknowledgement > 1000 ms", but the runtime reaches the
    # database only through bootstrap verification, which has no request deadline and never calls Broker.cancel. It
    # is kept under its true class; the cancellation branch is driven by rb_t10_cancel_ack_unacknowledged below.
    "db_t37_bootstrap_frozen_db": ("U03-T37/T10 bootstrap verification meets a lock wait, then a frozen server", 2, 1),
    # S12 (S11-BE-02): the broker's request path (Runtime.broker.run with a request deadline D) driven in the stack:
    # the same Runtime object main() uses, the service's own configuration and activation mounts, the provisioned
    # LOGIN over verify-full TLS to the stack's PostgreSQL. No HTTP request (no start or failure budget consumed).
    "rb_t10_statement_timeout": ("U03-T10 statement timeout (in-flight operation, stack database)", 0, 0),
    "rb_t10_lock_timeout": ("U03-T10 lock timeout (in-flight operation, stack database)", 0, 0),
    "rb_t10_cancel_ack_unacknowledged": ("U03-T10 cancellation acknowledgement > 1000 ms (server frozen in flight)",
                                         0, 0),
}
DB_CASES = ("db_t17_admission_attribute", "db_t10_acquisition_timeout", "db_t10_lock_timeout",
            "db_t37_bootstrap_frozen_db")
BROKER_CASES = ("rb_t10_statement_timeout", "rb_t10_lock_timeout", "rb_t10_cancel_ack_unacknowledged")
# S12: a case that needs a minimum gap after another (the unknown-kid refresh interval of PV-24 (d) is 60 s).
MIN_GAP_AFTER = {"bc_refresh_waiters": ("m_unknown_kid", 62.0)}

# S12 (S11-BE-02): the in-stack broker driver. Runs in the test image as the service user with the service's own
# configuration and activation mounts; prints {"phase": "op_started"} when the operation has begun and
# {"phase": "returned"} when run() returned, then one result line. It never prints the LOGIN or any secret.
BROKER = r"""
import asyncio, json, sys, time
sys.path.insert(0, '/app')
from service.app import Runtime
from service.config import load_config_file
from service.principal import broker as B
from service.principal.errors import SafeError
case = sys.argv[1]
out = {"case": case}
async def main():
    cfg = load_config_file()
    rt = Runtime(cfg)
    login = cfg.logins[0]
    out["verified"] = await rt.verify(login)
    snap = rt.managers[login].verified
    b = rt.broker
    seen = {}
    async def op(conn):
        seen["started_ms"] = B._now_ms()
        print(json.dumps({"phase": "op_started"}), flush=True)
        try:
            if case == "rb_t10_statement_timeout":
                await conn.execute("SELECT pg_catalog.pg_sleep(10)")
            elif case == "rb_t10_lock_timeout":
                await conn.execute("SELECT pg_catalog.pg_advisory_lock(7300339)")
            else:
                await conn.execute("SELECT pg_catalog.pg_sleep(30)")
        except BaseException as e:
            seen["ended_ms"] = B._now_ms()
            seen["exc"] = type(e).__name__
            seen["sqlstate"] = getattr(e, "sqlstate", None)
            raise
        seen["ended_ms"] = B._now_ms()
        return "unexpected result"
    t0 = B._now_ms()
    d = t0 + (4000 if case == "rb_t10_cancel_ack_unacknowledged" else 5000)
    try:
        await b.run(snap, op, deadline_ms=d)
        out["result"] = "returned_a_result"
    except SafeError as e:
        out["result"] = "SafeError:" + e.code
    t1 = B._now_ms()
    lease = b.leases[-1] if b.leases else None
    out.update({"elapsed_ms": t1 - t0, "after_deadline_ms": t1 - d, "op_started": "started_ms" in seen,
                "op_elapsed_ms": (seen["ended_ms"] - seen["started_ms"]) if "ended_ms" in seen else None,
                "op_exc": seen.get("exc"), "sqlstate": seen.get("sqlstate"),
                "statement_timeout_ms": b.last_statement_timeout_ms, "cancel_ack_ms": b.cancel_ack_ms,
                "lease_states": lease.states if lease else [], "cancel_outcome": lease.cancel_outcome if lease else None,
                "quarantined_at_return": b.cleanup_pending(), "unproven_at_return": b.unproven_connections()})
    print(json.dumps({"phase": "returned"}), flush=True)
    t2 = time.monotonic()
    while b.unproven_connections() and time.monotonic() - t2 < 40:
        await asyncio.sleep(0.25)
    out["unproven_final"] = b.unproven_connections()
    out["release_wait_s"] = round(time.monotonic() - t2, 2)
asyncio.run(main())
print(json.dumps(out), flush=True)
"""

# S11 (S10-BE-03): the operator's actions on the disposable stack (test image, root, internal network only): role
# attribute change, held table lock, backend count of the LOGIN, and a rewrite of the activation mount with the same
# binding and credential (record_version + 1) so that the SIGHUP reload re-verifies the binding.
OPERATOR = r"""
import json, os, sys, time
sys.path.insert(0, '/app')
from psycopg import sql
from service.tests.support.dbharness import Cluster
from service.tests.test_db_integrated import Mount
action, arg = sys.argv[1], sys.argv[2]
out = {"action": action}
if action in ('createdb', 'nocreatedb'):
    with Cluster().admin() as c:
        c.execute(sql.SQL('ALTER ROLE {} ' + action.upper()).format(sql.Identifier(arg)))
    out['done'] = True
elif action == 'backends':
    with Cluster().admin() as c:
        out['backends'] = c.execute("SELECT count(*) FROM pg_stat_activity WHERE usename=%s", (arg,)).fetchone()[0]
elif action == 'lockwaiters':
    with Cluster().admin() as c:
        out['lockwaiters'] = c.execute("SELECT count(*) FROM pg_stat_activity WHERE usename=%s AND "
                                       "wait_event_type='Lock'", (arg,)).fetchone()[0]
elif action == 'lockwait_watch':
    # S12 (T39 r2): poll inside ONE container, started before the SIGHUP, until a backend of the LOGIN is seen waiting
    # on a lock (or 8 s pass). A single sample from a fresh container lands after the 1000 ms lock bound has ended.
    t0, n, samples = time.monotonic(), 0, 0
    with Cluster().admin() as c:
        print(json.dumps({"watching": True}), flush=True)
        while time.monotonic() - t0 < 8.0:
            samples += 1
            n = c.execute("SELECT count(*) FROM pg_stat_activity WHERE usename=%s AND "
                          "wait_event_type='Lock'", (arg,)).fetchone()[0]
            if n >= 1:
                break
            time.sleep(0.02)
    out.update({'lockwaiters': n, 'lockwait_samples': samples,
                'lockwait_seen_after_ms': round((time.monotonic() - t0) * 1000) if n else None})
elif action == 'rolcreatedb':
    with Cluster().admin() as c:
        out['rolcreatedb'] = c.execute("SELECT rolcreatedb FROM pg_roles WHERE rolname=%s", (arg,)).fetchone()[0]
elif action == 'advlock':
    with Cluster().admin() as c:
        c.execute('SELECT pg_advisory_lock(7300339)')
        print(json.dumps({"locked": True}), flush=True)
        time.sleep(float(arg))
        c.execute('SELECT pg_advisory_unlock(7300339)')
    out['released'] = True
elif action == 'lock':
    with Cluster().admin() as c:
        with c.transaction():
            c.execute('LOCK TABLE dpt.users IN ACCESS EXCLUSIVE MODE')
            print(json.dumps({"locked": True}), flush=True)
            time.sleep(float(arg))
    out['released'] = True
elif action == 'remount':
    d = os.path.join('/act', arg)
    b = json.load(open(os.path.join(d, 'binding.json')))
    a = json.load(open(os.path.join(d, 'activation.json')))
    m = Mount('/act', arg, b['role_oid'], b['actor_ref'], b['subject'])
    m.secrets = {int(f.split('.')[1]): open(os.path.join(d, f)).read() for f in os.listdir(d)
                 if f.startswith('credential.')}
    m.record_version = a['record_version']
    m.write(binding_version=b['binding_version'], generation=b['credential_generation'], state='ACTIVE')
    for root, dirs, files in os.walk('/act'):
        for n in dirs + files:
            os.chown(os.path.join(root, n), 10001, 10001)
    out['record_version'] = m.record_version
print(json.dumps(out))
"""
SETTLE_S = 3.0          # a reload's bootstrap verification ends within ACQUIRE + checks; generous fixed wait
START_RATE, FAILED_BUDGET, WINDOW = 10, 5, 60.0


def case_findings(window: str, secrets: list) -> dict:
    """Per-case log oracle (pure; unit-tested with planted leaks in test_s9_t39_stack_detectors): the service's new
    stdout/stderr text produced during one case, checked against the static needles, every sensitive value the case
    used, the closed DG-1 shape, and the rule that only periodic DG-1 events may appear while requests are handled."""
    new_lines = [ln for ln in window.splitlines() if ln.strip()]
    return {
        "new_lines": len(new_lines),
        "static_hits": [x for x in NEEDLES if x in window],
        "secret_hits": len([s for s in secrets if s and s in window]),
        "non_dg1": [ln[:80] for ln in new_lines if not dg1_closed(ln)],
        "non_periodic": [ln[:80] for ln in new_lines if dg1_closed(ln) and json.loads(ln)["diag"] not in DG1_PERIODIC],
    }


def _step(label, got, want) -> list:
    return [label, got, want, got == want]


def operator_predicates(case: str, tl: list) -> list:
    """S12 (S11-BE-02): explicit precondition / activation / drain predicates of an operator-driven database case,
    as step rows [label, got, want, ok] that join the per-case steps (so they decide the case and the aggregate).
    Pure; unit-tested with a failed operator step, a lock that was never held and a backend that did not drain."""
    steps = []
    for i, e in enumerate(tl):
        if isinstance(e, dict) and "error" in e:
            steps.append(_step(f"operator[{i}]:{e.get('action', '?')}:no_error", e.get("error"), None))
    remounts = [e for e in tl if isinstance(e, dict) and "remount" in e]
    steps.append(_step("activation:remount_issued", len(remounts) >= 1, True))
    for i, e in enumerate(remounts):
        steps.append(_step(f"activation:remount[{i}]_applied", isinstance(e.get("remount"), int), True))
    if case in ("db_t10_lock_timeout", "db_t37_bootstrap_frozen_db"):
        steps.append(_step("precondition:lock_held", {"lock": "held"} in tl, True))
        waits = [e.get("lockwaiters") for e in tl if isinstance(e, dict) and "lockwaiters" in e]
        steps.append(_step("activation:verification_waited_on_lock",
                           bool(waits) and isinstance(waits[0], int) and max(waits) >= 1, True))
    if case in ("db_t10_acquisition_timeout", "db_t37_bootstrap_frozen_db"):
        steps.append(_step("precondition:db_paused_observed",
                           any(isinstance(e, dict) and e.get("db_paused_observed") is True for e in tl), True))
    if case == "db_t17_admission_attribute":
        flags = [e.get("rolcreatedb") for e in tl if isinstance(e, dict) and "rolcreatedb" in e]
        steps.append(_step("precondition:attribute_set_at_reload", flags[:1], [True]))
        steps.append(_step("precondition:attribute_restored", flags[1:2], [False]))
    drained = [e.get("backends_after_fault") for e in tl if isinstance(e, dict) and "backends_after_fault" in e]
    steps.append(_step("drain:backends_after_fault", drained, [0]))
    return steps


def broker_predicates(case: str, obs: dict, host: dict) -> list:
    """S12 (S11-BE-02): the intended failure MECHANISM of an in-stack broker case, not only its result: the bootstrap
    verification precondition, the operation began, the exact server error class or cancellation outcome, the lease's
    observed transitions, the timing relative to the bound that should end it, the proven release of the slot and
    the drained backends. Pure; unit-tested with a deliberately unsuccessful stub operation."""
    st = obs.get("lease_states") or []
    steps = [_step("precondition:bootstrap_verified", obs.get("verified"), True),
             _step("activation:operation_started", obs.get("op_started"), True),
             _step("response:fixed_failure", obs.get("result"), "SafeError:temporarily_unavailable"),
             _step("release:slot_proven_released", obs.get("unproven_final"), 0),
             _step("drain:backends_after_case", host.get("backends_after_case"), 0),
             _step("custody:no_secret_in_driver_output", host.get("driver_output_hits"), 0)]
    op_ms = obs.get("op_elapsed_ms")
    if case == "rb_t10_statement_timeout":
        steps += [_step("fault:sqlstate", obs.get("sqlstate"), "57014"),
                  _step("fault:statement_timeout_ms", obs.get("statement_timeout_ms"), 3000),
                  _step("fault:ended_by_statement_bound", op_ms is not None and 2900 <= op_ms <= 3600, True),
                  _step("lease:states", st, ["OPEN", "CLOSED"]),
                  _step("lease:no_cancel", obs.get("cancel_outcome"), None)]
    elif case == "rb_t10_lock_timeout":
        steps += [_step("precondition:lock_held", host.get("lock_held"), True),
                  _step("fault:sqlstate", obs.get("sqlstate"), "55P03"),
                  _step("fault:ended_by_lock_bound", op_ms is not None and 900 <= op_ms <= 1600, True),
                  _step("lease:states", st, ["OPEN", "CLOSED"]),
                  _step("lease:no_cancel", obs.get("cancel_outcome"), None)]
    elif case == "rb_t10_cancel_ack_unacknowledged":
        ack = obs.get("cancel_ack_ms") or 0
        after = obs.get("after_deadline_ms")
        steps += [_step("precondition:db_paused_in_flight", host.get("db_paused_observed"), True),
                  _step("fault:cancel_outcome", obs.get("cancel_outcome"), "unacknowledged"),
                  _step("lease:cancel_requested_then_discarded", st, ["OPEN", "CANCEL_REQUESTED", "DISCARDED"]),
                  _step("lease:never_acked", "CANCEL_ACKED" in st, False),
                  _step("fault:returned_after_ack_bound",
                        after is not None and ack > 0 and ack - 50 <= after <= 2 * ack + 1500, True)]
    else:
        steps.append(_step("case:known", case, None))
    return steps


def case_failed(f: dict) -> bool:
    return bool(f["static_hits"] or f["secret_hits"] or f["non_dg1"] or f["non_periodic"])


MOUNTED_SOURCE = ("database/migrations", "service/provisioning")


def blob_listing(root: str, subdirs=MOUNTED_SOURCE) -> list:
    """S10 (NEW-3): Git blob ids (sha1 over 'blob <size>\\0' + bytes) of every file of the source subtrees this run
    mounts, as '<blob>  <path>' sorted by path, comparable with `git ls-tree -r --format='%(objectname)  %(path)'
    <commit> -- database/migrations service/provisioning`. An empty listing is refused."""
    rows = []
    for sub in subdirs:
        for dp, dns, fns in os.walk(os.path.join(root, sub)):
            dns[:] = sorted(d for d in dns if d != "__pycache__")
            for fn in sorted(fns):
                p = os.path.join(dp, fn)
                with open(p, "rb") as fh:
                    data = fh.read()
                blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
                rows.append(blob + "  " + os.path.relpath(p, root).replace(os.sep, "/"))
    if not rows:
        raise ValueError("no mounted source files")
    return sorted(rows, key=lambda r: r.split("  ", 1)[1])


_ROW = re.compile(r"^[0-9a-f]{40}  (database/migrations|service/provisioning)/[^\s].*$")
_IMAGE_ID = re.compile(r"^sha256:[0-9a-f]{64}$")


def expected_listing(repo: str, commit: str) -> list:
    """S10 round 2 (R2-3): the independent expectation: `git ls-tree` of the declared commit for the mounted subtrees,
    in the same '<blob>  <path>' form, sorted by path."""
    out = subprocess.run(["git", "-C", repo, "ls-tree", "-r", "--format=%(objectname)  %(path)", commit, "--",
                          *MOUNTED_SOURCE], capture_output=True, text=True, check=True).stdout
    return sorted((ln for ln in out.splitlines() if ln), key=lambda r: r.split("  ", 1)[1])


def provenance_bound(p: dict) -> bool:
    """S10 (NEW-3; round 2 R2-3/R2-4): both images are named by well-formed immutable ids and every container of the
    run was started by those ids; the running service container uses the runtime image; every mounted-source row is
    a well-formed blob row of a mounted subtree; and the listing equals the expectation taken from `git ls-tree` of
    the declared commit (not a hash of itself). Anything missing fails."""
    rows = p.get("mounted_source_blobs") or []
    exp = p.get("expected_source_blobs") or []
    return bool(_IMAGE_ID.match(p.get("runtime_image_id") or "") and _IMAGE_ID.match(p.get("test_image_id") or "")
                and p.get("service_container_image_id") == p.get("runtime_image_id")
                and p.get("containers_started_by_id") is True
                and rows and all(_ROW.match(r) for r in rows)
                and p.get("expected_commit") and exp and rows == exp
                and p.get("mounted_source_listing_sha256")
                == hashlib.sha256(("\n".join(rows) + "\n").encode()).hexdigest())


def image_id(ref: str) -> str:
    return sh("docker", "image", "inspect", "--format", "{{.Id}}", ref).stdout.strip()


def main(runid: str, runtime_image: str, test_image: str, evidence_dir: str, src_dir: str, commit: str = "") -> int:
    p = f"dpt-u03-{runid}-t39s"
    net, v_pki, v_cfg, v_act, v_idp = f"{p}-net", f"{p}-pki", f"{p}-cfg", f"{p}-act", f"{p}-idp"
    db, idp, svc = f"{p}-db", f"{p}-idp", f"{p}-svc"
    octet = 16 + int(hashlib.sha256(runid.encode()).hexdigest(), 16) % 200
    subnet = f"10.231.{octet}.0/24"
    db_ip, idp_ip, svc_ip = f"10.231.{octet}.10", f"10.231.{octet}.11", f"10.231.{octet}.12"
    rec = {"resources": [net, v_pki, v_cfg, v_act, v_idp, db, idp, svc], "subnet": subnet,
           "log_policy_expected": LOG_POLICY, "per_case": [], "pacing": []}
    created = []
    src = os.path.abspath(src_dir)
    rows = blob_listing(src)
    repo = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    rec["provenance"] = {                       # S10 (NEW-3): exact images and mounted source of this run
        "runtime_image_ref": runtime_image, "runtime_image_id": image_id(runtime_image),
        "test_image_ref": test_image, "test_image_id": image_id(test_image), "db_image": DB_IMAGE,
        "mounted_source_blobs": rows,
        "mounted_source_listing_sha256": hashlib.sha256(("\n".join(rows) + "\n").encode()).hexdigest(),
        "expected_commit": commit,              # S10 round 2 (R2-3): independent expectation from git ls-tree
        "expected_source_blobs": expected_listing(repo, commit) if commit else []}
    runtime_image = rec["provenance"]["runtime_image_id"]   # R2-4: every container below starts by immutable id
    test_image = rec["provenance"]["test_image_id"]
    rec["provenance"]["containers_started_by_id"] = True
    try:
        sh("docker", "network", "create", "--internal", "--subnet", subnet, "--label", f"dpt.run={runid}", net)
        created.append(("network", net))
        for v in (v_pki, v_cfg, v_act, v_idp):
            sh("docker", "volume", "create", "--label", f"dpt.run={runid}", v); created.append(("volume", v))
        sh("docker", "run", "--rm", "--network", "none", "--user", "0:0", "-v", f"{v_pki}:/pki", "--entrypoint",
           "python", test_image, "-B", "-E", "-s", "-m", "service.tests.support.pki", "/pki")
        sh("docker", "run", "-d", "--name", db, "--label", f"dpt.run={runid}", "--network", net, "--ip", db_ip,
           "--network-alias", "db", "-e", "POSTGRES_PASSWORD_FILE=/pki/admin.pw", "-v", f"{v_pki}:/pki:ro",
           "--entrypoint", "sh", DB_IMAGE, "-c",
           "install -o postgres -g postgres -m 600 /pki/server.key /var/lib/postgresql/server.key && "
           "install -o postgres -g postgres -m 644 /pki/server.crt /var/lib/postgresql/server.crt && "
           "exec docker-entrypoint.sh postgres -c listen_addresses=* -c ssl=on "
           "-c ssl_cert_file=/var/lib/postgresql/server.crt -c ssl_key_file=/var/lib/postgresql/server.key "
           "-c ssl_min_protocol_version=TLSv1.2 -c hba_file=/pki/pg_hba.conf -c password_encryption=scram-sha-256")
        created.append(("container", db))
        setup = sh("docker", "run", "--rm", "--network", net, "--user", "0:0", "-e", "DPT_DB_HOST=db",
                   "-e", "DPT_PKI=/pki", "-v", f"{v_pki}:/pki:ro", "-v", f"{v_cfg}:/cfg", "-v", f"{v_act}:/act",
                   "-v", f"{v_idp}:/idp", "-v", f"{src}/database/migrations:/app/database/migrations:ro",
                   "-v", f"{src}/service/provisioning:/app/service/provisioning:ro", "--entrypoint", "python",
                   test_image, "-B", "-c", SETUP, db_ip, idp_ip)
        rec["setup"] = json.loads(setup.stdout.strip().splitlines()[-1])
        login = rec["setup"].pop("login")          # synthetic disposable LOGIN; the record keeps only its hash
        rec["setup"]["login_sha256_16"] = hashlib.sha256(login.encode()).hexdigest()[:16]
        sh("docker", "run", "-d", "--name", idp, "--label", f"dpt.run={runid}", "--network", net, "--ip", idp_ip,
           "--user", "0:0", "-v", f"{v_idp}:/idp:ro", "--entrypoint", "python", test_image, "-B", "-c",
           ISSUER_SERVER)
        created.append(("container", idp))
        sh("docker", "run", "-d", "--name", svc, "--label", f"dpt.run={runid}", "--network", net, "--ip", svc_ip,
           "--network-alias", "svc", "--log-driver", "json-file", "--log-opt", "max-size=1m",
           "--log-opt", "max-file=2", "--read-only", "--tmpfs", "/tmp:size=1m", "--cap-drop", "ALL",
           "--security-opt", "no-new-privileges", "-v", f"{v_cfg}:/run/dpt/config:ro",
           "-v", f"{v_act}:/run/dpt/activation:ro", runtime_image)
        created.append(("container", svc))
        helper = ("docker", "run", "--rm", "--network", net, "--add-host", f"idp.test:{idp_ip}",
                  "-v", f"{v_cfg}:/cfg:ro", "--entrypoint", "python")
        names = json.loads(sh(*helper, "-e", "T39S_CASE=list", test_image, "-B", "-c", DRIVER
                              ).stdout.strip().splitlines()[-1])
        rec["case_list"] = names
        order = ["boot_sign_in"] + [n for n in names if n != "boot_sign_in"] + list(DB_CASES) + list(BROKER_CASES)
        finished_at = {}
        operator = ("docker", "run", "--rm", "--network", net, "--user", "0:0", "-e", "DPT_DB_HOST=db",
                    "-e", "DPT_PKI=/pki", "-v", f"{v_pki}:/pki:ro", "-v", f"{v_act}:/act", "--entrypoint", "python")

        def drive(case, label=None):
            env = ("-e", f"T39S_CASE={case}") + (("-e", f"T39S_LABEL={label}") if label else ())
            out = sh(*helper, *env, test_image, "-B", "-c", DRIVER, check=False)
            return json.loads(out.stdout.strip().splitlines()[-1]) if out.stdout.strip() else {
                "case": case, "steps": [], "secrets": [], "count": {"starts": 0, "failures": 0}, "timing": [],
                "error": "driver: " + out.stderr[-200:]}

        def op(action, arg):
            r = sh(*operator, test_image, "-B", "-c", OPERATOR, action, arg, check=False)
            return json.loads(r.stdout.strip().splitlines()[-1]) if r.returncode == 0 and r.stdout.strip() else {
                "action": action, "error": r.stderr[-200:]}

        def reload_now(tl, why):
            tl.append({"remount": op("remount", login).get("record_version"), "why": why})
            sh("docker", "kill", "-s", "HUP", svc)
            time.sleep(SETTLE_S)

        def lock_watch_start():
            # S12 (T39 r2): the lock-wait observer runs from before the SIGHUP (see OPERATOR 'lockwait_watch')
            name = f"{p}-lockwatch"
            sh("docker", "run", "-d", "--name", name, "--label", f"dpt.run={runid}", "--network", net, "--user",
               "0:0", "-e", "DPT_DB_HOST=db", "-e", "DPT_PKI=/pki", "-v", f"{v_pki}:/pki:ro", "--entrypoint",
               "python", test_image, "-B", "-c", OPERATOR, "lockwait_watch", login)
            created.append(("container", name))
            for _ in range(100):                        # wait until it is connected and polling
                if '"watching": true' in sh("docker", "logs", name, check=False).stdout:
                    break
                time.sleep(0.1)
            return name

        def lock_watch_result(name):
            sh("docker", "wait", name, check=False)
            lines = sh("docker", "logs", name, check=False).stdout.strip().splitlines()
            sh("docker", "rm", "-f", name, check=False)
            try:
                return json.loads(lines[-1])
            except (IndexError, ValueError):
                return {"action": "lockwait_watch", "error": "no result"}

        def lock_holder(hold_s, tl):
            name = f"{p}-lock"
            sh("docker", "run", "-d", "--name", name, "--label", f"dpt.run={runid}", "--network", net, "--user",
               "0:0", "-e", "DPT_DB_HOST=db", "-e", "DPT_PKI=/pki", "-v", f"{v_pki}:/pki:ro", "--entrypoint",
               "python", test_image, "-B", "-c", OPERATOR, "lock", str(hold_s))
            created.append(("container", name))
            for _ in range(100):
                if '"locked"' in sh("docker", "logs", name, check=False).stdout:
                    tl.append({"lock": "held"})
                    return name
                time.sleep(0.1)
            tl.append({"lock": "NOT HELD"})
            return name

        def paused():
            return sh("docker", "inspect", "--format", "{{.State.Paused}}", db, check=False).stdout.strip() == "true"

        def broker_case(case):
            # S12 (S11-BE-02): Runtime.broker.run in the stack (see BROKER); the host injects the fault in flight.
            tl, host = [], {}
            holder = None
            if case == "rb_t10_lock_timeout":
                holder = f"{p}-advlock"
                sh("docker", "run", "-d", "--name", holder, "--label", f"dpt.run={runid}", "--network", net, "--user",
                   "0:0", "-e", "DPT_DB_HOST=db", "-e", "DPT_PKI=/pki", "-v", f"{v_pki}:/pki:ro", "--entrypoint",
                   "python", test_image, "-B", "-c", OPERATOR, "advlock", "8")
                created.append(("container", holder))
                host["lock_held"] = False
                for _ in range(100):
                    if '"locked"' in sh("docker", "logs", holder, check=False).stdout:
                        host["lock_held"] = True
                        break
                    time.sleep(0.1)
            name = f"{p}-broker-{case}"
            sh("docker", "run", "-d", "--name", name, "--label", f"dpt.run={runid}", "--network", net,
               "--user", "10001:10001", "-v", f"{v_cfg}:/run/dpt/config:ro", "-v", f"{v_act}:/run/dpt/activation:ro",
               "--entrypoint", "python", test_image, "-B", "-c", BROKER, case)
            created.append(("container", name))

            def logs():
                return sh("docker", "logs", name, check=False)
            for _ in range(300):
                if '"op_started"' in logs().stdout:
                    tl.append({"op": "started"})
                    break
                time.sleep(0.05)
            if case == "rb_t10_cancel_ack_unacknowledged":
                time.sleep(1.0)                          # before the 3000 ms statement bound can fire
                sh("docker", "pause", db); tl.append({"db": "paused in flight"})
                host["db_paused_observed"] = paused()
                for _ in range(400):
                    if '"returned"' in logs().stdout:
                        break
                    time.sleep(0.05)
                time.sleep(1.0)
                sh("docker", "unpause", db); tl.append({"db": "unpaused"})
            sh("docker", "wait", name, check=False)
            out = logs()
            sh("docker", "rm", "-f", name, check=False)
            if holder:
                sh("docker", "wait", holder, check=False); sh("docker", "rm", "-f", holder, check=False)
            lines = [ln for ln in out.stdout.strip().splitlines() if ln.strip()]
            try:
                obs = json.loads(lines[-1]) if lines else {}
            except ValueError:
                obs = {}
            host["driver_output_hits"] = (sum(1 for n in NEEDLES if n in out.stdout + out.stderr)
                                          + int(login in out.stdout + out.stderr))
            host["driver_stderr_tail"] = out.stderr[-300:] if obs.get("case") != case else ""
            t0, n = time.monotonic(), None
            while time.monotonic() - t0 < 15.0:
                n = op("backends", login).get("backends")
                if n == 0:
                    break
                time.sleep(0.5)
            host["backends_after_case"] = n
            steps = broker_predicates(case, obs, host)
            return {"case": case, "steps": steps, "secrets": [login], "count": {"starts": 0, "failures": 0},
                    "timing": [[case, obs.get("elapsed_ms")]], "operator": tl, "broker_observation": obs,
                    "broker_host": host, "error": None if obs.get("case") == case else "broker driver: no result"}

        def backends_drained(tl, wait_s=15.0):
            # T10/T17 "connection discarded": no backend of the LOGIN lingers once the fault is gone
            t0, n = time.monotonic(), None
            while time.monotonic() - t0 < wait_s:
                n = op("backends", login).get("backends")
                if n == 0:
                    break
                time.sleep(0.5)
            tl.append({"backends_after_fault": n, "drain_s": round(time.monotonic() - t0, 1)})
            return n

        def db_case(case):
            # S11 (S10-BE-03): fault -> remount + SIGHUP (the reload's bootstrap verification meets the fault) ->
            # fault removed -> refused sign-in (the generation stays stopped) -> remount + SIGHUP -> sign-in works.
            tl, extra = [], []
            if case == "db_t17_admission_attribute":
                tl.append(op("createdb", login))
                tl.append(op("rolcreatedb", login))      # S12: the attribute really is set when the reload runs
                reload_now(tl, "attribute changed")
                tl.append(op("nocreatedb", login))       # restored BEFORE the probe: the stop must still hold
                tl.append(op("rolcreatedb", login))
            elif case == "db_t10_acquisition_timeout":
                sh("docker", "pause", db); tl.append({"db": "paused"})
                tl.append({"db_paused_observed": paused()})
                reload_now(tl, "database paused")
                sh("docker", "unpause", db); tl.append({"db": "unpaused"})
            elif case == "db_t10_lock_timeout":
                name = lock_holder(6, tl)
                watch = lock_watch_start()               # S12 (T39 r2): observing from before the reload
                tl.append({"remount": op("remount", login).get("record_version"), "why": "dpt.users locked"})
                sh("docker", "kill", "-s", "HUP", svc)
                tl.append(lock_watch_result(watch))      # the verification actually waited on the lock
                time.sleep(SETTLE_S)
                sh("docker", "wait", name, check=False); sh("docker", "rm", "-f", name, check=False)
                tl.append({"lock": "released"})
            elif case == "db_t37_bootstrap_frozen_db":
                name = lock_holder(30, tl)
                watch = lock_watch_start()               # S12 (T39 r2): observing from before the reload
                tl.append({"remount": op("remount", login).get("record_version"), "why": "lock wait then freeze"})
                sh("docker", "kill", "-s", "HUP", svc)
                tl.append(lock_watch_result(watch))      # returns on the first observed lock wait
                sh("docker", "pause", db); tl.append({"db": "paused during lock wait"})
                tl.append({"db_paused_observed": paused()})
                time.sleep(8.0)                          # bootstrap bounds elapse while the server is frozen
                sh("docker", "unpause", db); tl.append({"db": "unpaused"})
                sh("docker", "rm", "-f", name, check=False); tl.append({"lock": "holder removed"})
            backends_drained(tl)
            r1 = drive("db_refused", label=case + ":refused_after_fault")
            reload_now(tl, "fault removed, record rewritten")
            r2 = drive("db_restored")
            extra.append(login)                          # the LOGIN must never reach the service's output either
            preds = operator_predicates(case, tl)        # S12 (S11-BE-02): explicit, and they decide the case
            return {"case": case, "steps": preds + r1["steps"] + r2["steps"],
                    "secrets": r1["secrets"] + r2["secrets"] + extra,
                    "count": {k: r1["count"][k] + r2["count"][k] for k in ("starts", "failures")},
                    "timing": r1.get("timing", []) + r2.get("timing", []), "operator": tl,
                    "error": r1["error"] or r2["error"]}
        for _ in range(100):                                   # wait for the service to answer before the baseline
            if sh("docker", "logs", svc).stdout.count('"diag"') >= 2 and '"start"' in sh("docker", "logs", svc).stdout:
                break
            time.sleep(0.3)
        base = sh("docker", "logs", svc)
        seen_out, seen_err = len(base.stdout), len(base.stderr)
        rec["startup_lines"] = [ln for ln in (base.stdout + base.stderr).splitlines() if ln.strip()]
        starts, fails = [], []
        for name in order:
            cls, need_s, need_f = CASE_CLASSES.get(name, ("UNMAPPED", 9, 4))
            gap = MIN_GAP_AFTER.get(name)
            if gap and gap[0] in finished_at:                   # S12: PV-24 (d) unknown-kid interval respected
                wait = gap[1] - (time.monotonic() - finished_at[gap[0]])
                if wait > 0:
                    time.sleep(wait)
            while True:                                         # pacing under the frozen rolling-60 s limits
                now = time.monotonic()
                starts = [t for t in starts if now - t < WINDOW + 2]
                fails = [t for t in fails if now - t < WINDOW + 2]
                if len(starts) + need_s <= START_RATE - 1 and len(fails) + need_f <= FAILED_BUDGET - 1:
                    break
                time.sleep(1.0)
            rec["pacing"].append({"case": name, "starts_in_window": len(starts), "failures_in_window": len(fails)})
            res = (db_case(name) if name in DB_CASES else broker_case(name) if name in BROKER_CASES
                   else drive(name))
            t1 = time.monotonic()
            finished_at[name] = t1        # stamp AFTER the case: every request it made happened at or before t1, so
            starts += [t1] * res["count"]["starts"]     # pruning at t1 + WINDOW never forgets a request the
            fails += [t1] * res["count"]["failures"]    # service's rolling window still counts (S9 run t39s-b)
            cur = sh("docker", "logs", svc)
            new_out, new_err = cur.stdout[seen_out:], cur.stderr[seen_err:]
            seen_out, seen_err = len(cur.stdout), len(cur.stderr)
            secrets = [s for s in res["secrets"] if s]
            rec["per_case"].append({
                "case": name, "class": cls, "steps": res["steps"], "error": res["error"], "count": res["count"],
                "timing": res.get("timing", []), "operator": res.get("operator", []),
                "broker_observation": res.get("broker_observation"), "broker_host": res.get("broker_host"),
                "secret_count": len(secrets),
                "secret_sha256": sorted(hashlib.sha256(s.encode()).hexdigest()[:16] for s in secrets),
                **case_findings(new_out + new_err, secrets)})
            rec.setdefault("_all_secrets", []).extend(secrets)
        issued = sh(*helper, "-e", "T39S_CASE=list", test_image, "-B", "-c",
                    "import http.client,ssl,json;c=http.client.HTTPSConnection('idp.test',8443,context="
                    "ssl.create_default_context(cafile='/cfg/idp_ca.crt'),timeout=10);c.request('GET','/t39/issued');"
                    "print(c.getresponse().read().decode())")
        iss = json.loads(issued.stdout.strip().splitlines()[-1])
        rec["issuer_token_requests"], tokens = iss["token_requests"], iss["issued"]
        rec["issuer_tokens_minted"] = len(tokens)
        logs = sh("docker", "logs", svc)
        rec["stdout"], rec["stderr"] = logs.stdout, logs.stderr
        info = json.loads(sh("docker", "inspect", svc).stdout)[0]
        rec["log_config"], rec["running"] = info["HostConfig"]["LogConfig"], info["State"]["Running"]
        rec["provenance"]["service_container_image_id"] = info.get("Image")
        rec["provenance"]["service_container_manifest_digest"] = (info.get("ImageManifestDescriptor") or {}).get("digest")
        log_path = info.get("LogPath") or ""
        rec["log_path_basename"] = os.path.basename(log_path)
        lister = (sh("docker", "run", "--rm", "--network", "none", "--user", "0:0", "-v",
                     f"{os.path.dirname(log_path)}:/logs:ro", "--entrypoint", "python", test_image, "-B", "-c",
                     "import json,os,sys;b=sys.argv[1];fs=sorted(f for f in os.listdir('/logs') if f==b or "
                     "f.startswith(b+'.'));print(json.dumps({f:open('/logs/'+f,encoding='utf-8').read() for f in fs}))",
                     rec["log_path_basename"], check=False) if log_path else None)
        rec["persisted_files"] = (json.loads(lister.stdout.strip().splitlines()[-1])
                                  if lister is not None and lister.returncode == 0 else {})
    finally:
        for kind, name in reversed(created):
            if kind == "container":
                # S13 (S12 review housekeeping): -v also removes the container's anonymous volumes (the
                # PostgreSQL image's data VOLUME), so a disposable run leaves no unlabelled volume behind
                sh("docker", "rm", "-fv", name, check=False)
            elif kind == "volume":
                sh("docker", "volume", "rm", name, check=False)
            else:
                sh("docker", "network", "rm", name, check=False)
        rec["leftover_containers"] = sh("docker", "ps", "-a", "--filter", f"label=dpt.run={runid}", "-q").stdout.strip()
        rec["leftover_volumes"] = sh("docker", "volume", "ls", "--filter", f"label=dpt.run={runid}", "-q").stdout.strip()
    all_secrets = rec.pop("_all_secrets", []) + tokens
    lines = [ln for ln in (rec["stdout"] + rec["stderr"]).splitlines() if ln.strip()]
    persisted = []
    malformed = 0
    for text in rec["persisted_files"].values():
        for raw in text.splitlines():
            if raw.strip():
                try:
                    persisted.append(json.loads(raw)["log"].rstrip("\n"))
                except (ValueError, KeyError, TypeError):
                    malformed += 1
    persisted = [ln for ln in persisted if ln.strip()]
    blob = rec["stdout"] + rec["stderr"] + "\n".join(persisted)
    step_fail = [[c["case"], s] for c in rec["per_case"] for s in c["steps"] if not s[3]]
    pred_fail = [x for x in step_fail if str(x[1][0]).split(":")[0] in
                 ("precondition", "activation", "fault", "drain", "release", "lease", "response", "custody")
                 or str(x[1][0]).startswith("operator[")]
    rec["checks"] = {
        "cases_run": len(rec["per_case"]),
        "unmapped_cases": [c["case"] for c in rec["per_case"] if c["class"] == "UNMAPPED"],
        "driver_errors": [[c["case"], c["error"]] for c in rec["per_case"] if c["error"]],
        "step_failures": step_fail,
        "predicate_failures": pred_fail,             # S12: subset of step_failures, reported explicitly
        "broker_cases_run": len([c for c in rec["per_case"] if c["case"] in BROKER_CASES]),
        "per_case_failures": [c["case"] for c in rec["per_case"] if case_failed(c)],
        "global_static_hits": [n for n in NEEDLES if n in blob],
        "global_secret_hits": len([s for s in all_secrets if s and s in blob]),
        "secrets_checked": len(all_secrets),
        "only_dg1_lines": all(dg1_closed(ln) for ln in lines),
        "log_policy_matches": rec["log_config"] == LOG_POLICY,
        "persisted_readable": bool(rec["persisted_files"]),
        "persisted_malformed_records": malformed,
        "persisted_only_dg1_lines": bool(persisted) and all(dg1_closed(ln) for ln in persisted),
        "persisted_matches_streams": sorted(persisted) == sorted(lines),
        "lifecycle_seen": sorted({json.loads(ln)["diag"] for ln in lines if dg1_closed(ln)}),
        "classes_covered": sorted({c["class"] for c in rec["per_case"]}),
        "issuer_token_requests": rec["issuer_token_requests"],
        "provenance_bound": provenance_bound(rec["provenance"]),
    }
    c = rec["checks"]
    ok = (c["cases_run"] == len(CASE_CLASSES) and not c["unmapped_cases"] and not c["driver_errors"]
          and not c["step_failures"] and not c["predicate_failures"] and c["broker_cases_run"] == len(BROKER_CASES)
          and not c["per_case_failures"] and not c["global_static_hits"]
          and c["global_secret_hits"] == 0 and c["secrets_checked"] > 0 and c["only_dg1_lines"]
          and c["log_policy_matches"] and rec["running"] and not rec["leftover_containers"]
          and not rec["leftover_volumes"] and c["persisted_readable"] and c["persisted_malformed_records"] == 0
          and c["persisted_only_dg1_lines"] and c["persisted_matches_streams"]
          and "start" in c["lifecycle_seen"] and "config_valid" in c["lifecycle_seen"] and c["provenance_bound"])
    rec["result"] = "PASS" if ok else "FAIL"
    with open(os.path.join(evidence_dir, "t39_stack_running_container.json"), "w", encoding="utf-8") as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
    print(json.dumps({"result": rec["result"], "checks": rec["checks"]}, indent=1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:7]))

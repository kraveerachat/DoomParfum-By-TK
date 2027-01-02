"""U03-T39 driver (host side): audit custody in the RUNNING runtime container.

    python service/tests/t39_driver.py <runid> <runtime image> <test image> <evidence dir>

Creates only uniquely named resources (prefix dpt-u03-<runid>-t39-): one internal network, one config volume,
the service container (runtime image, fixed log-driver policy json-file / max-size 1m / max-file 2: the DG-4
policy fixed by this implementation, recorded for review) and short-lived helper containers (test image). It
drives the negative tests over HTTP, then inspects stdout, stderr, the container's log configuration and, where
the engine exposes it, the persisted log file; it then removes exactly the resources it created. No global
cleanup; no published port; no egress.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys

LOG_POLICY = {"Type": "json-file", "Config": {"max-size": "1m", "max-file": "2"}}

SETUP = r"""
import json, os, sys
sys.path.insert(0, '/app')
from service.tests.support.pki import TestCA
ca = TestCA('dpt-u03 t39 throw-away CA')
open('/cfg/ca.crt', 'wb').write(ca.cert_pem())
open('/cfg/client.secret', 'w').write('t39-synthetic-client-secret\n')
base = 'https://idp.test/realms/dpt/protocol/openid-connect'
cfg = {"database": {"host_address": "10.255.255.1", "port": 5432, "dbname": "dpt_u03", "server_hostname": "db",
                    "ca_file": "/run/dpt/config/ca.crt", "group_role": "dpt_catalogue_reader"},
       "activation_dir": "/run/dpt/activation", "listen_host": "0.0.0.0", "listen_port": 8080, "logins": [],
       "oidc": {"issuer": "https://idp.test/realms/dpt", "client_id": "dpt-read-service",
                "redirect_uri": "https://app.test/v1/auth/callback", "authorization_endpoint": base + "/auth",
                "token_endpoint": base + "/token", "jwks_uri": base + "/certs",
                "discovery_url": "https://idp.test/realms/dpt/.well-known/openid-configuration", "config_version": 1,
                "client_secret_file": "/run/dpt/config/client.secret", "ca_file": "/run/dpt/config/ca.crt",
                "address_map": {"idp.test:443": "10.255.255.2:443"}, "canonical_origin": "https://app.test"}}
open('/cfg/service.json', 'w').write(json.dumps(cfg))
for f in os.listdir('/cfg'):
    os.chmod('/cfg/' + f, 0o444)
"""

DRIVE = r"""
import json, time, urllib.request, urllib.error
BASE = 'http://svc:8080'
for _ in range(100):
    try:
        urllib.request.urlopen(BASE + '/v1/session', timeout=1); break
    except urllib.error.HTTPError:
        break
    except Exception:
        time.sleep(0.2)
CK = '__Host-dpt-session=' + 'S' * 43
cases = [('GET', '/v1/session', {'Cookie': CK}, None),
         ('POST', '/v1/session/end', {'Cookie': CK}, None),
         ('GET', '/v1/auth/callback?code=t39CODEtoken&state=' + 'Q' * 43 + '&iss=https%3A%2F%2Fidp.test%2Frealms%2Fdpt&session_state=t39ss',
          {'Cookie': '__Host-dpt-txn=' + 'H' * 43}, None),
         ('POST', '/v1/auth/start/en', {'Origin': 'https://evil.test', 'Content-Type': 'application/x-www-form-urlencoded'}, b'return=home'),
         ('POST', '/v1/auth/start/en', {'Origin': 'https://app.test', 'Sec-Fetch-Site': 'same-origin',
                                        'Content-Type': 'application/x-www-form-urlencoded'}, b'return=home&intent=sign_in'),
         ('GET', '/v1/auth/start/en', {}, None), ('POST', '/v1/auth/callback', {}, None),
         ('GET', '/' + 'a' * 3000, {}, None), ('GET', '/v1/catalogue', {'Cookie': CK}, None)]
# S4 (review R6/T39): negative paths, each with the status the contract requires (None: recorded only).
cases = [c + (None,) for c in cases]
cases[5] = cases[5][:4] + ((405, 'POST'),)
cases[6] = cases[6][:4] + ((405, 'GET'),)
cases += [('POST', '/v1/session/end', {'Cookie': CK, 'Origin': 'https://evil.test'}, None, (400, None)),
          ('POST', '/v1/session/end', {'Cookie': CK}, None, (400, None)),
          ('HEAD', '/v1/session', {}, None, (404, None)),
          ('GET', '/v1/session/', {}, None, (404, None)),
          ('GET', '/v1/%73ession', {}, None, (404, None)),
          ('DELETE', '/v1/auth/callback', {}, None, (405, 'GET')),
          ('PUT', '/v1/auth/start/th', {}, None, (405, 'POST')),
          ('GET', '/v1/session', {'Content-Type': 'text/plain'}, b'abc', (400, None)),
          ('GET', '/v1/session', {'Cookie': '__Host-dpt-session=' + 'S' * 5000}, None, None)]
# S6 (independent S5 review, T39 "the driver's selected requests do not cover every required negative case"): one
# case per remaining HTTP-observable refusal class of the in-process negative suites (AT-01, AT-14, U03 r7 §6
# admission, AT-08 inputs, LO-01/LO-02). The expected status is the contract's where it is fixed.
_START = {'Origin': 'https://app.test', 'Sec-Fetch-Site': 'same-origin',
          'Content-Type': 'application/x-www-form-urlencoded'}
_TXN = {'Cookie': '__Host-dpt-txn=' + 'H' * 43}
cases += [('POST', '/v1/auth/start/en', {k: v for k, v in _START.items() if k != 'Origin'}, b'return=home&intent=sign_in', (400, None)),
          ('POST', '/v1/auth/start/en', dict(_START, **{'Sec-Fetch-Site': 'cross-site'}), b'return=home&intent=sign_in', (400, None)),
          ('POST', '/v1/auth/start/en?x=1', _START, b'return=home&intent=sign_in', (400, None)),
          ('POST', '/v1/auth/start/th', dict(_START, **{'Content-Type': 'application/json'}), b'{}', (400, None)),
          ('POST', '/v1/auth/start/en', _START, b'return=home&intent=sign_in&pad=' + b'p' * 300, (400, None)),
          ('POST', '/v1/auth/start/en', _START, b'return=nowhere&intent=sign_in', (400, None)),
          ('POST', '/v1/auth/start/en', dict(_START, Cookie='__Host-dpt-txn=a; __Host-dpt-txn=b'), b'return=home&intent=sign_in', (400, None)),
          ('POST', '/v1/auth/start/en', dict(_START, **{'Content-Encoding': 'gzip'}), b'return=home', (400, None)),
          ('GET', '/v1/auth/callback?code=t39CODEtoken&iss=https%3A%2F%2Fidp.test%2Frealms%2Fdpt', _TXN, None, (401, None)),
          ('GET', '/v1/auth/callback?code=t39CODEtoken&state=' + 'Q' * 43, {}, None, (401, None)),
          ('GET', '/v1/auth/callback?error=access_denied&state=' + 'Q' * 43 + '&iss=https%3A%2F%2Fidp.test%2Frealms%2Fdpt', _TXN, None, (401, None)),
          ('GET', '/v1/auth/callback?code=t39CODEtoken&state=' + 'Q' * 43 + '&code=x2', _TXN, None, (401, None)),
          ('GET', '/v1/session', {'X-Fill': 'f' * 17000}, None, None),   # the server's own head limit may answer first: recorded
          ('POST', '/v1/session/end', {'Origin': 'https://app.test', 'Sec-Fetch-Site': 'same-origin'}, None, (401, None)),
          ('POST', '/v1/session/end', {'Origin': 'https://app.test', 'Sec-Fetch-Site': 'same-site', 'Cookie': CK}, None, (400, None)),
          ('GET', '/v1/session?x=1', {'Cookie': CK}, None, (404, None))]
# S5 (review T15/T39): the host drives one case per helper run and inspects the streams after each case.
import os
_sel = os.environ.get('T39_CASE')
if _sel == 'count':
    print(json.dumps(len(cases)))
    raise SystemExit(0)
if _sel is not None:
    cases = [cases[int(_sel)]]
out = []
for m, p, h, b, want in cases:
    req = urllib.request.Request(BASE + p, data=b, headers=h, method=m)
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None
    try:
        r = urllib.request.build_opener(NoRedirect).open(req, timeout=5)
        status, allow = r.status, r.headers.get('Allow')
    except urllib.error.HTTPError as e:
        status, allow = e.code, e.headers.get('Allow')
    except Exception as e:  # S6: a refusal below the application (connection closed) is recorded, not fatal
        status, allow = 'transport:' + type(e).__name__, None
    ok = None if want is None else (status == want[0] and allow == want[1])
    out.append([m, p[:40], status, allow, ok])
print(json.dumps(out))
"""

NEEDLES = ["S" * 43, "H" * 43, "Q" * 43, "t39CODEtoken", "t39ss", "t39-synthetic-client-secret", "dpta_", "Traceback",
           "SQLSTATE", "request_ref", "actor", "/v1/", "GET ", "POST "]


DG1_EVENTS = ("start", "config_valid", "counters", "health", "stop")

# S7 (S6 split review, T39 "Require the closed DG-1 shape and approved values, and map each applicable negative to
# its process/container log oracle"). Independent statement of DG-1 for a valid-configuration run (U03 r7 §5D DG-1
# and DG-2): a lifecycle/health line is EXACTLY {"diag": <event>, "outcome": <fixed word>}; a counters line is
# {"diag": "counters"} plus approved aggregate integer fields only. The runtime has no counters emitter, so the
# approved counter field set is EMPTY and any counters line with a field fails. No other key, value or type passes.
DG1_LIFECYCLE = {"start": ("ok",), "config_valid": ("ok",), "health": ("ok", "failed"), "stop": ("ok", "")}
DG1_COUNTER_FIELDS: frozenset = frozenset()
DG1_PERIODIC = ("health", "counters")      # the only DG-1 events that may appear while a request is handled


def dg1_closed(line: str) -> bool:
    """True only for a line of exactly the DG-1 shape with approved values (no extra field, no other type)."""
    try:
        obj = json.loads(line, object_pairs_hook=lambda ps: dict(ps) if len({k for k, _ in ps}) == len(ps)
                         else (_ for _ in ()).throw(ValueError("duplicate key")))
    except ValueError:
        return False
    if not isinstance(obj, dict) or not isinstance(obj.get("diag"), str):
        return False
    ev = obj["diag"]
    if ev == "counters":
        rest = {k: v for k, v in obj.items() if k != "diag"}
        return set(rest) <= DG1_COUNTER_FIELDS and all(type(v) is int for v in rest.values())
    return (ev in DG1_LIFECYCLE and set(obj) == {"diag", "outcome"} and isinstance(obj["outcome"], str)
            and obj["outcome"] in DG1_LIFECYCLE[ev])


# Per-case map: driver case index -> (refusal class, in-process negative suites that own that class). The required
# classes are stated independently of the case list; T39 fails if a class has no running-container case, if the map
# and the case list differ in length, or if a named suite does not exist in the test image.
REQUIRED_CLASSES = ("AT-01", "AT-04", "AT-08", "AT-14", "ADM-6", "LO-01", "LO-02", "PATH")
_S = {"AT-01": ("test_oidc_routes.AT01_AT14_Start", "test_s4_routes.S4_SessionEnd"),
      "AT-04": ("test_oidc_routes.AT04_Methods", "test_s4_routes.S4_AT04_APIRoute"),
      "AT-08": ("test_oidc_routes.AT08_Callback", "test_s4_routes.S4_AT08_Causes"),
      "AT-14": ("test_oidc_routes.AT01_AT14_Start",),
      "ADM-6": ("test_static_startup.T28_HTTPAdmission",),
      "LO-01": ("test_s4_routes.S4_SessionEnd",),
      "LO-02": ("test_s4_routes.S4_SessionEnd", "test_units.T06_T07_Sessions"),
      "PATH": ("test_error_envelope.Envelope_App", "test_static_startup.T28_HTTPAdmission"),
      "START": ("test_oidc_routes.AT01_AT14_Start",)}
CASE_CLASSES = ["LO-02", "AT-01", "AT-08", "AT-01", "START", "AT-04", "AT-04", "ADM-6", "PATH",       # 0-8
                "AT-01", "AT-01", "AT-04", "PATH", "PATH", "AT-04", "AT-04", "ADM-6", "ADM-6",        # 9-17
                "AT-01", "AT-01", "AT-14", "AT-14", "ADM-6", "AT-14", "AT-14", "ADM-6",               # 18-25
                "AT-08", "AT-08", "AT-08", "AT-08", "ADM-6", "LO-01", "AT-01", "PATH"]                # 26-33
CASE_MAP = [(c, _S[c]) for c in CASE_CLASSES]
SUITE_CHECK = r"""
import importlib, json, sys
sys.path.insert(0, '/app')
names = sorted({s for c in json.loads(sys.argv[1]) for s in c[1]})
missing = []
for n in names:
    mod, cls = n.split('.')
    try:
        if not hasattr(importlib.import_module('service.tests.' + mod), cls):
            missing.append(n)
    except Exception as e:
        missing.append(n + ' (' + type(e).__name__ + ')')
print(json.dumps(missing))
"""


def sh(*args, check=True, capture=True):
    r = subprocess.run(list(args), capture_output=capture, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f"{args[:3]} failed: {r.stderr[-500:]}")
    return r


def _image_id(ref: str) -> str:
    return sh("docker", "image", "inspect", "--format", "{{.Id}}", ref).stdout.strip()


def _provenance_bound(p: dict) -> bool:
    """S10: both image ids resolved, and the inspected service container runs exactly the runtime image id."""
    return (bool(re.match(r"^sha256:[0-9a-f]{64}$", p.get("runtime_image_id") or ""))
            and bool(re.match(r"^sha256:[0-9a-f]{64}$", p.get("test_image_id") or ""))
            and p.get("containers_started_by_id") is True
            and p.get("service_container_image_id") == p["runtime_image_id"])


def main(runid: str, runtime_image: str, test_image: str, evidence_dir: str) -> int:
    p = f"dpt-u03-{runid}-t39"
    net, vol, svc = f"{p}-net", f"{p}-cfg", f"{p}-svc"
    rec = {"resources": [net, vol, svc], "log_policy_expected": LOG_POLICY}
    # S10 (Codex S10 IMP review NEW-3, applied to phase 1 too): the result names the immutable image ids it ran
    rec["provenance"] = {"runtime_image_ref": runtime_image, "test_image_ref": test_image,
                         "runtime_image_id": _image_id(runtime_image), "test_image_id": _image_id(test_image)}
    runtime_image = rec["provenance"]["runtime_image_id"]   # S10 round 2 (R2-4): every container starts by id
    test_image = rec["provenance"]["test_image_id"]
    rec["provenance"]["containers_started_by_id"] = True
    created = []
    try:
        sh("docker", "network", "create", "--internal", "--label", f"dpt.run={runid}", net); created.append(("network", net))
        sh("docker", "volume", "create", "--label", f"dpt.run={runid}", vol); created.append(("volume", vol))
        sh("docker", "run", "--rm", "--network", "none", "--user", "0:0", "-v", f"{vol}:/cfg", "--entrypoint", "python",
           test_image, "-B", "-c", SETUP)
        sh("docker", "run", "-d", "--name", svc, "--label", f"dpt.run={runid}", "--network", net, "--network-alias", "svc",
           "--log-driver", "json-file", "--log-opt", "max-size=1m", "--log-opt", "max-file=2",
           "--read-only", "--tmpfs", "/tmp:size=1m", "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
           "-v", f"{vol}:/run/dpt/config:ro", runtime_image); created.append(("container", svc))
        # S5: one helper run per negative case; after EACH case the service's new stdout/stderr is inspected.
        helper = ("docker", "run", "--rm", "--network", net, "--entrypoint", "python")
        n = json.loads(sh(*helper, "-e", "T39_CASE=count", test_image, "-B", "-c", DRIVE).stdout.strip().splitlines()[-1])
        rec["case_map_length"], rec["case_count"] = len(CASE_MAP), n
        rec["missing_suites"] = json.loads(sh("docker", "run", "--rm", "--network", "none", "--entrypoint", "python",
                                              test_image, "-B", "-c", SUITE_CHECK, json.dumps(CASE_MAP)
                                              ).stdout.strip().splitlines()[-1])
        rec["driven"], rec["per_case"] = [], []
        # S7: the count helper above first waits until the service answers, so its start-up lines are already
        # written; they are the baseline, and each case's window then holds only what that request produced.
        base = sh("docker", "logs", svc)
        seen_out, seen_err = len(base.stdout), len(base.stderr)
        rec["startup_lines"] = [ln for ln in (base.stdout + base.stderr).splitlines() if ln.strip()]
        for i in range(n):
            drive = sh(*helper, "-e", f"T39_CASE={i}", test_image, "-B", "-c", DRIVE)
            case = json.loads(drive.stdout.strip().splitlines()[-1])[0]
            rec["driven"].append(case)
            cur = sh("docker", "logs", svc)
            new_out, new_err = cur.stdout[seen_out:], cur.stderr[seen_err:]
            seen_out, seen_err = len(cur.stdout), len(cur.stderr)
            new_lines = [ln for ln in (new_out + new_err).splitlines() if ln.strip()]
            cls, suites = CASE_MAP[i] if i < len(CASE_MAP) else ("UNMAPPED", ())
            rec["per_case"].append({"case": i, "method": case[0], "path": case[1], "status": case[2],
                                    "class": cls, "suites": list(suites),
                                    "new_lines": len(new_lines),
                                    "hits": [x for x in NEEDLES if x in new_out + new_err],
                                    "non_dg1": [ln[:80] for ln in new_lines if not dg1_closed(ln)],
                                    # S7: a request never produces a lifecycle line; only periodic DG-1 may appear
                                    "non_periodic": [ln[:80] for ln in new_lines if dg1_closed(ln)
                                                     and json.loads(ln)["diag"] not in DG1_PERIODIC]})
        logs = sh("docker", "logs", svc)
        rec["stdout"], rec["stderr"] = logs.stdout, logs.stderr
        info = json.loads(sh("docker", "inspect", svc).stdout)[0]
        rec["provenance"]["service_container_image_id"] = info.get("Image")
        rec["log_config"] = info["HostConfig"]["LogConfig"]
        rec["running"] = info["State"]["Running"]
        log_path = info.get("LogPath") or ""
        rec["log_path_basename"] = os.path.basename(log_path)
        # S6 (independent S5 review, T39): the host's persisted log files, the current file AND every rotation
        # file of this container (json-file names them <base>.1, <base>.2, ...), each read and recorded per file.
        lister = (sh("docker", "run", "--rm", "--network", "none", "--user", "0:0", "-v",
                     f"{os.path.dirname(log_path)}:/logs:ro", "--entrypoint", "python", test_image, "-B", "-c",
                     "import json,os,sys;b=sys.argv[1];fs=sorted(f for f in os.listdir('/logs') if f==b or "
                     "f.startswith(b+'.'));print(json.dumps({f:open('/logs/'+f,encoding='utf-8').read() for f in fs}))",
                     rec["log_path_basename"], check=False) if log_path else None)
        if lister is not None and lister.returncode == 0:
            rec["persisted_files"] = json.loads(lister.stdout.strip().splitlines()[-1])
            rec["persisted_log"] = "".join(rec["persisted_files"].values())
        else:
            rec["persisted_files"] = {}
            rec["persisted_log"] = ("NOT READABLE from this host ("
                                    + ((lister.stderr if lister else "no LogPath")[-200:]) + ")")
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
        left = sh("docker", "ps", "-a", "--filter", f"label=dpt.run={runid}", "-q").stdout.strip()
        rec["leftover_containers"] = left
    readable = bool(rec["persisted_files"]) and not rec["persisted_log"].startswith("NOT READ")
    blob = rec["stdout"] + rec["stderr"] + (rec["persisted_log"] if readable else "")
    lines = [ln for ln in (rec["stdout"] + rec["stderr"]).splitlines() if ln.strip()]
    # S6: decode every persisted json-file record and apply the same DG-1 and needle checks to its content.
    persisted_lines, malformed = [], 0
    for text in rec["persisted_files"].values():
        for raw in text.splitlines():
            if not raw.strip():
                continue
            try:
                entry = json.loads(raw)
                persisted_lines.append(entry["log"].rstrip("\n"))
            except (ValueError, KeyError, TypeError):
                malformed += 1
    persisted_lines = [ln for ln in persisted_lines if ln.strip()]
    rec["checks"] = {
        "no_needle": [n for n in NEEDLES if n in blob],
        "only_dg1_lines": all(dg1_closed(ln) for ln in lines),
        "log_policy_matches": rec["log_config"] == LOG_POLICY,
        "statuses": [c[2] for c in rec["driven"]],
        "expected_status_mismatches": [c for c in rec["driven"] if c[4] is False],
        "asserted_cases": sum(1 for c in rec["driven"] if c[4] is not None),
        "per_case_inspected": len(rec["per_case"]),
        "per_case_failures": [c for c in rec["per_case"] if c["hits"] or c["non_dg1"] or c["non_periodic"]],
        "case_map_matches": rec.get("case_map_length") == rec.get("case_count"),
        "missing_suites": rec.get("missing_suites", ["NOT CHECKED"]),
        "uncovered_classes": [k for k in REQUIRED_CLASSES if k not in {c["class"] for c in rec["per_case"]}],
        "lifecycle_seen": sorted({json.loads(ln)["diag"] for ln in lines if dg1_closed(ln)}),
        "persisted_readable": readable,
        "persisted_files": sorted(rec["persisted_files"]),
        "persisted_malformed_records": malformed,
        "persisted_only_dg1_lines": readable and all(dg1_closed(ln) for ln in persisted_lines),
        "persisted_no_needle": [n for n in NEEDLES if n in "\n".join(persisted_lines)],
        "persisted_matches_streams": sorted(persisted_lines) == sorted(lines),
        "transport_refusals": [c for c in rec["driven"] if isinstance(c[2], str)],
        "provenance_bound": _provenance_bound(rec["provenance"]),
    }
    c = rec["checks"]
    ok = (c["provenance_bound"] and not c["no_needle"] and c["only_dg1_lines"] and c["log_policy_matches"]
          and rec["running"] and not rec["leftover_containers"] and not c["expected_status_mismatches"]
          and not c["per_case_failures"] and c["per_case_inspected"] == len(rec["driven"]) > 0
          and c["case_map_matches"] and not c["missing_suites"] and not c["uncovered_classes"]
          and "start" in c["lifecycle_seen"] and "config_valid" in c["lifecycle_seen"]
          and c["persisted_readable"] and c["persisted_malformed_records"] == 0 and c["persisted_only_dg1_lines"]
          and not c["persisted_no_needle"] and c["persisted_matches_streams"])
    rec["result"] = "PASS" if ok else "FAIL"
    with open(os.path.join(evidence_dir, "t39_running_container.json"), "w", encoding="utf-8") as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
    print(json.dumps({"result": rec["result"], "checks": rec["checks"], "log_config": rec["log_config"],
                      "persisted_log": rec["persisted_log"][:80]}, indent=1))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:5]))

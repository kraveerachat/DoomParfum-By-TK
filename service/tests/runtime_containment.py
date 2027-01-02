"""U03-T29 runtime-image containment probe. Run INSIDE the runtime image (never the test image), mounted
read-only from outside, with no network:

    docker run --rm --network none -v <this file>:/probe/rc.py:ro --entrypoint python <runtime image> -B -I /probe/rc.py

Checks: no test tree, synthetic issuer, PKI helper, fake or test switch in the image; the installed
distributions are exactly the runtime lock (no test-only dependency); the proof path verifies only RS256 with
an explicit algorithm list and has no unsigned or test-issued branch; the D2 fixed ldconfig is root-owned and no
compiler toolchain exists; the process runs as uid 10001. Prints one JSON document; exit status 1 on failure.
"""
import importlib.metadata as md
import json
import os
import re
import shutil
import stat
import sys

sys.path.insert(0, "/app")
result, failures = {}, []


def check(name, ok, detail=None):
    result[name] = {"ok": bool(ok), "detail": detail}
    if not ok:
        failures.append(name)


app_files = []
for root, _dirs, files in os.walk("/app"):
    for f in files:
        app_files.append(os.path.join(root, f))
check("no_test_tree", not os.path.exists("/app/service/tests"), sorted(p for p in app_files if "/tests" in p)[:5])
names = [os.path.basename(p).lower() for p in app_files]
check("no_test_artefacts", not any(re.search(r"issuer|pki|fake|oidc_issuer|operator|conftest|test_", n) for n in names),
      sorted(names))
check("only_service_sources", all(p.startswith("/app/service/") and p.endswith(".py") for p in app_files), len(app_files))

src = {p: open(p, encoding="utf-8").read() for p in app_files if p.endswith(".py")}
patterns = {"tests_import": r"service\.tests|SyntheticIssuer|HTTPSIssuer|TestCA",
            "env_test_switch": r"DPT_TEST|TEST_MODE|UNSAFE|INSECURE",
            "alg_none": r"['\"]none['\"]",
            "verify_disabled": r"verify\s*=\s*False|CERT_NONE|check_hostname\s*=\s*False"}
for name, pat in patterns.items():
    hits = sorted(f"{os.path.basename(p)}" for p, s in src.items() if re.search(pat, s))
    check("no_" + name, not hits, hits)

from service.principal import proof  # noqa: E402

check("rs256_only", proof.ALG == "RS256" and 'algorithms=[ALG]' in src["/app/service/principal/proof.py"], proof.ALG)
installed = sorted(f"{d.metadata['Name'].lower()}=={d.version}" for d in md.distributions() if d.metadata["Name"].lower() != "pip")
test_only = [d for d in installed if re.match(r"(pytest|hypothesis|coverage|mock|responses|freezegun)==", d)]
check("no_test_dependency", not test_only, test_only)
result["installed"] = installed
LOCK = "/probe/requirements.lock"   # S4 (review R3): mounted read-only from the reviewed checkout when given
if os.path.exists(LOCK):
    pins = sorted(f"{n.lower().replace('_', '-')}=={v}" for n, v in
                  re.findall(r"^([A-Za-z0-9_.-]+)==([^ \\\n]+)", open(LOCK, encoding="utf-8").read(), re.M))
    norm = sorted(x.replace("_", "-") for x in installed)
    check("installed_equals_lock", norm == pins, {"missing": sorted(set(pins) - set(norm)),
                                                  "unexpected": sorted(set(norm) - set(pins))})
else:
    result["installed_equals_lock"] = {"ok": None, "detail": "lock not mounted"}
st = os.stat("/sbin/ldconfig")
check("ldconfig_root_owned_not_writable", st.st_uid == 0 and not st.st_mode & (stat.S_IWGRP | stat.S_IWOTH), oct(st.st_mode))
check("no_toolchain", not any(shutil.which(t) for t in ("gcc", "cc", "ld", "objdump")))
check("non_root_uid", os.getuid() == 10001, os.getuid())
result["failures"] = failures
print(json.dumps(result, indent=1, sort_keys=True))
sys.exit(1 if failures else 0)

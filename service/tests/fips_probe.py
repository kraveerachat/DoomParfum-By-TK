"""B-2 exact-image non-FIPS probe (Stack ADR r4 §3 "CPython FIPS mode" condition of retaining CPython 3.14.10;
CVE-2026-119170 affects only OpenSSL FIPS mode). Run INSIDE the image under review, read-only mounted, no network:

    docker run --rm --network none -v <this file>:/probe/fips.py:ro --entrypoint python <image> -B -I /probe/fips.py

Evidence for the independent B-2 review, not an acceptance. It reports both halves the ADR names:
* provider configuration: OPENSSL_CONF / OPENSSL_MODULES in the environment, the effective openssl.cnf (and every
  .include it names) scanned for a FIPS provider section, activation or `default_properties = fips=yes`, and
  whether a fips provider module file exists in the modules directory;
* runtime indicators, for CPython's OpenSSL (the one hashlib and ssl use): `_hashlib.get_fips_mode()`,
  libcrypto's `EVP_default_properties_is_fips_enabled(NULL)` and `OSSL_PROVIDER_available(NULL, "fips")`, and
  MD5 constructible without `usedforsecurity=False`; and, separately, the OpenSSL statically linked into
  `cryptography` (its own FIPS flag). The kernel flag /proc/sys/crypto/fips_enabled is recorded (host property).
Prints one JSON document; exit status 1 if any indicator shows FIPS mode or an indicator cannot be read.
"""
import ctypes
import ctypes.util
import glob
import hashlib
import json
import os
import re
import ssl
import sys

doc, failures = {}, []


def put(name, value, fips_if=None, required=True):
    doc[name] = value
    if value is None and required:
        failures.append(f"{name}:unreadable")
    elif fips_if is not None and fips_if(value):
        failures.append(f"{name}:fips")


put("python", sys.version, required=True)
put("ssl.OPENSSL_VERSION", ssl.OPENSSL_VERSION)
put("env.OPENSSL_CONF", os.environ.get("OPENSSL_CONF"), required=False)
put("env.OPENSSL_MODULES", os.environ.get("OPENSSL_MODULES"), required=False)

import _hashlib  # noqa: E402

put("_hashlib.get_fips_mode", _hashlib.get_fips_mode(), fips_if=lambda v: v != 0)
try:
    hashlib.md5(b"probe")
    put("md5_without_usedforsecurity_false", "constructed", fips_if=lambda v: v != "constructed")
except ValueError as exc:
    put("md5_without_usedforsecurity_false", f"refused: {exc}", fips_if=lambda v: True)

# The libcrypto CPython's _hashlib is linked against (the loaded one, from /proc/self/maps).
maps = open("/proc/self/maps").read()
libs = sorted({m for m in re.findall(r"(\S*libcrypto\.so[\.\d]*)", maps)})
put("libcrypto_loaded", libs, fips_if=lambda v: not v)
lib = ctypes.CDLL(libs[0]) if libs else None
if lib is not None:
    lib.OpenSSL_version.restype = ctypes.c_char_p
    lib.OpenSSL_version.argtypes = [ctypes.c_int]
    put("libcrypto.OpenSSL_version", lib.OpenSSL_version(0).decode())
    lib.OPENSSL_info.restype = ctypes.c_char_p
    lib.OPENSSL_info.argtypes = [ctypes.c_int]
    conf_dir, modules_dir = lib.OPENSSL_info(1001).decode(), lib.OPENSSL_info(1003).decode()  # CONFIG_DIR, MODULES_DIR
    put("libcrypto.config_dir", conf_dir)
    put("libcrypto.modules_dir", modules_dir)
    lib.EVP_default_properties_is_fips_enabled.restype = ctypes.c_int
    lib.EVP_default_properties_is_fips_enabled.argtypes = [ctypes.c_void_p]
    put("EVP_default_properties_is_fips_enabled", lib.EVP_default_properties_is_fips_enabled(None),
        fips_if=lambda v: v != 0)
    lib.OSSL_PROVIDER_available.restype = ctypes.c_int
    lib.OSSL_PROVIDER_available.argtypes = [ctypes.c_void_p, ctypes.c_char_p]
    put("OSSL_PROVIDER_available.fips", lib.OSSL_PROVIDER_available(None, b"fips"), fips_if=lambda v: v != 0)
    put("OSSL_PROVIDER_available.default", lib.OSSL_PROVIDER_available(None, b"default"), fips_if=lambda v: v != 1)
    put("fips_module_files", sorted(glob.glob(os.path.join(modules_dir, "fips*"))), fips_if=lambda v: bool(v))

    def conf_chain(path, seen):
        out = []
        if not path or path in seen or not os.path.exists(path):
            return out
        seen.add(path)
        text = open(path, encoding="utf-8", errors="replace").read()
        out.append(path)
        for inc in re.findall(r"^\s*\.include\s*=?\s*(\S+)", text, re.M):
            inc = inc if os.path.isabs(inc) else os.path.join(os.path.dirname(path), inc)
            for p in sorted(glob.glob(inc)) if not os.path.isdir(inc) else sorted(glob.glob(inc + "/*.cnf")):
                out += conf_chain(p, seen)
        return out
    conf = os.environ.get("OPENSSL_CONF") or os.path.join(conf_dir, "openssl.cnf")
    chain = conf_chain(conf, set())
    put("openssl_cnf_chain", chain, fips_if=lambda v: not v)
    hits = []
    for p in chain:
        for n, line in enumerate(open(p, encoding="utf-8", errors="replace").read().splitlines(), 1):
            s = line.split("#", 1)[0].strip()
            if re.search(r"\bfips\b", s, re.I) and (re.search(r"=\s*fips", s, re.I) or re.search(r"fips\s*=", s, re.I)
                                                     or re.search(r"fips=yes", s, re.I)
                                                     or re.search(r"fipsmodule", s, re.I)):
                hits.append(f"{p}:{n}:{s}")
    put("openssl_cnf_fips_directives", hits, fips_if=lambda v: bool(v))

try:
    from cryptography.hazmat.backends.openssl import backend
    put("cryptography.openssl_version_text", backend.openssl_version_text())
    put("cryptography._fips_enabled", bool(backend._fips_enabled), fips_if=lambda v: v)
except ImportError:
    put("cryptography", "not installed", required=False)

try:
    put("kernel./proc/sys/crypto/fips_enabled", open("/proc/sys/crypto/fips_enabled").read().strip(),
        fips_if=lambda v: v != "0", required=False)
except OSError:
    put("kernel./proc/sys/crypto/fips_enabled", "absent (kernel built without FIPS support)", required=False)

doc["failures"] = failures
doc["non_fips"] = not failures
json.dump(doc, sys.stdout, indent=1, sort_keys=True)
sys.exit(0 if not failures else 1)

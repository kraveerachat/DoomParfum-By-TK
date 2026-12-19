"""Throw-away test PKI (U03 r7 §14 E12). Generated inside each test run, written only to a temporary
directory, never reused or committed. Uses `cryptography` from the locked closure."""
from __future__ import annotations

import datetime
import ipaddress
import os
import tempfile

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import ExtendedKeyUsageOID, NameOID


def _now() -> datetime.datetime:
    return datetime.datetime.now(datetime.timezone.utc)


class TestCA:
    def __init__(self, name: str = "dpt-u03 throw-away test CA") -> None:
        self.key = ec.generate_private_key(ec.SECP256R1())
        subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, name)])
        self.cert = (
            x509.CertificateBuilder()
            .subject_name(subject).issuer_name(subject)
            .public_key(self.key.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(_now() - datetime.timedelta(minutes=5))
            .not_valid_after(_now() + datetime.timedelta(hours=2))
            .add_extension(x509.BasicConstraints(ca=True, path_length=0), critical=True)
            .add_extension(x509.SubjectKeyIdentifier.from_public_key(self.key.public_key()), critical=False)
            .add_extension(x509.KeyUsage(digital_signature=True, key_cert_sign=True, crl_sign=True,
                                         content_commitment=False, key_encipherment=False, data_encipherment=False,
                                         key_agreement=False, encipher_only=False, decipher_only=False), critical=True)
            .sign(self.key, hashes.SHA256())
        )

    def cert_pem(self) -> bytes:
        return self.cert.public_bytes(serialization.Encoding.PEM)

    def issue(self, dns_names: list[str], ips: list[str] = (), *, expired: bool = False):
        key = ec.generate_private_key(ec.SECP256R1())
        if expired:
            nb, na = _now() - datetime.timedelta(days=2), _now() - datetime.timedelta(days=1)
        else:
            nb, na = _now() - datetime.timedelta(minutes=5), _now() + datetime.timedelta(hours=2)
        san = [x509.DNSName(n) for n in dns_names] + [x509.IPAddress(ipaddress.ip_address(i)) for i in ips]
        cert = (
            x509.CertificateBuilder()
            .subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, (dns_names or ips)[0])]))
            .issuer_name(self.cert.subject)
            .public_key(key.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(nb).not_valid_after(na)
            .add_extension(x509.SubjectAlternativeName(san), critical=False)
            .add_extension(x509.BasicConstraints(ca=False, path_length=None), critical=True)
            .add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]), critical=False)
            .add_extension(x509.SubjectKeyIdentifier.from_public_key(key.public_key()), critical=False)
            .add_extension(x509.AuthorityKeyIdentifier.from_issuer_public_key(self.key.public_key()), critical=False)
            .sign(self.key, hashes.SHA256())
        )
        cert_pem = cert.public_bytes(serialization.Encoding.PEM)
        key_pem = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                                    serialization.NoEncryption())
        return cert_pem, key_pem


def write_temp(pem: bytes, suffix: str, directory: str | None = None) -> str:
    fd, path = tempfile.mkstemp(suffix=suffix, dir=directory)
    with os.fdopen(fd, "wb") as fh:
        fh.write(pem)
    os.chmod(path, 0o600)
    return path


# pg_hba for the disposable database (§7.5 authentication configuration; E14's pg_hba restriction is
# demonstrated here, never applied to a live server): application LOGINs (dpta_*) only over TLS with
# SCRAM to the one application database; the superuser and test control roles over TLS with SCRAM;
# the entrypoint's initialisation over the local socket by peer; everything else rejected.
PG_HBA = """\
local     all       postgres                 peer
hostssl   dpt_u03   /^dpta_      all         scram-sha-256
hostssl   all       /^dpta_      all         reject
hostssl   all       all          all         scram-sha-256
host      all       all          all         reject
"""


def init_volume(directory: str, server_name: str = "db") -> None:
    """Compose `pki` service: one throw-away CA, the server certificate, a second unrelated CA for the
    wrong-CA negative test, a random superuser password and pg_hba.conf. Disposable; destroyed with
    the volume by `docker compose down -v`. Keys are world-readable only inside that per-run volume so
    the postgres entrypoint can install a 0600 copy owned by the server user."""
    import secrets
    if os.path.exists(os.path.join(directory, "ca.crt")):
        return  # generated once per volume; a re-run must never replace the material the server holds
    ca, other = TestCA(), TestCA("dpt-u03 unrelated CA")
    cert, key = ca.issue([server_name])
    files = {"ca.crt": ca.cert_pem(), "other_ca.crt": other.cert_pem(), "server.crt": cert, "server.key": key,
             "admin.pw": secrets.token_urlsafe(32).encode(), "pg_hba.conf": PG_HBA.encode()}
    for name, data in files.items():
        path = os.path.join(directory, name)
        with open(path, "wb") as fh:
            fh.write(data)
        os.chmod(path, 0o644)


if __name__ == "__main__":
    import sys
    init_volume(sys.argv[1])

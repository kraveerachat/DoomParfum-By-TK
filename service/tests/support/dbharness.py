"""Disposable-database harness (U03 r7 §7.5, E11). Active only inside the compose test network
(DPT_DB_HOST set); otherwise every DB test is skipped. The target is verified before any statement:
the server certificate must chain to this run's throw-away CA and name `db`, and the cluster must
contain no database other than the templates, `postgres` and this run's `dpt_u03`."""
from __future__ import annotations

import json
import os
import pathlib
import re
import socket
import unittest

import psycopg
from psycopg import sql

from service.config import DatabaseConfig
from service.principal.activation import Snapshot
from service.principal.session import new_secret
from service.tests.support.ledger import LEDGER
from service.tests.support.pgwire import scram_verifier

HOST = os.environ.get("DPT_DB_HOST")
PKI = pathlib.Path(os.environ.get("DPT_PKI", "/pki"))
MIGRATIONS = pathlib.Path("/app/database/migrations")
PROVISIONING = pathlib.Path("/app/service/provisioning")
APP_DB = "dpt_u03"
GROUP = "dpt_catalogue_reader"


def requires_db(cls):
    return unittest.skipUnless(HOST, "disposable database not present (run through service/compose.yaml)")(cls)


def evidence(name: str, obj) -> None:
    d = os.environ.get("DPT_EVIDENCE_DIR")
    if d:
        pathlib.Path(d, name).write_text(json.dumps(obj, indent=1, sort_keys=True, default=str), "utf-8")


class Cluster:
    _ready = False

    def __init__(self) -> None:
        self.addr = socket.gethostbyname(HOST)
        self.ca = str(PKI / "ca.crt")

    def admin(self, dbname: str = APP_DB, **kw) -> psycopg.Connection:
        return psycopg.connect(host=HOST, hostaddr=self.addr, port=5432, dbname=dbname, user="postgres",
                               password=(PKI / "admin.pw").read_text().strip(), sslmode="verify-full",
                               sslrootcert=self.ca, autocommit=True, **kw)

    def connect_as(self, login: str, secret: str, dbname: str = APP_DB, **kw) -> psycopg.Connection:
        return psycopg.connect(host=HOST, hostaddr=self.addr, port=5432, dbname=dbname, user=login, password=secret,
                               sslmode="verify-full", sslrootcert=self.ca, autocommit=True, **kw)

    # -- one-time set-up ------------------------------------------------------------------------------
    def ensure(self) -> "Cluster":
        if Cluster._ready:
            return self
        with self.admin("postgres") as c:
            dbs = {r[0] for r in c.execute("SELECT datname FROM pg_database")}
            if not dbs <= {"postgres", "template0", "template1", APP_DB}:
                raise RuntimeError(f"unexpected databases on the target: {sorted(dbs)}")  # isolation guard
            v = c.execute("SHOW server_version_num").fetchone()[0]
            if int(v) < 160016:
                raise RuntimeError("disposable server below 16.16")
            if APP_DB not in dbs:
                c.execute(f"CREATE DATABASE {APP_DB}")
        with self.admin() as c:
            self.migrate(c)
        Cluster._ready = True
        return self

    fingerprint_before_009 = None
    applied = []

    def migrate(self, c, *, upto: str | None = None) -> None:
        """Mirror database/local.py migrate(): dpt_ops.schema_migrations, one transaction per file under
        advisory lock 1900101, SHA-256 of the UTF-8/LF text. Captures the 001-008 catalog fingerprint
        just before 009 for the U03-T19 rollback comparison."""
        import hashlib
        c.execute("CREATE SCHEMA IF NOT EXISTS dpt_ops; CREATE TABLE IF NOT EXISTS dpt_ops.schema_migrations "
                  "(name text PRIMARY KEY, sha256 text NOT NULL, applied_at timestamptz NOT NULL DEFAULT now());")
        for path in sorted(MIGRATIONS.glob("0*.sql")):
            text = path.read_text("utf-8").replace("\r\n", "\n")
            digest = hashlib.sha256(text.encode()).hexdigest()
            if path.name.startswith("009") and Cluster.fingerprint_before_009 is None:
                Cluster.fingerprint_before_009 = catalog_fingerprint(c)
            row = c.execute("SELECT sha256 FROM dpt_ops.schema_migrations WHERE name=%s", (path.name,)).fetchone()
            if row:
                if row[0] != digest:
                    raise RuntimeError("applied migration checksum mismatch: " + path.name)
                continue
            with c.transaction():
                c.execute("SELECT pg_advisory_xact_lock(1900101)")
                c.execute(text)
                c.execute("INSERT INTO dpt_ops.schema_migrations(name,sha256) VALUES (%s,%s)", (path.name, digest))
            Cluster.applied.append((path.name, digest))
            if upto and path.name.startswith(upto):
                break

    def migration_names(self) -> list:
        return [p.name for p in sorted(MIGRATIONS.glob("0*.sql"))]

    # -- provisioning (U03-T18 template) ----------------------------------------------------------------
    def render(self, conn, path: pathlib.Path, **values) -> str:
        text = path.read_text("utf-8")

        def sub(m):
            quote, name = m.group(1), m.group(2)
            obj = sql.Identifier(values[name]) if quote == '"' else sql.Literal(values[name])
            return obj.as_string(conn)
        return re.sub(r""":(["'])([a-z_]+)\1""", sub, text)

    def run_script(self, name: str, **values) -> None:
        with self.admin() as c:
            c.execute(self.render(c, PROVISIONING / name, **values))

    def provision(self, login: str, *, activate: bool = True):
        """Run provision_subject.sql; returns (secret, role_oid, actor uuid). `activate=True` is a test
        shortcut for R7/R8 (ALTER ROLE ... LOGIN) where W-R7 itself is not under test."""
        secret, _ = new_secret()
        self.run_script("provision_subject.sql", login=login, verifier=scram_verifier(secret))
        with self.admin() as c:
            oid = c.execute("SELECT oid FROM pg_roles WHERE rolname=%s", (login,)).fetchone()[0]
            actor = c.execute("SELECT id::text FROM dpt.users WHERE auth_subject=%s", (login,)).fetchone()[0]
            if activate:
                c.execute(sql.SQL("ALTER ROLE {} LOGIN").format(sql.Identifier(login)))
        LEDGER.record(login, step="provisioned", role_oid=int(oid))  # the operator's own record (S4, R6)
        return secret, int(oid), actor

    def drop_login(self, login: str) -> None:
        with self.admin() as c:
            c.execute("SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE usename=%s", (login,))
            if c.execute("SELECT 1 FROM pg_roles WHERE rolname=%s", (login,)).fetchone():
                c.execute(sql.SQL("DROP ROLE {}").format(sql.Identifier(login)))
        LEDGER.record(login, step="deprovisioned")

    # -- service configuration ---------------------------------------------------------------------------
    def db_config(self, **over) -> DatabaseConfig:
        base = dict(host_address=self.addr, port=5432, dbname=APP_DB, server_hostname=HOST, ca_file=self.ca,
                    group_role=GROUP)
        base.update(over)
        return DatabaseConfig(**base)

    @staticmethod
    def snapshot(login: str, secret: str, oid: int, actor: str, state: str = "VERIFIED", load_seq: int = 1):
        return Snapshot(login, load_seq, 1, 1, "0" * 64, 1, oid, actor, "https://idp.test/realms/dpt",
                        "synthetic-sub", ("scope-1",), secret, state)


FINGERPRINT_SQL = """
SELECT json_build_object(
 'schemas', (SELECT json_agg(json_build_array(nspname, nspowner::regrole::text, nspacl::text) ORDER BY nspname)
             FROM pg_namespace WHERE nspname IN ('dpt','dpt_guard','dpt_public','dpt_ops','public')),
 'relations', (SELECT json_agg(json_build_array(n.nspname, c.relname, c.relkind, c.relacl::text, c.relrowsecurity,
                                                c.relforcerowsecurity, c.relowner::regrole::text) ORDER BY n.nspname, c.relname)
               FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace
              WHERE n.nspname IN ('dpt','dpt_guard','dpt_public','dpt_ops')),
 'columns_acl', (SELECT json_agg(json_build_array(c.relname, a.attname, a.attacl::text) ORDER BY c.relname, a.attname)
                 FROM pg_attribute a JOIN pg_class c ON c.oid=a.attrelid JOIN pg_namespace n ON n.oid=c.relnamespace
                WHERE n.nspname IN ('dpt','dpt_public') AND a.attacl IS NOT NULL),
 'functions', (SELECT json_agg(json_build_array(p.oid::regprocedure::text, p.prosecdef, p.proconfig::text,
                                                p.proacl::text, md5(p.prosrc)) ORDER BY p.oid::regprocedure::text)
               FROM pg_proc p JOIN pg_namespace n ON n.oid=p.pronamespace WHERE n.nspname LIKE 'dpt%'),
 'policies', (SELECT json_agg(json_build_array(schemaname, tablename, policyname, roles::text, cmd, qual, with_check)
                              ORDER BY schemaname, tablename, policyname) FROM pg_policies),
 'roles', (SELECT json_agg(json_build_array(rolname, rolcanlogin, rolsuper, rolbypassrls, rolcreatedb, rolcreaterole,
                                            rolreplication, rolinherit) ORDER BY rolname)
           FROM pg_roles WHERE rolname LIKE 'dpt\\_%'),
 'memberships', (SELECT json_agg(json_build_array(g.rolname, m2.rolname, a.inherit_option, a.set_option, a.admin_option)
                                 ORDER BY g.rolname, m2.rolname)
                 FROM pg_auth_members a JOIN pg_roles g ON g.oid=a.roleid JOIN pg_roles m2 ON m2.oid=a.member
                WHERE g.rolname LIKE 'dpt\\_%' OR m2.rolname LIKE 'dpt\\_%'),
 'default_acl', (SELECT count(*) FROM pg_default_acl),
 'database_acl', (SELECT datacl::text FROM pg_database WHERE datname=current_database()))::text"""


def catalog_fingerprint(conn) -> dict:
    import hashlib
    text = conn.execute(FINGERPRINT_SQL).fetchone()[0]
    return {"sha256": hashlib.sha256(text.encode()).hexdigest(), "json": json.loads(text)}


def unique_login() -> str:
    """dpta_ + 20 random base32 characters (synthetic, unique per run)."""
    import base64
    import secrets
    return "dpta_" + base64.b32encode(secrets.token_bytes(15)).decode().lower()[:20]

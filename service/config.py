"""Service configuration (U03 r7 §5, §7.4, §14). Loaded from one runtime-mounted JSON file, parsed with the
strict parser; unknown keys, wrong types or missing keys refuse start-up. No secret is ever a configuration
value: credentials live only in runtime-mounted secret files referenced by path (U03-D3)."""
from __future__ import annotations

import os
from dataclasses import dataclass

from service.principal.strict_json import StrictJSONError, parse_strict

SERVER_VERSION_FLOOR = 160016  # PostgreSQL >= 16.16 (stack ADR r4 §4.9; U03-T27)
LIBPQ_VERSION_FLOOR = 170000   # libpq >= 17 (ADR r4 §4.2; U03-T23)
SEARCH_PATH = "pg_catalog, pg_temp"  # §7.6 G2 / M8: pg_temp last, schema-qualified calls


class ConfigError(Exception):
    pass


@dataclass(frozen=True)
class DatabaseConfig:
    host_address: str      # internal address; no DNS lookup is relied on for identity
    port: int
    dbname: str
    server_hostname: str   # verified against the CA (sslmode=verify-full)
    ca_file: str
    group_role: str        # dpt_catalogue_reader


@dataclass(frozen=True)
class ServiceConfig:
    database: DatabaseConfig
    activation_dir: str    # operator-only, read-only mount (§5A; §14 E18)
    listen_host: str
    listen_port: int


_DB_KEYS = {"host_address": str, "port": int, "dbname": str, "server_hostname": str, "ca_file": str,
            "group_role": str}
_TOP_KEYS = {"database": dict, "activation_dir": str, "listen_host": str, "listen_port": int}


def _check(obj: dict, spec: dict, where: str) -> None:
    if set(obj) != set(spec):
        raise ConfigError(f"{where}: keys differ from the closed set")
    for key, typ in spec.items():
        val = obj[key]
        if type(val) is not typ:  # strict: no bool-as-int, no coercion
            raise ConfigError(f"{where}.{key}: wrong type")


def load_config(raw: bytes) -> ServiceConfig:
    try:
        obj = parse_strict(raw, max_bytes=8192)
    except StrictJSONError as exc:
        raise ConfigError("configuration is not strict JSON") from exc
    if not isinstance(obj, dict):
        raise ConfigError("configuration root must be an object")
    _check(obj, _TOP_KEYS, "config")
    _check(obj["database"], _DB_KEYS, "config.database")
    if not (0 < obj["listen_port"] < 65536 and 0 < obj["database"]["port"] < 65536):
        raise ConfigError("port out of range")
    return ServiceConfig(database=DatabaseConfig(**obj["database"]), activation_dir=obj["activation_dir"],
                         listen_host=obj["listen_host"], listen_port=obj["listen_port"])


def load_config_file(path: str | None = None) -> ServiceConfig:
    path = path or os.environ.get("DPT_SERVICE_CONFIG", "/run/dpt/config/service.json")
    with open(path, "rb") as fh:
        return load_config(fh.read(8193))

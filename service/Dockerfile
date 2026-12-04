# DoomParfum read service — P30-U03 (IMP-APP-01). Linux container only (direction W1).
# Base image pinned by index digest (POST30-STACK-ADR-1 r4 §2, re-verified at B-2 on 2026-12-04).
FROM python:3.14.10-slim-trixie@sha256:f57c4c23b985d95deea5bc5249e2f9c8a512b4cc9d5d3fd31900cbd2f5f0a604 AS runtime

# libpq route L2 (ADR r4 §4.2): the shared library only, from a fixed Debian snapshot so a rebuild
# resolves the same package even after the normal mirrors move on. No -dev package, no compiler.
ARG DEBIAN_SNAPSHOT=20261204T000000Z
RUN set -eux; \
    printf 'Types: deb\nURIs: http://snapshot.debian.org/archive/debian/%s\nSuites: trixie trixie-updates\nComponents: main\nSigned-By: /usr/share/keyrings/debian-archive-keyring.gpg\n\nTypes: deb\nURIs: http://snapshot.debian.org/archive/debian-security/%s\nSuites: trixie-security\nComponents: main\nSigned-By: /usr/share/keyrings/debian-archive-keyring.gpg\n' \
        "$DEBIAN_SNAPSHOT" "$DEBIAN_SNAPSHOT" > /etc/apt/sources.list.d/debian.sources; \
    apt-get -o Acquire::Check-Valid-Until=false -o Acquire::Retries=5 update; \
    apt-get install -y --no-install-recommends libpq5=17.12-0+deb13u1; \
    rm -rf /var/lib/apt/lists/*; \
    dpkg-query -W -f='${Package} ${Version}\n' libpq5

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PSYCOPG_IMPL=python \
    PIP_DISABLE_PIP_VERSION_CHECK=1

COPY requirements.lock /tmp/requirements.lock
RUN pip install --no-cache-dir --root-user-action=ignore --require-hashes --no-deps --only-binary=:all: -r /tmp/requirements.lock \
    && pip check \
    && rm /tmp/requirements.lock

RUN groupadd --system --gid 10001 dpt && useradd --system --uid 10001 --gid dpt --no-create-home --shell /usr/sbin/nologin dpt

WORKDIR /app
COPY --chown=root:root app.py config.py /app/service/
COPY --chown=root:root principal/ /app/service/principal/
USER dpt
# Single process, single worker, h11, asyncio loop, no access log (ADR r4 §4.4, §4.8). Start-up guards run first.
ENTRYPOINT ["python", "-B", "-E", "-s", "-m", "service.app"]

# Test target: the runtime plus the test suites and the synthetic issuer. Never used as a runtime image
# (U03-T29 scans the runtime target for any test artefact).
FROM runtime AS test
USER root
COPY --chown=root:root tests/ /app/service/tests/
USER dpt
ENTRYPOINT ["python", "-B", "-E", "-s", "-m", "unittest"]
CMD ["discover", "-s", "/app/service/tests", "-t", "/app", "-v"]

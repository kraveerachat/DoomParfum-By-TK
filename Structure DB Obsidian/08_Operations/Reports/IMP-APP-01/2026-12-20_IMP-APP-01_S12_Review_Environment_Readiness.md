---
id: IMP-APP-01-S12-REVIEW-ENVIRONMENT-READINESS
project: DoomParfum By TK
type: review_readiness
status: final
owner: human-owner
classification: PUBLIC_SAFE
updated: 2026-12-20
tags: [doomparfum, independent-review, environment, reproducibility, p30-u03, w-r7, m6-px, public-safe]
source_of_truth: "../../../../DEVELOPMENT_WORKFLOW.md"
---

# IMP-APP-01 S12: independent-review environment readiness package

PUBLIC_SAFE. Written for the next independent reviewer, who is **not** the author, and for the Owner, who decides the access questions in §4.

The S10 and S11 reviewers could not run Docker or PostgreSQL. The Docker server pipe was denied, and the host Python lacked psycopg and the pinned Authlib, joserfc and FastAPI versions. As a result, every image, PostgreSQL and T39 result stayed **author-retained evidence**: its file integrity was verified, but nobody reproduced it independently. This package lists what an environment needs in order to reproduce those results, a preflight that shows within a minute whether it has that, and the access gaps only the Owner can close.

Nothing here changes host privileges or bypasses any control, and nothing here is a review. The author does not run review rounds.

## 1. What must be reproducible

| Item | Source of truth | What reproduces it |
|---|---|---|
| Runtime and test images | IMP code commit `8e01a0c06cee7ff3b504c5b27ed81c4b0de30f96`: `service/` built with `docker build --target runtime` and `--target test` from `git archive` with `core.autocrlf=false` | Image IDs need not match bit for bit. Parity does: every file in the image equals its Git blob (runtime 16 of 16, test 100 of 100 at `8e01a0c`) |
| Closure, non-FIPS, packages, E-SUB-1, T29 containment, startup lock, A1-core conformance, in-image static tests | the 12 checks of the S12 report §C, run on both images with `--network none` | each check exits 0, and its JSON verdict passes |
| Full regression | `service/compose.yaml` (`db` on the pinned PostgreSQL image, `tests` on the test image), `DPT_TEST_PATTERN=test_*.py` | S12 author run: 499 tests plus the S12 additions, `OK` with the skips listed in the S12 report |
| Mutation | the eight A1 mutants M1 to M8 and M0, on the test image, `--network none --read-only` | M0 passes and M1 to M8 are killed |
| T39 phases 1 and 2 | `service/tests/t39_driver.py` and `service/tests/t39_stack.py` on the exact runtime and test images | every case passes its explicit predicates, and the S12 broker and waiter cases run |
| M6-PX grammar and measurement | the r8 classifier, measurement and controls on the pinned PostgreSQL image, `--network none` | the M6-PX r8 report lists the exact expected results |

## 2. Minimum environment

- Linux or Docker Desktop with a **usable Docker server** for the reviewer's own account.
- The two pinned base images, by digest:
  - `python:3.14.11-slim-trixie@sha256:f184ac0582d6fbb935f7398493e0e2dc0a378afb0ee0ce9fe9cf42529e419f76` (build base);
  - `postgres:16.16-trixie@sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a` (disposable database).
- Registry access during the build, for the 20 pinned wheels in `service/requirements.lock` (hash-checked). Tests run with `--network none`, but the build needs this access.
- Git with the four published PR heads fetched, and Python 3 on the host (only to drive the harness scripts).
- About 25 minutes for the full regression, 5 to 10 minutes for T39 phase 2, and 1 to 2 minutes for each M6-PX control.

No credentials, accounts, live databases or Keycloak are needed. Everything runs on synthetic values in disposable containers.

## 3. Preflight

The preflight is read-only, apart from one disposable container that it starts and removes. It exits non-zero on the first gap that blocks reproduction. Run it from the repository root.

```sh
#!/usr/bin/env sh
# DoomParfum S12 independent-review preflight. Read-only except one disposable --network none container.
set -u
fail=0
ok()   { echo "OK    $*"; }
miss() { echo "MISS  $*"; fail=1; }
info() { echo "INFO  $*"; }
for t in git docker python3; do command -v "$t" >/dev/null 2>&1 && ok "$t: $($t --version 2>&1 | head -n 1)" || miss "$t"; done
v=$(docker version --format '{{.Server.Version}}' 2>/dev/null) && ok "docker server $v" || miss "docker server access (daemon or pipe permission): Owner action A1"
PY=python:3.14.11-slim-trixie@sha256:f184ac0582d6fbb935f7398493e0e2dc0a378afb0ee0ce9fe9cf42529e419f76
PG=postgres:16.16-trixie@sha256:ce81150802644ddfac1db4da9e63be6f2a3818aa6ee98a7a28838aeea65dc37a
for img in "$PY" "$PG"; do docker image inspect "$img" >/dev/null 2>&1 && ok "image present: ${img%%@*}" || info "image not local: ${img%%@*} (pull by digest needs registry access: Owner action A2)"; done
if docker image inspect "$PG" >/dev/null 2>&1; then
  docker run --rm --network none --entrypoint postgres "$PG" --version >/dev/null 2>&1 && ok "disposable --network none container runs" || miss "cannot run a disposable container"
fi
for sha in 8e01a0c06cee7ff3b504c5b27ed81c4b0de30f96; do
  git cat-file -e "$sha^{commit}" 2>/dev/null && ok "commit $sha" || miss "commit $sha not fetched (fetch the PR heads)"
done
git -c core.autocrlf=false archive 8e01a0c service | tar -t >/dev/null 2>&1 && ok "git archive of service/ works" || miss "git archive"
exit $fail
```

After the S12 records are published, a passing preflight also needs the W-R7 r13, M6-PX r8 and IMP records heads (from the PUB-S12 packet) fetched.

## 4. Access gaps that need an Owner decision

| ID | Gap seen by the S10 / S11 reviewers | What closes it | Who decides |
|---|---|---|---|
| A1 | no Docker server access for the reviewer account | run the review on a host or VM where the reviewer's own account can use Docker, for example a disposable Linux VM or a Docker group membership granted for the review period. The author does not change host privileges | Owner |
| A2 | no registry access to pull the two pinned base images and the 20 locked wheels | registry access during the build, or an Owner-provided offline image archive whose digests are checked against §2 before use | Owner |
| A3 | the private retained evidence (run logs, image identities, launchers) is needed to compare results | a read-only copy of the S12 private evidence directory with its `SHA256SUMS`, handed over by the Owner; it is never published | Owner |
| A4 | reviewer independence for a running-container review | a reviewer with no S12 authorship, commissioned by the Owner, at the exact published SHAs | Owner |

None of these is an author action. Until A1 and A2 are closed for an independent reviewer, every container and PostgreSQL result stays author-retained, and the formal gates (B-2, B-3, T39, T46, the M6-PX measurements) stay as the S12 report states.

## 5. Order of the independent reproduction

1. Run the preflight (§3) and fix every MISS through §4.
2. Build both images from `8e01a0c`, then run parity and the 12 checks.
3. Run the full regression, the mutation run, and T39 phase 1 and phase 2.
4. Run the M6-PX r8 grammar, the clean measurement and the full control set at the M6-PX head.
5. Compare each result with the S12 report and the private evidence hashes (A3).
6. W-R7 r13 is a design document. Its only disposable run is `wr7-exp6` (a `pg_walinspect` measurement), and its review is a document review.

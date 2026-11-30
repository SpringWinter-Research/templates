# Validation evidence

Checked locally on 2026-11-30. These results are not AWS deployment evidence.

| Check | Observed result |
| --- | --- |
| Source distribution validator | Pass |
| Next.js unit tests (2) and production build | Pass; server routes, safe idle PostgreSQL disconnect handling, and standalone output generated |
| React unit test and Vite production build | Pass |
| Node HTTP unit test | Pass; liveness, failed/successful readiness, 404 |
| FastAPI unit test | Pass; health, message, 404, rejection of untrusted CORS origin |
| Worker unit tests | Pass; result-before-ack, no ack on failed write |
| Rails unit test | Pass; health/root/404 with no database query |
| Rails template RuboCop | Pass; 9 files, no offenses |
| Next.js, Node, FastAPI, Rails, worker Docker builds | Pass on local Linux/ARM64 Docker engine |
| Node/Next.js/Rails container readiness | Pass against a newly created PostgreSQL 17 container with temporary storage |
| FastAPI container startup | Pass; HTTP health and message |
| Worker TLS cluster integration | Pass against a newly created Valkey 8 single-node cluster; ping, enqueue, uppercase result, acknowledgment |
| New test resources cleanup | New containers, networks, and disposable TLS certificates removed |
| npm dependency advisory check during lock/install | Zero reported vulnerabilities for all three manifests at check time |
| Rails template dependency audit, refreshed on 2026-11-30 | No vulnerabilities; ruby-advisory-db commit `c87703e7f2c64f8745ce032711308a17d10cda55` (1,411 advisories, snapshot updated 2026-11-22) |
| Linux/x86 Docker builds | Node, FastAPI, and worker images built successfully; Next.js compiled but image export failed; Rails build interrupted by read-only Docker storage |
| Linux/x86 container execution | Not run: Docker storage became read-only after host disk exhaustion |

Lockfiles were resolved through npm, uv, and Bundler. Template unit tests use fake dependencies or an unreachable test database target. The integration checks used newly created isolated services only; no existing database or container was inspected or changed. PostgreSQL container checks used local plaintext networking; production verified PostgreSQL TLS and private AWS routing remain unverified. The Valkey check used TLS and a disposable trusted CA, but not ElastiCache itself.

The FastAPI TestClient emitted an upstream Starlette warning that its httpx backend is deprecated in favor of httpx2. The locked test passes; review the upstream test-client migration on dependency updates.

Not verified: completed Linux/x86 Next.js/Rails images and all Linux/x86 runtime checks, AWS deployment, real customer account permissions, RDS certificates, ElastiCache service commands/quotas, load balancer proxy behavior, real custom domains, backup/restore, production capacity, or total AWS cost. The templates have no real customer data, business authentication, or approved production configuration. Resolve these checks before a production claim.

Build images and dependency caches created for verification remain local. No images were pushed, repositories created, or release tags published.

## Linux/x86 follow-up

The 2026-11-30 follow-up used `docker build --platform linux/amd64` with
separate `:amd64` validation tags. Node, FastAPI, and worker builds completed.
Next.js compiled its production application but failed while writing the
runtime image layer. Rails failed while installing operating-system packages.
Both failures reported Docker's metadata filesystem as read-only after the
host ran out of free space. These are incomplete checks, not passing builds.
No x86 runtime service or database was started.

Only dependency caches and ignored build outputs created for these templates
were removed, recovering host space to approximately 1 GiB at the check.
The Docker daemon could not complete image removal or running-container
inventory. It was not restarted because existing container state could not
be established. No broad image/cache prune was performed. Repair Docker
storage and provide sufficient disk capacity before retrying the remaining
checks. Existing application and customer databases were not accessed.

The refreshed Ruby advisory audit found no vulnerable gems in the standalone
Rails lockfile. No template dependency upgrade was needed. The advisory
snapshot date is distinct from the date this audit ran.


## Public source export validation (2026-11-30)

Fresh standalone export tests pass without the canonical application on the build
path: Next.js (2 tests + production build), React (1 test + Vite build), Node (1
HTTP test), FastAPI (1 test), worker (2 tests), and Rails (1 test, 3 assertions,
zero database queries). All dependencies were installed from committed locks.
The unreachable Rails test URL contains no credential values. npm reported zero
advisories for the three manifests during installation. Package validators,
version/license consistency, deterministic exports and private/secret scans pass.
The approved original-code license is MIT. These checks do not establish AWS
execution, Linux/x86 runtime correctness or production readiness.

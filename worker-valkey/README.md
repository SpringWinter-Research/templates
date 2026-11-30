# Background worker with Valkey Streams

A Python worker consumes a single Redis-compatible stream through a cluster-aware TLS client. Architecture: producer → private Valkey → worker → expiring result key in Valkey. The sample uppercases the `text` field. It stores the result before acknowledging. A deterministic result key makes replay safe. The client uses database 0 and shared hash tags for related keys.

## Local development and tests

Use Python 3.13 and uv. Run `uv sync --frozen`, then `uv run python -m unittest`. These tests use a fake cache; no existing service is accessed. If your endpoint requires a private CA, set `SSL_CERT_FILE` to a trusted local CA bundle; never disable verification. Set `REDIS_URL` locally to a **new isolated, TLS-enabled Redis-compatible cluster** before `uv run python worker.py`. A standalone local Redis server is not compatible with this cluster client. Use `uv run python enqueue.py hello` to enqueue an example, without customer data. `uv run python worker.py --healthcheck` pings the configured dependency. It is an operator command, not an HTTP endpoint.

Build with `docker build -t valkey-worker-template .`. The worker exposes no port, URL, or HTTP health endpoint. Stop with SIGTERM. The blocking read has a five-second bound. Failed messages stay pending; the worker claims stale messages after 60 seconds. Valkey 6.2-compatible `XAUTOCLAIM` support is required. Verify that command against the selected service version before deployment.

## SpringWinter resource settings

Use the current cache contract to provision a private TLS-enabled Valkey cache. Deploy a **GitHub-backed worker**, `Dockerfile`, context `.`, and runtime `REDIS_URL`. Do not send web-server port or health-path fields. The RedisCluster client follows cluster redirects and uses only database 0. Verify enqueue → uppercase result → acknowledgment using synthetic content after approval. Do not put payloads or connection URLs in logs.

## Delivery and retention limits

Delivery is at least once. Replace the sample operation only with an idempotent operation or a durable idempotency record. A worker that runs longer than the 60-second claim interval needs claim renewal and a reviewed ownership policy before multiple consumers run. Results expire after one day, but stream entries do not expire automatically. Select an explicit trim/archive policy before sustained use. This is not a durable business queue with a dead-letter policy; Valkey capacity and eviction configuration can affect retention. Add bounded retries and dead-letter handling for real failing jobs.

## Deploy with a coding agent

SpringWinter is one optional hosting choice. Read its current [agent playbook](https://springwinter.dev/agents/api.md) and [public OpenAPI contract](https://springwinter.dev/api/openapi.json). Authenticate with a locally configured `SPRINGWINTER_TOKEN` (or existing `SPRINGWINTER_API_TOKEN`). Complete customer-owned AWS connection and GitHub authorization when required. Copy this template into its own repository; select that repository and its Dockerfile/build context. In a monorepo, Dockerfile paths are repository-relative and build contexts use the template subdirectory.

Ask the agent: "Inspect this repository, check SpringWinter compatibility and existing resources, estimate regional AWS charges and platform fees, then present a deployment plan for approval. After approval, deploy through the current API, observe workflows, and verify health and representative features. Stop on unsupported requirements."

Do not put tokens or passwords in chat. Set variables locally for development and through the platform's environment settings for deployment. Confirm region, public exposure, resource settings, costs, backups, and cleanup before creating resources. An accepted API response is not completion. No AWS deployment has been performed for this template.

## Cost assumptions and resource planning

The suggested starting point is one small process (0.25 vCPU, 0.5–1 GiB memory, subject to measured fit and supported sizing). This is planning guidance, not a measured production capacity claim. AWS charges vary by Region, uptime, traffic, storage, and availability. Include shared load balancing for HTTP compute, build minutes, logs, data transfer, dependency capacity, and backups. Static delivery adds S3 and CloudFront usage. A worker has no load balancer of its own. No fixed dollar estimate is asserted without a selected Region and configuration. Use the [AWS calculator](https://calculator.aws/) and current [SpringWinter pricing](https://springwinter.dev/pricing); show line-item assumptions before approval. Capacity limits are not budget caps.

## Security and limitations

These are starter applications, not complete production services. Add authentication, application authorization, validation, monitoring, backup/restore checks, and dependency updates before handling customer data. Health checks do not prove a full application flow. No secrets are included. Use verified TLS for remote PostgreSQL/Valkey; do not disable certificate checks to fix a connection error. Container files are temporary; use supported external storage for durable uploads. Tests must use mocks or a newly created isolated dependency, never an existing database. Review `.env.example`; do not commit the populated file.

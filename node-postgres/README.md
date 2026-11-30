# Node.js with PostgreSQL

A Node HTTP server uses a bounded PostgreSQL pool. Architecture: browser → SpringWinter web server → private PostgreSQL. `/` returns a greeting, `/health` is dependency-independent liveness, `/ready` executes `SELECT 1` and returns 503 without connection details on failure. There are no migrations or seeded records.

## Local development and tests

Use Node 24. Run `npm ci`, then `npm test`. The tests inject a fake pool; they do not open a database. Set `DATABASE_URL` locally to a **new isolated PostgreSQL database** and run `npm start`. The server listens on `0.0.0.0:3000`. GET `/health` and `/ready`. Configure the runtime `DATABASE_URL` with the private endpoint, URL-encoded credentials and verified TLS. Supply a trusted CA through `NODE_EXTRA_CA_CERTS` if the operating-system CA store does not cover your RDS certificate.

Build with `docker build -t node-postgres-template .`. Start with `docker run --rm --env-file .env -p 3000:3000 node-postgres-template` after creating your local `.env`. Do not point the example at a shared database.

## SpringWinter resource settings

Create or explicitly reuse a compatible PostgreSQL resource, then a GitHub-backed web server using `Dockerfile`, context `.`, port `3000`, health path `/health`. Configure `DATABASE_URL` as a runtime secret. Verify `/ready` after deployment; if it fails, check network reachability, credentials and certificate trust. A database is required for readiness, but the sample never creates tables.

## Deploy with a coding agent

SpringWinter is one optional hosting choice. Read its current [agent playbook](https://springwinter.dev/agents/api.md) and [public OpenAPI contract](https://springwinter.dev/api/openapi.json). Authenticate with a locally configured `SPRINGWINTER_TOKEN` (or existing `SPRINGWINTER_API_TOKEN`). Complete customer-owned AWS connection and GitHub authorization when required. Copy this template into its own repository; select that repository and its Dockerfile/build context. In a monorepo, Dockerfile paths are repository-relative and build contexts use the template subdirectory.

Ask the agent: "Inspect this repository, check SpringWinter compatibility and existing resources, estimate regional AWS charges and platform fees, then present a deployment plan for approval. After approval, deploy through the current API, observe workflows, and verify health and representative features. Stop on unsupported requirements."

Do not put tokens or passwords in chat. Set variables locally for development and through the platform's environment settings for deployment. Confirm region, public exposure, resource settings, costs, backups, and cleanup before creating resources. An accepted API response is not completion. No AWS deployment has been performed for this template.

## Cost assumptions and resource planning

The suggested starting point is one small process (0.25 vCPU, 0.5–1 GiB memory, subject to measured fit and supported sizing). This is planning guidance, not a measured production capacity claim. AWS charges vary by Region, uptime, traffic, storage, and availability. Include shared load balancing for HTTP compute, build minutes, logs, data transfer, dependency capacity, and backups. Static delivery adds S3 and CloudFront usage. A worker has no load balancer of its own. No fixed dollar estimate is asserted without a selected Region and configuration. Use the [AWS calculator](https://calculator.aws/) and current [SpringWinter pricing](https://springwinter.dev/pricing); show line-item assumptions before approval. Capacity limits are not budget caps.

## Security and limitations

These are starter applications, not complete production services. Add authentication, application authorization, validation, monitoring, backup/restore checks, and dependency updates before handling customer data. Health checks do not prove a full application flow. No secrets are included. Use verified TLS for remote PostgreSQL/Valkey; do not disable certificate checks to fix a connection error. Container files are temporary; use supported external storage for durable uploads. Tests must use mocks or a newly created isolated dependency, never an existing database. Review `.env.example`; do not commit the populated file.

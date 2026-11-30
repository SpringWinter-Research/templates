# Next.js with PostgreSQL

An App Router application uses a server-side PostgreSQL readiness route. Architecture: browser → Next.js Fargate web server → private PostgreSQL. The page contains no database credentials. `/api/health` is liveness; `/api/ready` probes PostgreSQL and returns 503 on failure. This application requires server compute; it is not a static export.

## Local development and tests

Use Node 24. Run `npm ci`, `npm test`, and `npm run build`. Tests use a fake pool and never open a database. Set `DATABASE_URL` locally to a **new isolated PostgreSQL database**, then `npm run dev` or `npm start` after building. The default port is 3000. Never prefix database variables with `NEXT_PUBLIC_`. Remote PostgreSQL requires verified TLS. Use `NODE_EXTRA_CA_CERTS` when a trusted RDS CA bundle is needed.

Build with `docker build -t next-postgres-template .`. It creates Next.js standalone output, copies runtime dependencies and static chunks, and runs as the Node user. Set `DATABASE_URL` at runtime, not at image build. No external font download is required. There are no migrations or seeds.

## SpringWinter resource settings

Create or explicitly reuse PostgreSQL, then a GitHub-backed web server using `Dockerfile`, context `.`, port `3000`, health path `/api/health`. Set runtime `DATABASE_URL`. Verify the page and `/api/ready`; a running container alone does not prove the database is reachable. Bind the standalone server to `0.0.0.0` as the Dockerfile does. Review [Next.js deployment](https://nextjs.org/docs/app/getting-started/deploying) and [standalone output](https://nextjs.org/docs/app/api-reference/config/next-config-js/output).

## Deploy with a coding agent

SpringWinter is one optional hosting choice. Read its current [agent playbook](https://springwinter.dev/agents/api.md) and [public OpenAPI contract](https://springwinter.dev/api/openapi.json). Authenticate with a locally configured `SPRINGWINTER_TOKEN` (or existing `SPRINGWINTER_API_TOKEN`). Complete customer-owned AWS connection and GitHub authorization when required. Copy this template into its own repository; select that repository and its Dockerfile/build context. In a monorepo, Dockerfile paths are repository-relative and build contexts use the template subdirectory.

Ask the agent: "Inspect this repository, check SpringWinter compatibility and existing resources, estimate regional AWS charges and platform fees, then present a deployment plan for approval. After approval, deploy through the current API, observe workflows, and verify health and representative features. Stop on unsupported requirements."

Do not put tokens or passwords in chat. Set variables locally for development and through the platform's environment settings for deployment. Confirm region, public exposure, resource settings, costs, backups, and cleanup before creating resources. An accepted API response is not completion. No AWS deployment has been performed for this template.

## Cost assumptions and resource planning

The suggested starting point is one small process (0.25 vCPU, 0.5–1 GiB memory, subject to measured fit and supported sizing). This is planning guidance, not a measured production capacity claim. AWS charges vary by Region, uptime, traffic, storage, and availability. Include shared load balancing for HTTP compute, build minutes, logs, data transfer, dependency capacity, and backups. Static delivery adds S3 and CloudFront usage. A worker has no load balancer of its own. No fixed dollar estimate is asserted without a selected Region and configuration. Use the [AWS calculator](https://calculator.aws/) and current [SpringWinter pricing](https://springwinter.dev/pricing); show line-item assumptions before approval. Capacity limits are not budget caps.

## Security and limitations

These are starter applications, not complete production services. Add authentication, application authorization, validation, monitoring, backup/restore checks, and dependency updates before handling customer data. Health checks do not prove a full application flow. No secrets are included. Use verified TLS for remote PostgreSQL/Valkey; do not disable certificate checks to fix a connection error. Container files are temporary; use supported external storage for durable uploads. Tests must use mocks or a newly created isolated dependency, never an existing database. Review `.env.example`; do not commit the populated file.

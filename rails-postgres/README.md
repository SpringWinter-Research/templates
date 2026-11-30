# Rails API with PostgreSQL

A small Rails API application uses Puma and PostgreSQL. Architecture: browser → Rails web server → private PostgreSQL. `/` returns a greeting, `/health` is liveness, `/ready` executes `SELECT 1`. No schema, migrations, fixtures, or seeds are required. Readiness failures return a safe 503 response.

## Local development and tests

Use Ruby 3.4 or newer, Bundler, and PostgreSQL client headers. Run `bundle install`, then `bundle exec ruby test/health_test.rb`. This test sets a deliberately unreachable test URL and never opens an existing database. For manual verification, create a **new isolated PostgreSQL database**. Set `DATABASE_URL` and a locally generated `SECRET_KEY_BASE` before starting: `bundle exec puma -b tcp://0.0.0.0:3000 config.ru`. The database URL must be set explicitly for every environment. Do not run Rails database commands against an existing target.

Generate the secret locally with `ruby -rsecurerandom -e 'puts SecureRandom.hex(64)'` and store it outside source control. Use verified TLS for remote PostgreSQL; supply the trusted RDS CA with libpq's `PGSSLROOTCERT` when needed. Build with `docker build -t rails-postgres-template .`. The image runs as an unprivileged user on port 3000. A production launch requires runtime `DATABASE_URL` and `SECRET_KEY_BASE`.

## SpringWinter resource settings

Create or explicitly reuse a compatible PostgreSQL resource. Deploy a GitHub-backed web server with `Dockerfile`, context `.`, port `3000`, health path `/health`. Set runtime `DATABASE_URL`, `SECRET_KEY_BASE`, and `RAILS_ENV=production`. Verify `/ready` before treating database connectivity as working. If adding migrations later, define an explicit approved migration step and backup strategy; do not invent an API release-command feature.

## Deploy with a coding agent

SpringWinter is one optional hosting choice. Read its current [agent playbook](https://springwinter.dev/agents/api.md) and [public OpenAPI contract](https://springwinter.dev/api/openapi.json). Authenticate with a locally configured `SPRINGWINTER_TOKEN` (or existing `SPRINGWINTER_API_TOKEN`). Complete customer-owned AWS connection and GitHub authorization when required. Copy this template into its own repository; select that repository and its Dockerfile/build context. In a monorepo, Dockerfile paths are repository-relative and build contexts use the template subdirectory.

Ask the agent: "Inspect this repository, check SpringWinter compatibility and existing resources, estimate regional AWS charges and platform fees, then present a deployment plan for approval. After approval, deploy through the current API, observe workflows, and verify health and representative features. Stop on unsupported requirements."

Do not put tokens or passwords in chat. Set variables locally for development and through the platform's environment settings for deployment. Confirm region, public exposure, resource settings, costs, backups, and cleanup before creating resources. An accepted API response is not completion. No AWS deployment has been performed for this template.

## Cost assumptions and resource planning

The suggested starting point is one small process (0.25 vCPU, 0.5–1 GiB memory, subject to measured fit and supported sizing). This is planning guidance, not a measured production capacity claim. AWS charges vary by Region, uptime, traffic, storage, and availability. Include shared load balancing for HTTP compute, build minutes, logs, data transfer, dependency capacity, and backups. Static delivery adds S3 and CloudFront usage. A worker has no load balancer of its own. No fixed dollar estimate is asserted without a selected Region and configuration. Use the [AWS calculator](https://calculator.aws/) and current [SpringWinter pricing](https://springwinter.dev/pricing); show line-item assumptions before approval. Capacity limits are not budget caps.

## Security and limitations

These are starter applications, not complete production services. Add authentication, application authorization, validation, monitoring, backup/restore checks, and dependency updates before handling customer data. Health checks do not prove a full application flow. No secrets are included. Use verified TLS for remote PostgreSQL/Valkey; do not disable certificate checks to fix a connection error. Container files are temporary; use supported external storage for durable uploads. Tests must use mocks or a newly created isolated dependency, never an existing database. Review `.env.example`; do not commit the populated file.

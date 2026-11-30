# Application starters for your own AWS account

Five independently usable deployment starters. Build locally, then ask your coding
agent to propose deployment through SpringWinter or your preferred host. These are
small examples, not a production-readiness certification or verified AWS deployments.

**Version:** 0.1.0 · **License:** [MIT](LICENSE).
[Source](https://github.com/SpringWinter-Research/templates) ·
[Release](https://github.com/SpringWinter-Research/templates/releases/tag/v0.1.0) ·
[Deployment skill](https://github.com/SpringWinter-Research/skills).

| Template | Resources | Health and dependency checks |
| --- | --- | --- |
| [Next.js + PostgreSQL](nextjs-postgres/README.md) | Web server + PostgreSQL | `/api/health`, `/api/ready` |
| [React + FastAPI](react-fastapi/README.md) | Static website + web server | Backend `/health`; browser greeting/CORS |
| [Node.js + PostgreSQL](node-postgres/README.md) | Web server + PostgreSQL | `/health`, `/ready` |
| [Rails + PostgreSQL](rails-postgres/README.md) | Web server + PostgreSQL | `/health`, `/ready` |
| [Valkey worker](worker-valkey/README.md) | Background worker + private cache | Operator health command; enqueue/result/ack |

## Quick start

1. Choose the template matching your application architecture.
2. Clone the public release and copy the template into a new project:

   ```sh
   git clone --branch v0.1.0 --depth 1 https://github.com/SpringWinter-Research/templates.git
   ```

3. Follow its README to install dependencies, set local variables, and test.
   React + FastAPI has separate frontend/backend contexts. Preserve lockfiles.
4. [Install the SpringWinter skill](https://github.com/SpringWinter-Research/skills#codex)
   or give the agent the [public playbook](https://springwinter.dev/agents/api.md).
5. Ask: “Inspect this app and propose deployment into my AWS account with a cost
   estimate. Do not create resources yet.”
6. Review and approve the proposed infrastructure, costs, data/migration steps,
   and verification. Account signup, local token setup, AWS connection stack,
   and GitHub App authorization are prerequisites. Installation does not provision.

Each template README contains framework-specific local setup, build/start commands,
health checks, architecture, deployment instructions, resource requirements,
cost assumptions, and operational limits. No private source repository is needed.

## Costs and limits

AWS infrastructure charges are separate from [platform fees](https://springwinter.dev/pricing).
Use current regional estimates; size limits are not spending caps. Containers have
temporary disks. Store durable data in PostgreSQL or object storage. The worker
uses a TLS-enabled cluster-compatible Valkey endpoint and database 0; a standalone
plain Redis example is insufficient. Static frontend variables are public.
These starters have no real business authentication or production configuration.
Review security, backup/restore, migrations, actual capacity, HTTPS and private
service access before a production claim. No AWS deployment is claimed.

## Validation and releases

Run `python3 validate.py`, then each template's documented tests and builds.
Use new isolated databases/services only. [Validation evidence](VALIDATION.md)
distinguishes local tests, container checks, architectures and unverified AWS behavior.
The committed npm, uv and Bundler lockfiles make setup reproducible.

Use `python3 package.py /tmp/springwinter-templates.zip` for the explicit allowlisted
source exporter. Dependencies, environments, local certificates and build outputs
are excluded. Review [release steps](RELEASE.md), [contribution](CONTRIBUTING.md),
and [private security reporting](SECURITY.md). Original starter code is MIT;
dependency licenses remain separate. Preserve the LICENSE when redistributing.

[Framework guides](https://springwinter.dev/deploy) ·
[Documentation](https://docs.springwinter.dev) ·
[API contract](https://springwinter.dev/api/openapi.json) ·
[Version history](CHANGELOG.md).

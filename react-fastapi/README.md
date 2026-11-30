# React frontend with FastAPI backend

Two independently deployable processes: browser → static React site on CloudFront; browser → public FastAPI web server. This sample has no database. The API returns a greeting at `/api/message` and liveness at `/health`. The frontend shows a safe error if the API is unavailable. Requests cross origins, so configure the exact frontend origin for CORS.

## Local development and tests

Use Node 24 and Python 3.13 with uv. In this directory: `npm ci`, `npm test`, `npm run build`. Start the backend with `cd backend`, `uv sync --frozen`, `uv run python -m unittest`, and `uv run uvicorn main:app --host 0.0.0.0 --port 8000`. In another terminal, run `npm run dev` from this directory. Default API URL is the current origin; set `VITE_API_URL=http://localhost:8000` for split local development. The backend defaults to `CORS_ORIGINS=http://localhost:5173`.

The backend image uses `backend/` as build context: `docker build -t fastapi-template backend`. It listens on `0.0.0.0:8000`. Static frontend output is `dist/`; it has no runtime Docker container. Rebuild the frontend whenever `VITE_API_URL` changes. This value is public and must contain no secret. API tests use FastAPI TestClient and no external dependency.

## SpringWinter resource settings

Deploy the backend web server from `backend/Dockerfile`, context `backend`, port `8000`, health path `/health`. Set `CORS_ORIGINS` to the exact final frontend origin. Deploy a static website from this template root with build command `npm ci && npm run build`, output `dist`, and build variable `VITE_API_URL` set to the backend HTTPS origin. Use the managed URLs first; update CORS after a custom frontend hostname is ready. Do not enable wildcard CORS or add private credentials to the browser. Verify the rendered greeting in the browser and API response; liveness alone does not test CORS. See [FastAPI Docker guidance](https://fastapi.tiangolo.com/deployment/docker/).

## Deploy with a coding agent

SpringWinter is one optional hosting choice. Read its current [agent playbook](https://springwinter.dev/agents/api.md) and [public OpenAPI contract](https://springwinter.dev/api/openapi.json). Authenticate with a locally configured `SPRINGWINTER_TOKEN` (or existing `SPRINGWINTER_API_TOKEN`). Complete customer-owned AWS connection and GitHub authorization when required. Copy this template into its own repository; select that repository and its Dockerfile/build context. In a monorepo, Dockerfile paths are repository-relative and build contexts use the template subdirectory.

Ask the agent: "Inspect this repository, check SpringWinter compatibility and existing resources, estimate regional AWS charges and platform fees, then present a deployment plan for approval. After approval, deploy through the current API, observe workflows, and verify health and representative features. Stop on unsupported requirements."

Do not put tokens or passwords in chat. Set variables locally for development and through the platform's environment settings for deployment. Confirm region, public exposure, resource settings, costs, backups, and cleanup before creating resources. An accepted API response is not completion. No AWS deployment has been performed for this template.

## Cost assumptions and resource planning

The suggested starting point is one small process (0.25 vCPU, 0.5–1 GiB memory, subject to measured fit and supported sizing). This is planning guidance, not a measured production capacity claim. AWS charges vary by Region, uptime, traffic, storage, and availability. Include shared load balancing for HTTP compute, build minutes, logs, data transfer, dependency capacity, and backups. Static delivery adds S3 and CloudFront usage. A worker has no load balancer of its own. No fixed dollar estimate is asserted without a selected Region and configuration. Use the [AWS calculator](https://calculator.aws/) and current [SpringWinter pricing](https://springwinter.dev/pricing); show line-item assumptions before approval. Capacity limits are not budget caps.

## Security and limitations

These are starter applications, not complete production services. Add authentication, application authorization, validation, monitoring, backup/restore checks, and dependency updates before handling customer data. Health checks do not prove a full application flow. No secrets are included. Use verified TLS for remote PostgreSQL/Valkey; do not disable certificate checks to fix a connection error. Container files are temporary; use supported external storage for durable uploads. Tests must use mocks or a newly created isolated dependency, never an existing database. Review `.env.example`; do not commit the populated file.

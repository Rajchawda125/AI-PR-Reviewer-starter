# Implementation roadmap

## Phase 1 — Local starter (included)
- React review dashboard
- Python FastAPI API
- Python and C++ heuristic checks
- Optional Gemini review
- MCP tools
- GitHub webhook receiver scaffold

## Phase 2 — Real GitHub App
1. Create a GitHub App in GitHub Developer Settings.
2. Configure repository permissions: Metadata read, Pull requests read/write, Contents read (minimum required).
3. Subscribe to `pull_request` events.
4. Configure webhook secret and validate `X-Hub-Signature-256`.
5. Implement installation-token generation.
6. Fetch PR changed files and patches with pagination.
7. Run analyzers on diff context.
8. Publish a single review with inline comments only when line positions map correctly.
9. Add idempotency so webhook retries do not duplicate comments.

## Phase 3 — Agentic workflow
- Agent plans which analysis tools to call.
- MCP server exposes approved tools only.
- Agent must cite file/line evidence for every finding.
- Verification stage rejects unsupported claims.
- Human-readable summary and severity.

## Phase 4 — Persistence and cloud
- PostgreSQL schema and migrations.
- AWS Lambda/API Gateway deployment.
- Secrets Manager for credentials.
- CloudWatch logs and alarms.
- Rate limiting, authentication, audit logs.

## Important
C++ support is initially heuristic plus optional cppcheck. `clang-tidy` integration and compile-database support are later tasks.

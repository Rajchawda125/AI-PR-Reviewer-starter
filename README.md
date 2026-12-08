# AI PR Reviewer

A beginner-friendly starter for a GitHub-first Pull Request Reviewer with a React dashboard, Python API, MCP tool server, and C++ static-analysis adapter.

## Current scope
- React dashboard UI with manual code-review submission.
- FastAPI backend with a deterministic Python/C++ heuristic analyzer.
- Optional Gemini review (requires `GEMINI_API_KEY`).
- GitHub webhook endpoint scaffold for `pull_request` events.
- MCP server exposing review tools.
- C++ analyzer adapter using `cppcheck` when installed, with a safe fallback message.

> This is a starter implementation, not a production-ready GitHub App. GitHub App installation, webhook signature verification, PR diff retrieval, and posting inline review comments are intentionally marked as integration tasks. Do not expose API keys or webhook secrets in frontend code.

## Requirements
- Python 3.11+
- Node.js 20+
- C++ compiler (optional)
- cppcheck (optional)
- GitHub account (for later integration)
- Gemini API key (optional)

## Run backend
1. Open `backend` in VS Code.
2. Create a virtual environment using the Python extension's environment UI, or use the README setup instructions in `backend/README.md`.
3. Install `backend/requirements.txt`.
4. Copy `.env.example` to `.env` and add your Gemini key if you want AI review.
5. Start the FastAPI app. See `backend/README.md`.

## Run frontend
Open `frontend` in VS Code and follow `frontend/README.md`.

## Architecture
GitHub PR webhook -> FastAPI -> static analyzers / MCP tools -> optional Gemini review -> review result.
React dashboard calls FastAPI directly for manual review and displays the result.

## Security notes
- Never commit `.env`.
- Treat PR code as untrusted input.
- Do not execute submitted code.
- Add GitHub webhook HMAC verification before public deployment.
- Add GitHub App least-privilege permissions before enabling PR write operations.
Testing AI PR Reviewer GitHub integration.
Testing automatic AI PR review webhook - second test.

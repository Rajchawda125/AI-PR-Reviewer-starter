# Backend setup

Recommended Python version: 3.11 or 3.12.

Install dependencies from `requirements.txt`, then start the API with:
`uvicorn app.main:app --reload`

Open http://127.0.0.1:8000/docs to explore the API.

For a beginner-friendly GUI workflow in VS Code:
- Open this folder.
- Use the Python extension to select/create an environment.
- Use the Python Environments view to install requirements, or ask an AI coding assistant to run the install task after reviewing it.
- Copy the root `.env.example` to `backend/.env` only if you configure the backend to load it; never put secrets in React.

The starter API does not execute submitted source code.

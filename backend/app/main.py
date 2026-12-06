
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from .schemas import ReviewRequest, ReviewResponse, Finding
from .mcp_client import review_with_mcp
from .ai_review import get_ai_review

load_dotenv()

app = FastAPI(title="AI PR Reviewer API", version="0.2.0")

app.add_middleware(
    CORSMiddleware,
   allow_origins=[
    "http://localhost:5173",
    "http://localhost:5174",
],  allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "ai-pr-reviewer"
    }


@app.post("/api/review", response_model=ReviewResponse)
async def review(request: ReviewRequest):

    # Step 1: Run the appropriate MCP tool
    try:
        findings_data = await review_with_mcp(
            request.language,
            request.code,
            request.filename
        )

        findings = [
            Finding(**item)
            for item in findings_data
        ]

    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"MCP analysis failed: {type(exc).__name__}: {exc}"
        )

    # Step 2: Send MCP findings to Gemini AI
    finding_dicts = [
        finding.model_dump()
        for finding in findings
    ]

    ai_text = get_ai_review(
        request.language,
        request.code,
        finding_dicts
    )

    # Step 3: Prepare response
    summary = (
        f"Review completed. "
        f"{len(findings)} MCP finding(s) detected."
    )

    if ai_text and ai_text.startswith("AI review unavailable:"):
        summary += " AI review could not be completed."

    return ReviewResponse(
        filename=request.filename,
        language=request.language,
        summary=summary,
        findings=findings,
        ai_review=ai_text
    )


@app.post("/api/github/webhook")
async def github_webhook(request: Request):

    # SECURITY TODO: Verify X-Hub-Signature-256.
    # INTEGRATION TODO: Fetch PR diff and publish GitHub review.

    event = request.headers.get(
        "X-GitHub-Event",
        "unknown"
    )

    payload = await request.json()

    if event != "pull_request":
        return {
            "received": True,
            "ignored_event": event
        }

    action = payload.get("action")

    return {
        "received": True,
        "event": event,
        "action": action,
        "message": (
            "Webhook scaffold received the event. "
            "GitHub App diff retrieval and PR comment "
            "publishing are not implemented yet."
        )
    }

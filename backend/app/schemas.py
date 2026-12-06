from pydantic import BaseModel, Field
from typing import Literal

class ReviewRequest(BaseModel):
    language: Literal["python", "cpp"] = "python"
    code: str = Field(min_length=1, max_length=100_000)
    filename: str = "snippet"

class Finding(BaseModel):
    severity: Literal["critical", "high", "medium", "low", "info"]
    title: str
    message: str
    line: int | None = None
    source: str = "static"

class ReviewResponse(BaseModel):
    filename: str
    language: str
    summary: str
    findings: list[Finding]
    ai_review: str | None = None


import os
from google import genai


def get_ai_review(language: str, code: str, findings: list[dict]) -> str | None:
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return None

    try:
        client = genai.Client(api_key=api_key)

        model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
        prompt = f"""
Review this {language} code for correctness, security,
maintainability and performance.

Do not invent issues. Refer to exact evidence in the code.
Distinguish confirmed issues from suggestions.

Static analyzer findings: {findings}

Code:
```{language}
{code[:30000]}
```
"""

        response = client.models.generate_content(
            model=model,
            contents=prompt
        )

        return getattr(response, "text", None)

    except Exception as exc:
        return f"AI review unavailable: {type(exc).__name__}: {exc}"

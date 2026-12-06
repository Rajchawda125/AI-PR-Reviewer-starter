import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from .schemas import Finding

def analyze_python(code: str) -> list[Finding]:
    findings: list[Finding] = []
    patterns = [
        (r"\beval\s*\(", "high", "Use of eval()", "Avoid eval() on untrusted or externally supplied data."),
        (r"\bexec\s*\(", "high", "Use of exec()", "Executing dynamically constructed code can create a code-injection risk."),
        (r"(?i)(password|api_key|secret)\s*=\s*['\"][^'\"]{4,}['\"]", "high", "Possible hardcoded secret", "Move credentials to environment variables or a secret manager."),
        (r"\bexcept\s*:", "low", "Bare except clause", "Catch specific exception types so errors are not hidden."),
        (r"\bpickle\.loads?\s*\(", "medium", "Pickle deserialization", "Never load pickle data from an untrusted source."),
    ]
    for pattern, severity, title, message in patterns:
        for match in re.finditer(pattern, code):
            line = code.count("\n", 0, match.start()) + 1
            findings.append(Finding(severity=severity, title=title, message=message, line=line))
    return findings


def analyze_cpp(code: str, filename: str = "snippet.cpp") -> list[Finding]:
    findings: list[Finding] = []

    checks = [
        (r"\bgets\s*\(", "high", "Unsafe gets() usage",
         "gets() cannot limit input length; use a bounded input method."),
        (r"\bstrcpy\s*\(", "medium", "Unbounded strcpy()",
         "Prefer a bounds-checked alternative and validate destination capacity."),
        (r"\bsystem\s*\(", "medium", "system() call",
         "Avoid shell execution with untrusted input."),
        (r"\bnew\s+\w+", "info", "Manual allocation",
         "Ensure every allocation has clear ownership and is released."),
    ]

    # Existing security checks
    for pattern, severity, title, message in checks:
        for match in re.finditer(pattern, code):
            line = code.count("\n", 0, match.start()) + 1
            findings.append(Finding(
                severity=severity,
                title=title,
                message=message,
                line=line
            ))

    # Basic null pointer dereference detection
    null_pointer_pattern = (
        r"\b(\w+)\s*=\s*(?:nullptr|NULL|0)\s*;"
        r"[\s\S]{0,200}?\*\s*\1\b"
    )

    for match in re.finditer(null_pointer_pattern, code):
        line = code.count("\n", 0, match.start()) + 1
        findings.append(Finding(
            severity="high",
            title="Possible null pointer dereference",
            message="A pointer initialized to null appears to be dereferenced. Check the pointer before accessing it.",
            line=line
        ))

    # Run cppcheck if installed
    if shutil.which("cppcheck"):
        suffix = Path(filename).suffix or ".cpp"

        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / ("input" + suffix)
            source.write_text(code, encoding="utf-8")

            try:
                proc = subprocess.run(
                    [
                        "cppcheck",
                        "--enable=warning,style,performance,portability",
                        "--template={severity}|{line}|{message}",
                        str(source)
                    ],
                    capture_output=True,
                    text=True,
                    timeout=15
                )

                for output_line in (proc.stdout + "\n" + proc.stderr).splitlines():
                    parts = output_line.split("|", 2)

                    if len(parts) == 3 and parts[1].isdigit():
                        sev = parts[0].lower()
                        severity = sev if sev in {
                            "high", "medium", "low", "info"
                        } else "info"

                        findings.append(Finding(
                            severity=severity,
                            title="Cppcheck finding",
                            message=parts[2],
                            line=int(parts[1]),
                            source="cppcheck"
                        ))

            except (subprocess.TimeoutExpired, OSError):
                pass

    return findings

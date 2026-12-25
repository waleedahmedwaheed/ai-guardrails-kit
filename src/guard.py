"""Guardrails pipeline stub."""

from __future__ import annotations
import re

PII_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

def redact(text: str) -> str:
    return PII_EMAIL.sub("[REDACTED_EMAIL]", text)

def main() -> None:
    sample = "Contact me at user@example.com about the refund."
    print("Original:", sample)
    print("Redacted:", redact(sample))

if __name__ == "__main__":
    main()

# AI Guardrails Kit

LLM guardrails starter for input checks, PII redaction, policy filters, and safe output validation.

Production AI apps need a safety layer around prompts and model responses, not just a smarter model.

## Features

- PII redaction demo
- Input / output policy hooks
- Block or rewrite unsafe content
- Audit log of guardrail decisions

## Project layout

```text
src/
  guard.py       # redaction + pipeline demo
  policies.py    # policy stubs
requirements.txt
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python -m src.guard
```

## Pipeline

```text
User input -> validate -> redact -> model -> validate output -> return / block
```

## Roadmap

- [ ] Jailbreak pattern checks
- [ ] Schema-constrained JSON outputs
- [ ] Configurable policy files
- [ ] Metrics for blocked vs allowed

## License

MIT

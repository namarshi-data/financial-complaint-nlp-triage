# FastAPI Usage Guide

The FastAPI backend exposes the complaint intelligence workflow through API endpoints.

## Start the API

From the project root:

```powershell
$env:PYTHONPATH="src"
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

Open the Swagger documentation:

```text
http://localhost:8000/docs
```

## Example `/predict` Request

```json
{
  "text": "There are unauthorized transactions on my bank account. I did not make these purchases and I am worried someone has access to my account.",
  "generate_reply": true
}
```

## Expected Response Contents

The API response is designed to return structured outputs that can support analyst review:

- complaint category prediction
- top prediction probabilities
- priority score
- escalation reasons
- human-review flag
- RAG policy retrieval results
- one-line draft response preview
- full analyst-review draft response

## Example `curl` Request

```bash
curl -X POST http://localhost:8000/predict   -H "Content-Type: application/json"   -d "{"text":"There are unauthorized transactions on my bank account. I did not make these purchases and I am worried someone has access to my account.","generate_reply":true}"
```

## Governance Notes

The API is designed for portfolio demonstration and analyst-support workflows. It should not be used as an automated customer decisioning system.

Before production use, the API would need:

- authentication and authorization
- audit logging
- request/response monitoring
- PII redaction
- model performance monitoring
- RAG retrieval quality monitoring
- human approval workflow for generated responses

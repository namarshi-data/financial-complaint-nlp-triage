# System Architecture

## Summary

The project turns free-text financial complaints into structured outputs for triage: a product category, a priority score with a human-review flag, relevant complaint-handling guidance and a draft reply for an analyst to approve. The same workflow is available in a Streamlit app and through a FastAPI endpoint, and notebook 07 exports Power BI-ready tables for reporting.

---

## Business objective

A complaint operations or risk analytics team needs to know, for each complaint:

- which product team should handle it
- how urgently it needs attention
- whether a person must review it before anything is sent
- which internal guidance applies
- how volumes, timeliness and categories are trending

---

## Request flow

```mermaid
flowchart LR
    A["Complaint text"] --> B["Clean text<br/>(redaction tokens, whitespace)"]
    B --> C["Classify<br/>(TF-IDF + logistic regression)"]
    C --> D["Priority rules and<br/>human-review flag"]
    D --> E["Retrieve policy guidance<br/>(TF-IDF over 5 policies)"]
    E --> F["Draft reply for analyst review<br/>(template, or Azure OpenAI if configured)"]
    F --> G["Streamlit app /<br/>FastAPI /predict"]
```

Reporting runs separately: notebook 07 reads the full CFPB extract and writes Power BI tables.

---

## Components

| Layer | What it does | Where |
|---|---|---|
| Ingestion | Loads CFPB complaint records and checks required columns | `src/complaint_ai/data/ingest.py`, `schema.py` |
| Text preparation | Removes CFPB redaction tokens and bracketed amounts, normalizes whitespace, maps product names to labels | `src/complaint_ai/data/preprocess.py` |
| Classification | TF-IDF features with logistic regression; returns the label, confidence and top five classes | `src/complaint_ai/models/predict.py`, `models/baseline_tfidf_logreg.joblib` |
| Priority scoring | Keyword, category, confidence and length rules produce a 0–100 score, a Low/Medium/High/Critical band and a review flag | `src/complaint_ai/agents/priority.py` |
| Policy retrieval | TF-IDF search over paragraphs of five demo policy documents; sentence-transformer embeddings with FAISS are optional | `src/complaint_ai/rag/` |
| Reply drafting | Template reply using category, priority and retrieved guidance; Azure OpenAI is used only when credentials are set | `src/complaint_ai/agents/response_agent.py` |
| App | Analyst interface for one complaint at a time | `app/streamlit_app.py` |
| API | `GET /health` and `POST /predict` | `api/main.py` |
| Reporting | Star-schema exports for Power BI | `notebooks/07_powerbi_export_tables.ipynb`, `scripts/export_powerbi_tables.py` |

---

## Models

| Model | Status |
|---|---|
| TF-IDF + linear SVC | Best scores on the 160,798-complaint test set (accuracy 0.835, weighted F1 0.838) |
| TF-IDF + logistic regression | Served by the app and API, because the review rule needs a confidence score (accuracy 0.809) |
| TF-IDF + naive Bayes | Baseline |
| LSTM + attention | Benchmark on the same test set (accuracy 0.780); not promoted |
| DistilBERT (384 tokens, class-weighted) | Trained and tested on small balanced samples; not yet comparable with the models above |

Details and per-class results: [model card](model_card.md).

---

## Priority scoring

Scores start at 20 and are capped at 100.

| Signal | Points |
|---|---:|
| Critical keyword (fraud, identity theft, unauthorized, foreclosure, lawsuit, garnishment, eviction, bankruptcy, discrimination) | +35 |
| High-risk keyword (credit score, collections, harassment, late fee, incorrect report, closed account, chargeback, escalation) | +20 |
| Regulatory-sensitive category (mortgage, debt collection, credit reporting) | +10 |
| Model confidence below 0.45 | +15 |
| Narrative longer than 250 words | +5 |

75 or more is Critical, 55 or more is High, 35 or more is Medium. High and Critical cases, and any prediction below 0.45 confidence, require human review.

Example output:

```json
{
  "priority": "Critical",
  "score": 85,
  "reasons": [
    "Critical keyword detected: fraud",
    "High-risk keyword detected: credit score",
    "Regulatory-sensitive category: credit_reporting"
  ],
  "human_review_required": true
}
```

The rules have not yet been validated against an outcome. On the 1,000-complaint sample they flag 36% of complaints for review, and complaints rated Critical ended in relief no more often than those rated Low.

---

## Controls in place

| Area | Control |
|---|---|
| Secrets | Azure credentials load from `.env`; `.env.example` lists the keys |
| Human review | Every draft is labelled for analyst review; nothing is sent automatically |
| Grounding | Drafts include the retrieved guidance; the LLM system prompt forbids promising refunds, corrections or legal outcomes |
| Leakage | Company response, timeliness and dispute fields are excluded from classification features |
| Testing | Unit tests for cleaning, label mapping and priority scoring run in GitHub Actions |

## What production would add

| Area | Control |
|---|---|
| PII | Redaction beyond the CFPB's own masking before any LLM call |
| Audit | Log model version, policy version, prediction, confidence, retrieved passages and the analyst's final action |
| Monitoring | Category mix, confidence distribution, drift, latency and error rate |
| Security | API authentication, access control and a secrets manager |
| Case management | Integration with a real review queue instead of the demo app |

---

## Limitations

- The policy documents are short demo policies, not a real institution's procedures.
- Human review is shown in the app, not connected to a case-management system.
- The priority rules are untested against outcomes.
- The DistilBERT results are not comparable with the full-data models.

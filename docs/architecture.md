# System Architecture: Financial Complaint Intelligence & Resolution Agent

## Summary

This project implements an end-to-end complaint intelligence workflow for financial services. It converts unstructured customer complaint narratives into structured outputs that can support triage, risk monitoring, analyst review, API integration, and Power BI reporting.

The architecture is intentionally designed to demonstrate the skills commonly requested in Canadian finance and banking analytics roles: Python, data validation, NLP, machine learning, Power BI-ready reporting, API deployment, Azure/OpenAI readiness, governance, and human-in-the-loop risk controls.

---

## Business Objective

Financial institutions receive high volumes of customer complaints across products such as credit reporting, credit cards, bank accounts, mortgages, loans, and debt collection. A complaint operations or risk analytics team needs to identify:

- complaint category
- escalation priority
- potential operational or regulatory risk
- relevant complaint-handling policy guidance
- whether a human analyst must review the case
- structured outputs for reporting and monitoring

This project simulates that workflow using a deployable analytics architecture.

---

## High-Level Architecture

```mermaid
flowchart LR
    A[Raw Complaint Data] --> B[Data Validation & Cleaning]
    B --> C[Text Preprocessing]
    C --> D[Complaint Classification Model]
    D --> E[Priority & Escalation Scoring]
    E --> F[RAG Policy Retrieval]
    F --> G[Analyst-Review Draft Response]
    G --> H[Streamlit App]
    G --> I[FastAPI Endpoint]
    E --> J[Power BI Export Tables]
    J --> K[Power BI Risk Dashboard]
```

---

## Architecture Layers

| Layer | What it does | Project evidence | Recruiter signal |
|---|---|---|---|
| Data ingestion | Loads CFPB-style financial complaint data and validates required columns | raw/sample data pipeline | Data preparation and pipeline thinking |
| Data validation | Checks required fields, narrative availability, complaint IDs, and reporting assumptions | validation utilities and governance notes | Data quality mindset |
| Text preprocessing | Normalizes narratives, labels, whitespace, and train/test input | preprocessing functions | NLP readiness |
| Classification model | Predicts financial complaint category from narrative text | TF-IDF Logistic Regression baseline; RNN/LSTM/BERT-ready structure | Machine learning and NLP |
| Priority scoring | Scores Low, Medium, High, or Critical risk based on category, confidence, and risk language | `score_priority` logic | Risk analytics and business rules |
| RAG retrieval | Retrieves policy guidance from complaint-handling knowledge base | TF-IDF/FAISS-ready retrieval layer | GenAI and explainability |
| Response agent | Creates analyst-reviewable response draft using category, priority, and policy context | Azure OpenAI-ready response agent with fallback template | Human-in-the-loop automation |
| Application layer | Allows analysts to test a complaint through a Streamlit interface | Streamlit app | Portfolio demo and stakeholder communication |
| API layer | Exposes `/health` and `/predict` endpoints for integration | FastAPI backend | Deployment and system integration |
| BI layer | Exports complaint analytics tables for Power BI | Power BI CSV export script and dashboard PDF | Business intelligence and reporting |

---

## Detailed Processing Flow

### 1. Data Ingestion

The data ingestion layer reads complaint records with fields such as complaint narrative, product category, issue, company, response outcome, timely response flag, date received, state, and complaint ID.

Key controls:

- validate required columns
- exclude unusable text records from model training
- preserve complaint ID for traceability
- separate raw, processed, model, and reporting outputs

---

### 2. Text Preprocessing

The preprocessing layer prepares narrative text for modeling.

Typical steps:

- remove excessive whitespace
- normalize labels
- clean redaction tokens
- handle missing narratives
- create train/test split
- prepare text and label arrays for modeling

This is important because complaint narratives are unstructured and can contain noise, redactions, inconsistent wording, and sensitive information.

---

### 3. Model Layer

The project supports a model maturity path:

| Model | Purpose |
|---|---|
| TF-IDF + Logistic Regression | Transparent and fast baseline for local demo |
| RNN | Sequence-model foundation |
| LSTM | Better handling of long text dependencies |
| LSTM + Attention | More interpretable sequence model |
| BERT / RoBERTa | Transformer-based benchmark path |

The baseline model is used for local demonstration because it is fast, stable, and easy to explain in interviews. The deep learning and transformer structure shows how the solution can evolve into a stronger NLP project.

---

### 4. Priority and Escalation Scoring

The priority layer combines:

- predicted complaint category
- model confidence
- complaint keywords
- fraud/identity/legal/escalation language
- product risk signals

Example output:

```json
{
  "priority": "High",
  "score": 80,
  "reasons": [
    "Fraud or unauthorized transaction language detected",
    "Complaint category has elevated operational risk"
  ]
}
```

This is a strong finance analytics feature because it connects machine learning with operational decision support.

---

### 5. RAG Policy Retrieval

The retrieval layer searches complaint-handling guidance from the policy knowledge base.

The local version supports lightweight TF-IDF retrieval. The project is also structured for FAISS and SentenceTransformer retrieval when the environment supports it.

RAG is used to reduce free-form generation risk by grounding the draft response in relevant policy guidance.

---

### 6. Response Agent

The response agent creates an internal draft for analyst review. It is not positioned as an automatic customer-facing response engine.

Design principles:

- include complaint category
- include priority
- include retrieved policy context
- include recommended next step
- include human-review disclaimer
- avoid final decisions without analyst approval

This human-in-the-loop design is important for financial-services governance.

---

### 7. Serving and Integration

The project includes two serving layers.

| Interface | Purpose |
|---|---|
| Streamlit | Business-facing demo for analysts, recruiters, and stakeholders |
| FastAPI | Backend endpoint for system integration and Swagger testing |

Main API endpoints:

- `GET /health`
- `POST /predict`

---

### 8. Reporting Layer

The reporting layer exports Power BI-ready tables for complaint monitoring.

Example reporting outputs:

- complaint volume trend
- top complaint categories
- high-risk complaint rate
- late response complaints
- company concentration
- category/issue drill-down
- data quality and governance summary
- AI-assisted high-risk drivers

---

## Production Considerations

A production version would require stronger controls before customer or regulatory use.

| Area | Production control |
|---|---|
| Secrets | Store Azure/OpenAI keys in Azure Key Vault or another secret manager |
| PII | Redact sensitive information before LLM calls |
| Model governance | Version model artifacts, training data, and model metrics |
| RAG governance | Version policy documents and retrieval index |
| Auditability | Log model version, policy version, prediction, confidence, retrieved passages, and final analyst action |
| Human review | Require analyst approval before any customer-facing response |
| Monitoring | Track drift, confidence distribution, category mix, latency, and error rate |
| Security | Use environment variables, access controls, private storage, and API authentication |

---

## Limitations

This is a portfolio project and should not be treated as a production complaint-handling system without further validation.

Current limitations:

- local demo uses a baseline model for speed
- policy documents are simplified
- human review is simulated, not integrated with a case-management system
- fairness, drift, and calibration monitoring would need deeper implementation
- production security and authentication are not fully implemented
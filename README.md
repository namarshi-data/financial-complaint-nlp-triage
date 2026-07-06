# Financial Complaint Analytics NLP Agent

> End-to-end financial services NLP project for complaint classification, escalation risk scoring, RAG policy retrieval, analyst-review response drafting, FastAPI serving, Streamlit demo, and Power BI-ready reporting.

![Python](https://img.shields.io/badge/Python-3.10%2F3.11-blue)
![FastAPI](https://img.shields.io/badge/API-FastAPI-green)
![Streamlit](https://img.shields.io/badge/App-Streamlit-red)
![Power%20BI](https://img.shields.io/badge/BI-Power%20BI-yellow)
![NLP](https://img.shields.io/badge/NLP-Complaint%20Classification-purple)
![RAG](https://img.shields.io/badge/RAG-Policy%20Retrieval-orange)
![Status](https://img.shields.io/badge/Status-Portfolio%20Ready-brightgreen)

## Recruiter Summary

This project is an end-to-end **financial complaint analytics and NLP platform** that converts unstructured customer complaint narratives into structured business intelligence.

It classifies complaint categories, scores escalation risk, retrieves complaint-handling policy guidance, drafts analyst-reviewable responses, exposes the workflow through **FastAPI** and **Streamlit**, and prepares **Power BI-ready reporting tables** for operational risk monitoring.

The project is designed for Canadian finance, banking, risk, BI, data analyst, analytics engineering, and junior data science roles where employers commonly expect **Python, SQL/BI thinking, Power BI, model evaluation, cloud/API awareness, governance, and business communication**.

---

## Business Problem

Financial institutions receive large volumes of complaints across products such as credit reporting, bank accounts, credit cards, debt collection, mortgages, loans, and money transfers. Many complaints arrive as long free-text narratives, which makes them difficult to classify, triage, monitor, and report consistently.

This project answers practical finance-operations questions:

- What product or complaint category does this narrative belong to?
- Is the complaint low, medium, high, or critical priority?
- Does the case require human review or escalation?
- Which complaint-handling policy guidance is relevant?
- Can an analyst receive a safe first-draft response for review?
- What trends should management monitor in Power BI?

---

## Portfolio Outcome

The final project produces three business-facing outputs:

| Output | Purpose |
|---|---|
| **Streamlit Complaint Intelligence App** | Interactive analyst workflow for complaint classification, risk scoring, RAG policy retrieval, and draft response review |
| **FastAPI Backend** | API endpoint for complaint prediction, priority scoring, policy retrieval, and response generation |
| **Power BI Dashboard Layer** | Complaint volume, timeliness, company benchmarking, high-risk drivers, and data-quality monitoring |

---

## Canadian Finance Role Alignment

Target roles include Data Analyst - Banking / Financial Services, Business Intelligence Analyst, Risk Analyst, Compliance Analytics Analyst, Analytics Engineer, and Junior Data Scientist / NLP Analyst.

| Canadian finance job signal | Project evidence |
|---|---|
| Python analytics | Data cleaning, NLP preprocessing, model training, scoring pipeline, and API service |
| SQL / BI-ready thinking | Fact-style exports, KPI tables, and star-schema-oriented Power BI handoff |
| Power BI / reporting | Dashboard-ready outputs for executive reporting, risk monitoring, company benchmarking, category analysis, data quality, and AI insight pages |
| Risk analytics | Priority scoring, high-risk keyword logic, late-response monitoring, and human-review flags |
| Machine learning | TF-IDF baseline, Linear SVC champion, LSTM + Attention benchmark, and DistilBERT challenger experiments |
| NLP / text analytics | Complaint narrative cleaning, token-length analysis, class imbalance treatment, and transformer fine-tuning |
| RAG / GenAI | Policy retrieval and analyst-review response drafting |
| API / app development | FastAPI backend and Streamlit analyst-facing application |
| Governance | Model card, data dictionary, audit outputs, human-review positioning, environment separation, and responsible-use limitations |

---

## End-to-End Architecture

```mermaid
flowchart LR
    A[Financial Complaint Data] --> B[Data Validation and Text Cleaning]
    B --> C[Complaint Classification Models]
    C --> D[Priority and Escalation Scoring]
    D --> E[RAG Policy Retrieval]
    E --> F[Analyst-Review Draft Response]
    F --> G[Streamlit App]
    F --> H[FastAPI Endpoint]
    B --> I[Power BI Export Tables]
    I --> J[Power BI Risk Monitoring Dashboard]
```

---

## Key Features

| Feature | Description |
|---|---|
| Complaint classification | Predicts complaint categories from unstructured customer narratives |
| Priority and escalation scoring | Assigns risk priority using model confidence, complaint category, and high-risk language |
| Human-review workflow | Flags low-confidence, high-risk, or sensitive complaints for analyst review |
| RAG policy retrieval | Retrieves relevant complaint-handling guidance from local policy documents |
| Analyst-review response drafting | Generates an internal draft response with policy context and human-review disclaimer |
| App and API layer | Provides a Streamlit analyst app and FastAPI prediction endpoint |
| Power BI reporting exports | Produces structured fact, KPI, and monitoring tables for dashboarding |
| Model evaluation | Compares baseline, deep learning, and transformer models using accuracy, macro F1, weighted F1, and class-level review |
| Governance documentation | Includes model card, data dictionary, audit outputs, responsible-use notes, and deployment guidance |

---

## Visual Outputs

### Streamlit Complaint Intelligence App

The Streamlit app lets an analyst enter a complaint and receive model predictions, risk scoring, policy guidance, and a draft response.

![Streamlit App Overview](docs/screenshots/01_streamlit_app_overview.png)

### Complaint Classification and Priority Scoring

The model predicts the complaint category and returns top class probabilities. The risk engine adds priority and human-review logic.

![Complaint Classification Result](docs/screenshots/02_complaint_classification_result.png)

### RAG-Based Policy Retrieval

The retrieval layer searches complaint-handling policy documents and returns relevant guidance for analyst review.

![RAG Policy Retrieval](docs/screenshots/03_rag_policy_retrieval.png)

### Draft Response for Analyst Review

The response agent drafts a safe internal response. It is intentionally labelled for analyst review, not automatic customer delivery.

![AI Resolution Response](docs/screenshots/04_ai_resolution_response.png)

### FastAPI Backend

The backend exposes a production-style API with Swagger documentation.

![FastAPI Swagger Docs](docs/screenshots/05_fastapi_swagger_docs.png)

### API Prediction Response

The `/predict` endpoint returns structured JSON including prediction, priority, RAG results, and a clean draft response preview.

![FastAPI Prediction Response](docs/screenshots/06_fastapi_prediction_response.png)

---

## Model Results and Champion/Challenger Decision

This project does not assume that the most complex model is automatically the best model. It uses a champion/challenger approach.

| Model | Accuracy | Macro F1 | Weighted F1 | Decision |
|---|---:|---:|---:|---|
| TF-IDF Linear SVC | 0.835 | 0.546 | 0.838 | Current general-routing champion |
| LSTM + Attention | 0.780 | 0.544 | 0.801 | Strong deep-learning benchmark |
| First DistilBERT run | 0.530 | 0.484 | 0.484 | Initial transformer benchmark |
| Second-stage DistilBERT, `MAX_LENGTH=384`, class-weighted | 0.698 | 0.679 | 0.690 | Strong rare-class challenger |

### Model Selection Rationale

The TF-IDF Linear SVC model remains the current deployment champion because it has the strongest accuracy and weighted F1, is fast, explainable, and easier to monitor.

The second-stage DistilBERT model is retained as a strong challenger because it improves macro F1, which indicates better treatment of smaller categories. However, it should only be promoted after class-level confusion-matrix review, high-risk recall validation, latency testing, and governance approval.

This is the model-risk decision expected in financial services: promote the model that best balances performance, explainability, operational cost, monitoring readiness, and business risk.

---

## RAG and Response Agent

The RAG layer retrieves relevant complaint-handling policy guidance before response drafting.

The response agent produces an internal draft response that includes:

- customer concern acknowledgement
- complaint category context
- priority and escalation status
- retrieved policy guidance
- recommended next action
- analyst-review disclaimer

The response is intentionally **not** positioned as automatic customer communication. It is analyst-review support.

---

## Quick Start

Recommended for the main app/API demo: **Python 3.10 or 3.11**.

### 1. Create and activate environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

For macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Train the baseline classifier

```powershell
$env:PYTHONPATH="src"
python scripts/train_baseline_demo.py
```

Expected outputs:

```text
models/baseline_tfidf_logreg.joblib
reports/baseline_metrics.json
```

### 4. Build the local RAG policy index

```powershell
$env:PYTHONPATH="src"
python -m complaint_ai.rag.build_index --policy_dir knowledge_base/policies --index_path models/policy_faiss.index --metadata_path models/policy_metadata.json --backend tfidf
```

### 5. Run the Streamlit app

```powershell
$env:PYTHONPATH="src"
streamlit run app/streamlit_app.py
```

Open:

```text
http://localhost:8501
```

### 6. Run the FastAPI backend

Open a second terminal:

```powershell
$env:PYTHONPATH="src"
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

Open:

```text
http://localhost:8000/docs
```

### 7. Run tests

```powershell
python -m pytest -q
```

Expected result:

```text
3 passed
```

Detailed setup instructions are available in the `docs/` folder.

---

## Detailed Documentation

Additional documentation is available in the `docs/` folder:

- `docs/notebook_workflow.md`
- `docs/environment_strategy.md`
- `docs/api_usage.md`
- `docs/powerbi_export_guide.md`
- `docs/deployment_guide.md`
- `docs/model_card.md`

---

## Tools & Skills Demonstrated

| Area | Tools / Methods | Skills Demonstrated |
|---|---|---|
| Data analysis | Python, pandas, NumPy | Data cleaning, data profiling, feature preparation, business-focused analysis |
| NLP preprocessing | Text cleaning, token analysis, label normalization | Preparing unstructured complaint narratives for modelling |
| Machine learning | scikit-learn, TF-IDF, Logistic Regression, Linear SVC | Baseline modelling, text classification, model comparison, champion selection |
| Deep learning | TensorFlow LSTM/Attention, PyTorch Transformers, DistilBERT | Sequence modelling, transformer experimentation, champion/challenger evaluation |
| Model evaluation | Accuracy, macro F1, weighted F1, class-level review | Evaluating model performance beyond accuracy and handling class imbalance |
| RAG / GenAI workflow | Policy retrieval, Azure OpenAI-ready response drafting | Retrieval-augmented response support, analyst-review drafting, governed AI workflow |
| API development | FastAPI, REST endpoints, JSON prediction responses | Serving complaint predictions, priority scores, RAG results, and draft responses |
| App development | Streamlit | Building an interactive analyst-facing complaint intelligence app |
| BI and reporting | Power BI-ready CSV exports, KPI tables, dashboard design | Preparing structured reporting outputs for operational risk and management monitoring |
| Governance | Model card, data dictionary, human-review flags, audit outputs | Responsible AI positioning, model-risk awareness, documentation, and controls |
| Deployment readiness | Docker, environment files, configuration management | Packaging the project for repeatable local and containerized execution |
| Testing and version control | pytest, Git, GitHub | Test validation, professional repository structure, reproducible documentation |
| Business communication | Executive summaries, screenshots, README documentation | Translating technical outputs into finance, risk, and operations insights |

---

## Governance and Risk Controls

This project includes governance controls that are important in financial-services analytics:

- Complaint ID is treated as the unique complaint key.
- Text preprocessing removes common redaction patterns.
- Product labels are standardized before modeling.
- Response and timeliness fields are treated as operational outcomes, not leakage-prone predictors for initial category classification.
- Low-confidence predictions can trigger human review.
- High-risk complaint keywords increase escalation priority.
- Response generation is positioned as analyst-review support, not automated customer communication.
- Retrieved policy guidance is displayed to support explainability.
- API keys are loaded from environment variables, not hardcoded.
- Model metrics and test results are documented.
- Power BI includes a data quality and governance page.

---

## Future Enhancements

- Add MLflow experiment tracking and model registry workflow
- Add SQL views for complaint analytics and BI consumption
- Add model drift, confidence, and RAG retrieval monitoring
- Add Azure App Service or Azure Container Apps deployment
- Add stronger PII redaction, audit logging, and review-queue workflow

---

## Limitations

This is a portfolio project and should not be used as a production complaint-handling system without additional validation.

Known limitations:

- The local app demo uses a lightweight model artifact for speed.
- Full production use would require more extensive class-level validation and model monitoring.
- Policy documents are simplified for demonstration.
- Generated responses require human approval.
- Production deployment would need PII redaction, audit logging, access control, model monitoring, and compliance review.

---

## Project Status

Validated locally:

- Streamlit app and FastAPI backend run successfully
- Baseline classifier trains and saves metrics
- RAG policy retrieval works with TF-IDF backend
- Power BI export tables are generated
- Tests pass with `pytest`

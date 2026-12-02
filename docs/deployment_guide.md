# Deployment Guide: Financial Complaint Intelligence Project

## Purpose

This guide explains how to run, test and deploy the project: the Streamlit app, the FastAPI service, Docker, and the Power BI exports.

---

## Deployment Options

| Option | Purpose |
|---|---|
| Local Streamlit app | Analyze one complaint at a time |
| FastAPI backend | Integration and Swagger testing |
| Docker | Reproducible containerized run of the app |
| Azure App Service / Container Apps | Possible cloud hosting (not set up in this repo) |
| Power BI exports | Reporting tables for Power BI Desktop |

---

## Prerequisites

Recommended local setup:

- Python 3.10 or 3.11
- Git
- VS Code
- PowerShell on Windows
- Docker Desktop, optional
- Power BI Desktop, optional
- Azure subscription, optional

---

## Local Setup — Windows PowerShell

### 1. Clone or open the project

```powershell
git clone https://github.com/namarshi-data/financial-complaint-analytics-nlp-agent.git
cd financial-complaint-analytics-nlp-agent
```

### 2. Create virtual environment

```powershell
python -m venv .venv
```

### 3. Activate virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

The terminal should show:

```text
(.venv) PS ...
```

If Conda is active, deactivate it first:

```powershell
conda deactivate
```

### 4. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## Local Setup — Mac / Linux

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## Classifier

The full-data classifier (`models/baseline_tfidf_logreg.joblib`, trained in notebook 03 on 643,191 complaints) is committed, so the app and API work without training.

To train a small demo model on the 1,000-complaint sample instead:

```powershell
$env:PYTHONPATH="src"
python scripts/train_baseline_demo.py
```

This writes `models/baseline_tfidf_logreg_sample.joblib` and `reports/baseline_metrics_sample.json`, and never overwrites the full-data model.

---

## Build RAG Policy Index

Recommended local command:

```powershell
$env:PYTHONPATH="src"
python -m complaint_ai.rag.build_index --policy_dir knowledge_base/policies --index_path models/policy_faiss.index --metadata_path models/policy_metadata.json --backend tfidf
```

Expected outputs:

```text
models/policy_faiss.index
models/policy_metadata.json
```

### Why TF-IDF backend is recommended locally

The TF-IDF retrieval backend is lightweight and avoids Windows PyTorch DLL issues. The project can still be extended to SentenceTransformer + FAISS retrieval for a more advanced environment.

---

## Run Streamlit App

```powershell
$env:PYTHONPATH="src"
streamlit run app/streamlit_app.py
```

Open:

```text
http://localhost:8501
```

Use this sample complaint:

```text
There are unauthorized transactions on my bank account. I did not make these purchases and I am worried someone has access to my account.
```

Expected app output:

- predicted complaint category
- confidence score
- priority score
- retrieved policy guidance
- draft response for analyst review

---

## Run FastAPI Backend

```powershell
$env:PYTHONPATH="src"
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

Open:

```text
http://localhost:8000/docs
```

### Test `/health`

Expected response:

```json
{
  "status": "ok",
  "rag_index_available": true
}
```

### Test `/predict`

Example request:

```json
{
  "text": "I was charged twice on my credit card payment and customer service has not resolved the issue. I have called multiple times and need this fixed urgently.",
  "generate_reply": true
}
```

Expected response fields:

- `prediction`
- `priority`
- `rag`
- `draft_response_preview`
- `draft_response`

---

## Run Tests

```powershell
python -m pytest -q
```

Expected result: all tests pass (3 tests at present).

---

## Export Power BI Tables

Two exports exist:

- **Notebook 07** builds the full star schema from all 2,326,246 complaints in `data/raw/complaints.csv` (fact table, six dimensions, KPI and monitoring tables).
- **`scripts/export_powerbi_tables.py`** writes three lighter tables from complaints that have a narrative. It uses the 1,000-complaint sample by default; pass `--input data/raw/complaints.csv` for the full extract.

```powershell
$env:PYTHONPATH="src"
python scripts/export_powerbi_tables.py
```

Expected folder:

```text
data/processed/powerbi/
```

Expected files:

```text
fact_complaints.csv
monthly_category_kpis.csv
company_category_summary.csv
```

These files can be imported into Power BI Desktop.

---

## Docker Deployment

### Build Docker image

```bash
docker build -t financial-complaint-nlp-agent .
```

### Run Docker container

```bash
docker run -p 8501:8501 financial-complaint-nlp-agent
```

Open:

```text
http://localhost:8501
```

### Docker Compose

```bash
docker compose up --build
```

---

## Azure Deployment Options

| Azure Service | Suggested Use |
|---|---|
| Azure App Service | Host Streamlit app for demo |
| Azure Container Apps | Deploy Dockerized app/API |
| Azure Machine Learning | Register and serve model artifacts |
| Azure Blob Storage | Store raw data, processed data, and model artifacts |
| Azure Key Vault | Store Azure OpenAI keys and secrets |
| Azure Application Insights | Monitor app performance and failures |
| Azure DevOps / GitHub Actions | CI/CD pipeline |

---

## Azure OpenAI Configuration

Create a `.env` file from `.env.example`.

```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-key
AZURE_OPENAI_DEPLOYMENT=your-deployment-name
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

Do not commit `.env` to GitHub.

---

## Production Hardening Checklist

| Area | Checklist |
|---|---|
| Secrets | Store API keys in Azure Key Vault, not source code |
| PII protection | Add redaction before LLM or external API calls |
| Authentication | Add API authentication before public deployment |
| Model governance | Version model files, datasets, metrics, and training code |
| RAG governance | Version policy documents and retrieval index |
| Monitoring | Track prediction confidence, errors, latency, and drift |
| Logging | Log complaint ID, model version, policy version, and final action |
| Human review | Require analyst approval before customer-facing response |
| Testing | Add endpoint, integration, and regression tests |
| CI/CD | Add GitHub Actions to run tests on every commit |
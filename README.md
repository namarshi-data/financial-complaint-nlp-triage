# Financial Complaint Analytics NLP Agent

![Python](https://img.shields.io/badge/Python-3.10%2F3.11-blue)
![FastAPI](https://img.shields.io/badge/API-FastAPI-green)
![Streamlit](https://img.shields.io/badge/App-Streamlit-red)
![Power%20BI](https://img.shields.io/badge/BI-Power%20BI-yellow)
![NLP](https://img.shields.io/badge/NLP-Complaint%20Classification-purple)
![RAG](https://img.shields.io/badge/RAG-Policy%20Retrieval-orange)
![Status](https://img.shields.io/badge/Status-Portfolio%20Ready-brightgreen)

## 30-Second Summary

This project is an end-to-end **financial complaint analytics and NLP platform** that converts unstructured customer complaint narratives into structured business intelligence.

It classifies complaint categories, scores escalation risk, retrieves complaint-handling policy guidance, drafts analyst-reviewable responses, exposes the workflow through **FastAPI** and **Streamlit**, and prepares **Power BI-ready reporting tables** for operational risk monitoring.

The project is designed for Canadian finance, banking, risk, BI, data analyst, analytics engineering, and junior data science roles where employers commonly expect **Python, SQL/BI thinking, Power BI, model evaluation, cloud/API awareness, governance, and business communication**.

---

## Why This Project Exists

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

This repository is intentionally positioned for roles such as:

- Data Analyst — Banking / Financial Services
- Business Intelligence Analyst
- Risk Analyst
- Fraud Analytics Analyst
- Reporting Analyst
- Customer Experience Analytics Analyst
- Compliance Analytics Analyst
- Analytics Engineer
- Junior Data Scientist / NLP Analyst

| Canadian finance job signal | Project evidence |
|---|---|
| Python analytics | Data cleaning, NLP preprocessing, model training, scoring pipeline, API service |
| SQL / BI-ready thinking | Fact-style exports, KPI tables, star-schema-oriented Power BI handoff |
| Power BI / reporting | 7-page dashboard design with executive, risk, company, category, data-quality, and AI-driver pages |
| Risk analytics | Priority scoring, high-risk keyword logic, late-response monitoring, human-review flags |
| Machine learning | TF-IDF baseline, Linear SVC champion, LSTM + Attention, DistilBERT challenger experiments |
| NLP / text analytics | Complaint narrative cleaning, token-length analysis, class imbalance treatment, transformer fine-tuning |
| RAG / GenAI | Policy retrieval and analyst-review response drafting |
| API / deployment | FastAPI, Streamlit, Docker-ready structure |
| Governance | Model card, data dictionary, audit outputs, human-review positioning, environment separation |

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
| Complaint classification | Predicts complaint category from customer narrative text |
| Priority scoring | Scores operational risk using category, model confidence, and high-risk language |
| Human review flag | Flags low-confidence or high-risk complaints for analyst escalation |
| RAG policy retrieval | Retrieves relevant complaint-handling guidance from local policy documents |
| Draft response generation | Produces an internal analyst-review response draft with policy context |
| Streamlit UI | Provides an interactive front-end for portfolio demos and screenshots |
| FastAPI backend | Exposes prediction, priority, RAG, and response outputs through an API |
| Power BI exports | Generates structured CSV outputs for dashboarding |
| Model evaluation | Tracks accuracy, macro F1, weighted F1, and class-level performance |
| Governance documentation | Includes model card, deployment guide, data dictionary, and test coverage |

---

## Demo Screenshots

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

## Power BI Complaint Analytics Dashboard

The project includes a Power BI dashboard designed for finance, risk, operations, and customer-experience stakeholders.

### Executive Overview

Tracks total complaints, timely response rate, late responses, high-risk complaints, monthly trend, top categories, response outcomes, and company volume.

![Power BI Executive Overview](docs/screenshots/12_powerbi_executive_overview.png)

### Risk and Timeliness Monitoring

Monitors late-response count, late-response rate, complex complaints, operational risk score, response timeliness against target, and company risk hotspots.

![Power BI Risk and Timeliness](docs/screenshots/13_powerbi_risk_timeliness.png)

### Company Benchmarking

Compares companies by complaint volume, category concentration, and company-category mix.

![Power BI Company Benchmarking](docs/screenshots/14_powerbi_company_benchmarking.png)

### Data Quality and Governance

Documents complaint ID uniqueness, missing-state handling, date coverage, submission-channel variation, and source-table governance checks.

![Power BI Data Quality Governance](docs/screenshots/16_powerbi_data_quality_governance.png)

### AI-Assisted High-Risk Complaint Drivers

Highlights factors associated with high-risk complaints, including complex narratives, mortgage-related issues, and struggling-to-pay themes.

![Power BI AI Insights](docs/screenshots/17_powerbi_ai_insights.png)

---

## Dashboard Highlights

The reporting sample used for the Power BI dashboard shows:

| KPI | Value |
|---|---:|
| Total complaints | 996 |
| Timely response rate | 97.9% |
| Late response complaints | 21 |
| Late response rate | 2.1% |
| High-risk complaints | 267 |
| High-risk rate | 26.8% |
| Complex complaints | 254 |
| Complex narrative rate | 25.5% |
| Top 10 company concentration rate | 55.1% |
| Companies monitored | 245 |
| Date range | Mar 2015 - Sep 2021 |
| Web submission rate | 100.0% |
| Missing state rate | 0.7% |

Business interpretation:

- Credit reporting is the largest complaint driver in the dashboard sample.
- Timeliness is strong overall, but late responses, complex narratives, and company concentration remain operational risk indicators.
- High-risk complaints are concentrated in categories such as credit reporting, debt collection, mortgage, credit card/prepaid card, and bank account issues.
- Data-quality and governance checks are included so the dashboard is auditable, not only visual.

---

## Data Source and Scope

The project uses a public financial complaint-style dataset with fields such as:

- Date received
- Product
- Issue
- Consumer complaint narrative
- Company
- State
- Submitted via
- Company response to consumer
- Timely response flag
- Complaint ID

A sampled dataset is included for local demo purposes. The full raw dataset should not be committed to GitHub because of size and reproducibility concerns.

### Source Data Profile Used During Project Preparation

| Metric | Value |
|---|---:|
| Total rows | 2,326,246 |
| Rows with complaint narrative | 809,343 |
| Narrative coverage | 34.79% |
| Date range | 2011-12-01 to 2021-11-02 |
| Mean words in sampled narratives | 229.8 |

Primary modeling target: `Product`  
Secondary analytical dimensions: `Issue`, `Company`, `State`, `Submitted via`, `Company response to consumer`, `Timely response?`

---

## Notebook Workflow

The project includes recruiter-ready notebooks that show the full analytics and modeling workflow.

| Notebook | Purpose | Recruiter signal |
|---|---|---|
| `01_data_understanding.ipynb` | Schema, missing values, narrative coverage, product/issue distribution | Data profiling and issue treatment |
| `02_text_preprocessing.ipynb` | Text cleaning, label normalization, train/test split design | NLP preprocessing and leakage control |
| `03_baseline_models.ipynb` | TF-IDF, Logistic Regression, Naive Bayes, Linear SVC | Baseline modeling and metric judgment |
| `04_lstm_attention.ipynb` | RNN/LSTM/Attention experiments | Deep learning and TensorFlow GPU workflow |
| `05_transformer_models.ipynb` | DistilBERT/BERT/RoBERTa challenger experiments | PyTorch GPU, transformer fine-tuning, champion/challenger evaluation |
| `06_rag_agent_demo.ipynb` | Policy retrieval, response drafting, audit outputs | RAG and governed AI workflow |
| `07_powerbi_export_tables.ipynb` | Power BI fact, dimension, KPI, and monitoring tables | BI engineering and dashboard readiness |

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

## Repository Structure

```text
financial-complaint-analytics-nlp-agent/
│
├── api/                         # FastAPI backend
├── app/                         # Streamlit app
├── assets/                      # Architecture notes and diagrams
├── configs/                     # YAML configuration
├── data/                        # Sample and processed data
├── docs/                        # Documentation and screenshots
├── knowledge_base/              # RAG policy documents
├── models/                      # Generated model and retrieval artifacts
├── notebooks/                   # Professional workflow notebooks
├── reports/                     # Metrics and data profile outputs
├── scripts/                     # Training and export scripts
├── src/complaint_ai/            # Source package
├── tests/                       # pytest validation tests
├── Dockerfile
├── docker-compose.yml
├── Makefile
├── requirements.txt
├── requirements-ml.txt
├── requirements-rag-advanced.txt
├── requirements-tf210-gpu.txt
├── requirements-transformers-gpu.txt
└── README.md
```

---

## Environment Strategy

The project uses separate dependency files to avoid conflicts between the stable app/API environment, TensorFlow GPU, PyTorch transformer GPU, and optional semantic RAG dependencies.

| File | Purpose |
|---|---|
| `requirements.txt` | Main app/API environment: Streamlit, FastAPI, baseline ML, TF-IDF RAG, Power BI exports |
| `requirements-ml.txt` | Optional notebook analysis utilities that are safe for the main environment |
| `requirements-rag-advanced.txt` | Optional SentenceTransformer + FAISS semantic retrieval environment |
| `requirements-tf210-gpu.txt` | Optional native Windows Python 3.10 + TensorFlow 2.10.1 GPU environment for LSTM/Attention |
| `requirements-transformers-gpu.txt` | Optional PyTorch CUDA environment for DistilBERT/BERT/RoBERTa fine-tuning |

Recommended environments:

```text
.venv                     → Streamlit, FastAPI, baseline ML, TF-IDF RAG, Power BI exports
.venv-tf210-gpu           → Notebook 04: TensorFlow LSTM/Attention GPU experiments
.venv-transformers-gpu    → Notebook 05: PyTorch transformer GPU experiments
```

---

## Quick Start - Windows PowerShell

Recommended for the main app/API demo: Python 3.10 or 3.11.

### 1. Create and activate environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If Conda base is active, deactivate it first:

```powershell
conda deactivate
conda config --set auto_activate_base false
```

### 2. Install main dependencies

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

Use the TF-IDF backend on Windows for the most reliable local demo.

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

![Tests Passing](docs/screenshots/11_tests_passing.png)

---

## Optional: Native Windows TensorFlow GPU Environment

Use this environment for `04_lstm_attention.ipynb`.

```powershell
py -3.10 -m venv .venv-tf210-gpu
.venv-tf210-gpu\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements-tf210-gpu.txt
python -c "import tensorflow as tf; print(tf.__version__); print(tf.config.list_physical_devices('GPU'))"
python -m ipykernel install --user --name finance-nlp-tf210-gpu --display-name "Python 3.10 TensorFlow GPU"
```

Expected GPU check:

```text
2.10.1
[PhysicalDevice(name='/physical_device:GPU:0', device_type='GPU')]
```

---

## Optional: PyTorch Transformer GPU Environment

Use this environment for `05_transformer_models.ipynb`.

```powershell
py -3.10 -m venv .venv-transformers-gpu
.venv-transformers-gpu\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements-transformers-gpu.txt
python -c "import torch; print(torch.__version__); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'No GPU')"
python -m ipykernel install --user --name finance-nlp-transformers-gpu --display-name "Python 3.10 PyTorch Transformers GPU"
```

Expected GPU check:

```text
True
NVIDIA GeForce RTX 2070
```

---

## Quick Start - macOS / Linux

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
PYTHONPATH=src python scripts/train_baseline_demo.py
PYTHONPATH=src python -m complaint_ai.rag.build_index --policy_dir knowledge_base/policies --index_path models/policy_faiss.index --metadata_path models/policy_metadata.json --backend tfidf
PYTHONPATH=src streamlit run app/streamlit_app.py
```

---

## FastAPI Example

Run the API:

```powershell
$env:PYTHONPATH="src"
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

Example request body for `/predict`:

```json
{
  "text": "There are unauthorized transactions on my bank account. I did not make these purchases and I am worried someone has access to my account.",
  "generate_reply": true
}
```

The API returns:

- complaint category prediction
- top prediction probabilities
- priority score and escalation reasons
- RAG policy retrieval results
- clean one-line draft response preview
- full analyst-review draft response

---

## Power BI Export

Generate Power BI-ready tables:

```powershell
$env:PYTHONPATH="src"
python scripts/export_powerbi_tables.py
```

Expected outputs:

```text
data/processed/powerbi/fact_complaints.csv
data/processed/powerbi/monthly_category_kpis.csv
data/processed/powerbi/company_category_summary.csv
```

Suggested Power BI pages:

1. Executive Overview
2. Risk and Timeliness Monitoring
3. Company Benchmarking
4. Company Detail Drill-through
5. Category and Issue Deep Dive
6. Data Quality and Governance
7. AI Insights: High-Risk Complaint Drivers

---

## Azure OpenAI Configuration

The project runs without Azure OpenAI by using a local template response. To enable Azure OpenAI response drafting, create a `.env` file from `.env.example`.

```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-key
AZURE_OPENAI_DEPLOYMENT=your-deployment-name
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

Do not commit `.env` or real API keys to GitHub.

---

## Docker Usage

Build the Docker image:

```bash
docker build -t financial-complaint-nlp-agent .
```

Run the app:

```bash
docker run -p 8501:8501 financial-complaint-nlp-agent
```

Or use Docker Compose:

```bash
docker compose up --build
```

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

## Limitations

This is a portfolio project and should not be used as a production complaint-handling system without additional validation.

Known limitations:

- The local app demo uses a lightweight model artifact for speed.
- Full production use would require more extensive class-level validation and model monitoring.
- Policy documents are simplified for demonstration.
- Generated responses require human approval.
- Production deployment would need PII redaction, audit logging, access control, model monitoring, and compliance review.

---

## Future Enhancements

Planned improvements:

- Add MLflow experiment tracking.
- Expand high-risk class confusion-matrix review.
- Add model drift and confidence monitoring dashboards.
- Add SQL views for complaint analytics and BI consumption.
- Add Azure App Service or Azure Container Apps deployment.
- Add a review queue for high-risk and low-confidence complaints.
- Add stronger PII redaction before LLM calls.
- Add unit tests for API and RAG retrieval.
- Add monitoring for RAG retrieval quality and response generation outcomes.

---

## Skills Demonstrated

Python, pandas, scikit-learn, NLP preprocessing, text classification, model evaluation, class imbalance treatment, TensorFlow LSTM/Attention, PyTorch Transformers, RAG-style retrieval, Azure OpenAI-ready response generation, FastAPI, Streamlit, Power BI analytics design, data quality checks, model governance, API design, Docker, pytest, Git/GitHub documentation, and business communication.

---

## Project Status

Validated outputs:

- Streamlit app runs locally
- FastAPI backend runs locally
- Baseline model trains successfully
- RAG policy retrieval works with TF-IDF backend
- LSTM + Attention experiment ran in TensorFlow GPU environment
- DistilBERT transformer experiment ran in PyTorch GPU environment
- Power BI dashboard exported to PDF
- Baseline metrics saved in `reports/baseline_metrics.json`
- Tests pass with `pytest`

---

## Author

Namarshi Palit  
Finance Analytics | Data Analytics | BI | NLP | Python | Power BI
# Financial Complaint NLP Agent: Classification, Triage and Analyst-Review Drafts

**Reads a customer complaint, routes it to a product category, scores it for escalation, retrieves the relevant complaint-handling policy and drafts a reply for an analyst to approve. Trained and tested on 803,989 CFPB complaint narratives, served through a Streamlit app and a FastAPI endpoint.**

![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-TF--IDF%20%7C%20Linear%20SVC-F7931E?logo=scikitlearn&logoColor=white)
![Transformers](https://img.shields.io/badge/Hugging%20Face-DistilBERT-FFD21E?logo=huggingface&logoColor=black)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/App-Streamlit-FF4B4B?logo=streamlit&logoColor=white)

[API usage](docs/api_usage.md) · [Model card](docs/model_card.md) · [Architecture](docs/architecture.md) · [Power BI export guide](docs/powerbi_export_guide.md)

![Streamlit app: classification, priority, retrieved policy and draft reply](docs/screenshots/04_ai_resolution_response.png)

---

## At a glance

| | |
|---|---|
| **Business problem** | Complaint teams receive long free-text narratives that must be routed to the right product team, prioritized and answered consistently. |
| **What I built** | Text cleaning and label standardization; six classifiers compared, from TF-IDF baselines to an LSTM with attention and DistilBERT; a rule-based priority score with human-review flags; policy retrieval; an analyst-review reply draft; a Streamlit app, a FastAPI endpoint and Power BI-ready exports. |
| **Data** | The CFPB Consumer Complaint Database: 2,326,246 complaints from December 2011 to November 2021, of which 803,989 had a usable narrative for modelling (80/20 train/test split). U.S. data, used to show complaint analytics that carry over to Canadian financial services. |
| **Result** | TF-IDF with a linear SVC routes 83.5% of 160,798 held-out complaints to the right category (weighted F1 0.838). The app serves TF-IDF with logistic regression (80.9%), because it returns the confidence score the human-review rule needs. |
| **Tools** | Python, pandas, scikit-learn, TensorFlow/Keras, PyTorch with Hugging Face Transformers, FastAPI, Streamlit, Docker, pytest, GitHub Actions |

---

## What the analysis shows

| Finding | What it means |
|---|---|
| **Low macro F1 comes mostly from retired labels, not the model.** Six of the 15 labels are product names the CFPB stopped using in 2017, such as `money_transfers` beside `money_transfer` and `payday_loan` beside `payday_loan_title_loan_or_personal_loan`. They cover 1.8% of test complaints and average an F1 of 0.24; the other nine labels average 0.75. | Mapping the retired names onto current categories is the cheapest improvement available, ahead of any model change. The headline macro F1 of 0.546 says more about label design than model quality. |
| **DistilBERT's higher macro F1 isn't a like-for-like result.** It scored 0.679 on a balanced test set of 1,915 complaints (143 per class), while the SVC scored 0.546 on 160,798 complaints in their natural mix. On recall, which doesn't depend on the test mix, DistilBERT is lower on all five largest categories (89% of volume), for example 78% vs 87% on credit reporting. Its gains come mainly from the retired labels. | The SVC stays champion. DistilBERT can be considered for promotion only after it is scored on the same 160,798-complaint test set. |
| **The best model isn't the one the app serves.** The linear SVC leads on accuracy (83.5% vs 80.9%), but its macro F1 is only 0.001 higher than logistic regression's, and it doesn't output probabilities. | The app and API serve logistic regression, because the human-review rule sends anything below 0.45 confidence to an analyst. That trades 2.6 points of accuracy for a usable confidence signal. Calibrating the SVC would remove the trade. |
| **The priority score hasn't yet been tied to an outcome.** Applied to the 1,000-complaint sample, the keyword and category rules flag 36% of complaints for human review. Complaints rated Critical ended in monetary or non-monetary relief no more often (15%) than those rated Low (17%). | The rules are transparent but untested. Before any use, they need checking against an outcome such as relief, disputes or escalations, and the 36% review load needs checking against team capacity. |
| **Only 35% of complaints carry a narrative.** 803,989 of 2,326,246 complaints have usable text. The rest can feed volume and timeliness reporting but not the classifier. | The project keeps two populations: the classifier covers complaints with narratives, while notebook 07's Power BI exports keep all 2.33M complaints so volume KPIs aren't understated. |

---

## Model results

| Model | Trained on | Tested on | Accuracy | Macro F1 | Weighted F1 | Role |
|---|---|---|---:|---:|---:|---|
| **TF-IDF + linear SVC** | 643,191 complaints | 160,798 (natural mix) | **0.835** | **0.546** | **0.838** | Champion |
| TF-IDF + logistic regression | 643,191 | 160,798 | 0.809 | 0.545 | 0.820 | Served by the app and API |
| TF-IDF + naive Bayes | 643,191 | 160,798 | 0.808 | 0.421 | 0.799 | Baseline |
| LSTM + attention | 643,178 | 160,795 | 0.780 | 0.544 | 0.801 | Benchmark, not promoted |
| DistilBERT, 384 tokens, class-weighted | 7,659 (balanced sample) | 1,915 (balanced) | 0.698 | 0.679 | 0.690 | Challenger, not yet comparable |
| DistilBERT, first run, 256 tokens | 2,396 (balanced sample) | 600 (balanced) | 0.525 | 0.484 | 0.484 | First benchmark |

- **Why sequence length mattered:** 31% of narratives exceeded DistilBERT's 256-token limit in the first run (95th percentile: 688 tokens), which led to the 384-token second run.
- **Promotion rule:** a challenger replaces the champion only after a class-level confusion-matrix review, a check of recall on high-risk categories, a latency test and governance sign-off. See the [promotion review](reports/transformer_promotion_review.csv) and [model risk register](reports/transformer_model_risk_register.csv).

---

## How it works

```mermaid
flowchart LR
    A["Complaint<br/>text"] --> B["Clean text,<br/>standardize labels"]
    B --> C["Classify<br/>(TF-IDF + LR)"]
    C --> D["Priority rules<br/>and review flag"]
    D --> E["Retrieve<br/>policy guidance"]
    E --> F["Draft reply for<br/>analyst review"]
    F --> G["Streamlit app /<br/>FastAPI /predict"]
```

**Priority scoring.** Every score starts at 20 points and is capped at 100. The rules are kept simple so each score can be explained line by line.

| Signal | Points |
|---|---:|
| Critical keyword (fraud, identity theft, unauthorized, foreclosure, lawsuit and others) | +35 |
| High-risk keyword (credit score, harassment, late fee, chargeback and others) | +20 |
| Regulatory-sensitive category (mortgage, debt collection, credit reporting) | +10 |
| Model confidence below 0.45 | +15 |
| Narrative longer than 250 words | +5 |

A score of 75 or more is Critical, 55 or more is High and 35 or more is Medium. High and Critical cases, and any prediction below 0.45 confidence, are flagged for human review.

**Policy retrieval.** The retriever searches five simplified complaint-handling policies written for this demo (credit reporting, debt collection, mortgage servicing, fraud and identity theft, triage), split into paragraphs. It uses a TF-IDF index by default, or sentence-transformer embeddings with FAISS when those are installed.

**Reply drafting.** By default the draft comes from a template that combines the category, priority and retrieved guidance. If Azure OpenAI credentials are set in `.env`, an LLM writes the draft under a system prompt that forbids promising refunds, credit-report corrections or legal outcomes. Every draft is labelled for analyst review and is never sent automatically.

![FastAPI /predict response](docs/screenshots/06_fastapi_prediction_response.png)

More screenshots: [classification result](docs/screenshots/02_complaint_classification_result.png) · [policy retrieval](docs/screenshots/03_rag_policy_retrieval.png) · [Swagger docs](docs/screenshots/05_fastapi_swagger_docs.png) · [tests passing](docs/screenshots/11_tests_passing.png)

---

## Power BI exports

Notebook 07 builds a star schema from all 2,326,246 complaints:

- a 29-column fact table
- date, category, company (6,193), state, response and channel dimensions
- monthly KPI tables, and data-quality and model/RAG monitoring tables

`scripts/export_powerbi_tables.py` is a lighter export: three tables built from complaints that have a narrative, using the 1,000-complaint sample by default. Those three tables (996 complaints after the 40-character text filter) feed the finished report in [financial-complaint-risk-monitoring-powerbi](https://github.com/namarshi-data/financial-complaint-risk-monitoring-powerbi).

The [dashboard spec](docs/powerbi_dashboard_spec.md) and [DAX measures](docs/powerbi_dax_measures.md) define the report pages.

---

## Controls

- **No outcome leakage:** company response, timeliness and dispute fields are outcomes. They are excluded from classification features and kept for reporting.
- **Redaction:** the CFPB's `XXXX` masking and bracketed amounts are stripped during cleaning, and a unit test covers it.
- **Human in the loop:** drafts are never sent automatically, and low-confidence or High/Critical cases are routed to an analyst.
- **Secrets:** Azure credentials load from `.env`, never from code, and `.env.example` shows the expected keys.
- **Testing:** unit tests cover text cleaning, label mapping and priority scoring, and GitHub Actions runs them on every push.

---

## Quick start

Requires Python 3.10 or 3.11. The trained classifier (`models/baseline_tfidf_logreg.joblib`) and the policy index are committed, so the demo runs without retraining.

```bash
git clone https://github.com/namarshi-data/financial-complaint-analytics-nlp-agent.git
cd financial-complaint-analytics-nlp-agent
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

```bash
make app      # Streamlit at http://localhost:8501
make api      # FastAPI docs at http://localhost:8000/docs (second terminal)
make test
```

On Windows without `make`, run `$env:PYTHONPATH="src"` first, then:

```powershell
streamlit run app/streamlit_app.py
uvicorn api.main:app --port 8000
python -m pytest -q
```

**Docker:** copy `.env.example` to `.env`, then run `docker compose up --build`. The app opens on port 8501.

**Full retraining:** download the complaints CSV from the [CFPB Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/) to `data/raw/complaints.csv` and run notebooks 01 to 07 in order. The LSTM and DistilBERT notebooks use the GPU requirement files.

---

## Repository structure

```text
├── app/                  Streamlit analyst app
├── api/                  FastAPI service (/health, /predict)
├── src/complaint_ai/     cleaning, models, priority rules, retrieval, reply drafting
├── notebooks/            01–07: data understanding to Power BI exports
├── knowledge_base/       demo complaint-handling policies
├── models/               committed classifier and policy index
├── reports/              metrics, model comparison, risk register, audits
├── docs/                 API, architecture, model card, Power BI spec, deployment
└── tests/                unit tests
```

---

## Next steps

1. Map the six retired CFPB labels onto current categories and retrain.
2. Score DistilBERT on the full 160,798-complaint test set before any promotion decision.
3. Calibrate the linear SVC so the app can serve the champion with confidence scores.
4. Test the priority rules against an outcome and tune them to the review team's capacity.

---

## Scope and limitations

- The data is U.S. CFPB complaints, so the categories follow U.S. product names.
- The policy documents are simplified demo policies, not a real institution's procedures.
- The priority rules are keyword-based and not yet validated against outcomes.
- DistilBERT results come from small balanced samples and aren't comparable with the full-data models.
- Production use would need PII handling beyond the CFPB's redaction, audit logging, access control, monitoring and compliance review.

---

## About the author

**Namarshi Palit**, Data Analyst in Toronto, focused on banking analytics, BI reporting, data quality and reconciliation.

[GitHub](https://github.com/namarshi-data) · [LinkedIn](https://www.linkedin.com/in/namarshi-palit-1a9534186) · [Email](mailto:namarshi.palit.official@gmail.com)

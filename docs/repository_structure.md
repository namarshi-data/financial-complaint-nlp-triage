# Repository Structure

```text
financial-complaint-analytics-nlp-agent/
├── .github/workflows/ci.yml      Compiles the code and runs the tests on every push to main
├── api/main.py                   FastAPI service: GET /health, POST /predict
├── app/streamlit_app.py          Analyst app for one complaint at a time
├── assets/                       Architecture diagram (Mermaid)
├── configs/config.yaml           Reference settings
├── data/
│   ├── raw/                      CFPB extract goes here (not committed)
│   ├── sample/                   complaints_sample_1000.csv, the first 1,000 narratives in the extract
│   └── processed/powerbi/        Power BI exports (generated, not committed)
├── docs/                         Architecture, model card, API, deployment, data dictionary, Power BI, setup guides
├── knowledge_base/policies/      Five demo complaint-handling policies used for retrieval
├── models/
│   ├── baseline_tfidf_logreg.joblib   Full-data classifier served by the app and API
│   ├── policy_faiss.index             TF-IDF retrieval index
│   └── policy_metadata.json           Index metadata and policy text chunks
├── notebooks/                    01–07: data understanding to Power BI exports
├── reports/                      Metrics, model comparison, risk register, audits
├── scripts/                      Sample creation, demo training, Power BI export
├── src/complaint_ai/             Cleaning, models, priority rules, retrieval, reply drafting
├── tests/                        Unit tests
├── Dockerfile, docker-compose.yml
├── Makefile
└── requirements*.txt             Main app environment plus optional ML, RAG and GPU environments
```

Raw data, processed exports, secrets and sample-only model files are excluded by `.gitignore`.

# Repository Structure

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

## Folder Purpose

| Folder | Purpose |
|---|---|
| `api/` | FastAPI application and endpoints |
| `app/` | Streamlit analyst-facing application |
| `configs/` | Configuration files for model and app settings |
| `data/` | Sample data and generated processed outputs |
| `docs/` | Project documentation and screenshots |
| `knowledge_base/` | Local complaint-handling policy documents for RAG |
| `models/` | Local generated model and retrieval artifacts |
| `notebooks/` | Step-by-step analytics, modelling, RAG, and BI export notebooks |
| `reports/` | Metrics, profiles, and analysis outputs |
| `scripts/` | Repeatable command-line workflows |
| `src/complaint_ai/` | Reusable source package |
| `tests/` | pytest validation tests |

## Data and Artifact Notes

Large raw files, generated model binaries, processed outputs, and secrets should not be committed to GitHub unless they are intentionally small, sanitized demo artifacts.

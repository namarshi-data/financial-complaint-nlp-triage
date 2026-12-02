# Environment Strategy

This project uses separate dependency files to avoid conflicts between the main app/API environment, TensorFlow GPU experiments, PyTorch transformer experiments, and optional advanced RAG dependencies.

## Main Environment

Use this environment for the app, API, baseline models, TF-IDF retrieval, Power BI exports and tests:

- Streamlit app
- FastAPI backend
- TF-IDF baseline classifier
- Local TF-IDF policy retrieval
- Power BI export scripts
- pytest validation tests

Recommended Python version:

```text
Python 3.10 or 3.11
```

Install:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Dependency Files

| File | Purpose |
|---|---|
| `requirements.txt` | Main app/API environment for Streamlit, FastAPI, baseline ML, local RAG, and Power BI exports |
| `requirements-ml.txt` | Optional notebook analysis utilities that are safe for the main environment |
| `requirements-rag-advanced.txt` | Optional SentenceTransformer and FAISS semantic retrieval environment |
| `requirements-tf210-gpu.txt` | Optional native Windows Python 3.10 + TensorFlow 2.10.1 GPU environment for LSTM/Attention |
| `requirements-transformers-gpu.txt` | Optional PyTorch CUDA environment for DistilBERT/BERT/RoBERTa fine-tuning |

## Recommended Virtual Environments

| Environment | Purpose |
|---|---|
| `.venv` | Streamlit, FastAPI, baseline ML, local TF-IDF RAG, and Power BI exports |
| `.venv-tf210-gpu` | Notebook 04: TensorFlow LSTM/Attention GPU experiments |
| `.venv-transformers-gpu` | Notebook 05: PyTorch transformer experiments |

## Why Separate Environments?

Deep learning libraries can have different CUDA, Python, and dependency requirements. Keeping environments separate makes the main demo easier to run and prevents transformer/TensorFlow dependencies from breaking the API and Streamlit workflow.

## Main Demo Commands

```powershell
$env:PYTHONPATH="src"
python scripts/train_baseline_demo.py
python -m complaint_ai.rag.build_index --policy_dir knowledge_base/policies --index_path models/policy_faiss.index --metadata_path models/policy_metadata.json --backend tfidf
streamlit run app/streamlit_app.py
```

Run FastAPI in a second terminal:

```powershell
$env:PYTHONPATH="src"
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

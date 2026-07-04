# Environment Strategy

This project uses separate dependency files because the portfolio combines app deployment, classical ML, RAG, TensorFlow GPU, and PyTorch Transformer GPU experiments.

## Environments

| Environment | File | Purpose |
|---|---|---|
| `.venv` | `requirements.txt` | Streamlit, FastAPI, baseline ML, TF-IDF RAG, Power BI exports |
| `.venv` + notebooks | `requirements-ml.txt` | Notebook EDA/model analysis utilities |
| `.venv-rag-advanced` | `requirements-rag-advanced.txt` | Optional SentenceTransformer + FAISS semantic RAG |
| `.venv-tf210-gpu` | `requirements-tf210-gpu.txt` | Native Windows TensorFlow 2.10.1 GPU for LSTM/Attention |
| `.venv-transformers-gpu` | `requirements-transformers-gpu.txt` | PyTorch CUDA for DistilBERT/BERT/RoBERTa |

## Why separate environments?

A single environment would mix incompatible dependency families:

- TensorFlow 2.10.1 native Windows GPU requires Python 3.10 and NumPy 1.23.5.
- Modern app dependencies use newer NumPy/pandas versions.
- PyTorch/Transformers have their own CUDA and `accelerate` compatibility requirements.
- SentenceTransformer imports PyTorch and can trigger Windows DLL conflicts in the app environment.

Separating environments is more reliable and mirrors professional ML development practice.

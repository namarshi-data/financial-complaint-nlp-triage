# Notebook Workflow

This document explains the purpose of each notebook in the Financial Complaint Analytics NLP Agent project.

## Recommended Execution Order

| Notebook | Purpose | Recruiter Signal |
|---|---|---|
| `01_data_understanding.ipynb` | Reviews schema, missing values, narrative coverage, product distribution, issue distribution, and key reporting fields | Data profiling, data-quality assessment, and business context understanding |
| `02_text_preprocessing.ipynb` | Cleans complaint narratives, standardizes labels, prepares modelling datasets, and designs train/test splits | NLP preprocessing, leakage awareness, and modelling preparation |
| `03_baseline_models.ipynb` | Trains baseline text classifiers including TF-IDF models, Logistic Regression, Naive Bayes, and Linear SVC | Baseline modelling, model comparison, and metric interpretation |
| `04_lstm_attention.ipynb` | Runs deep-learning experiments using RNN/LSTM/Attention approaches | Sequence modelling and TensorFlow experimentation |
| `05_transformer_models.ipynb` | Runs transformer challenger experiments such as DistilBERT/BERT/RoBERTa | PyTorch transformer fine-tuning and champion/challenger evaluation |
| `06_rag_agent_demo.ipynb` | Demonstrates policy retrieval, analyst-review response drafting, and audit-style outputs | RAG workflow, governed AI usage, and response-support design |
| `07_powerbi_export_tables.ipynb` | Creates Power BI-ready fact, dimension, KPI, and monitoring tables | BI engineering, reporting handoff, and dashboard-readiness |

## Modelling Strategy

The project uses a champion/challenger approach rather than assuming the most complex model is automatically the best model.

The current deployment champion is the **TF-IDF Linear SVC** model because it performs strongly on accuracy and weighted F1 while remaining fast, explainable, and operationally practical.

The second-stage DistilBERT model is retained as a strong challenger because it improves macro F1, which can be useful for smaller complaint categories. Promotion would require additional validation, latency testing, monitoring readiness, and governance approval.

## Analyst Notes

The notebooks are designed to show not only technical implementation, but also business reasoning:

- Why complaint classification is useful for operational monitoring
- How class imbalance affects model selection
- Why macro F1 and weighted F1 should both be reviewed
- Why high-risk and low-confidence complaints require human review
- Why generated responses should be analyst-review support, not automatic customer communication

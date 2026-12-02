# Notebook Workflow

This document explains the purpose of each notebook in the Financial Complaint Analytics NLP Agent project.

## Recommended Execution Order

| Notebook | Purpose |
|---|---|
| `01_data_understanding.ipynb` | Reviews schema, missing values, narrative coverage, product distribution, issue distribution, and key reporting fields |
| `02_text_preprocessing.ipynb` | Cleans complaint narratives, standardizes labels, prepares modelling datasets, and designs train/test splits |
| `03_baseline_models.ipynb` | Trains baseline text classifiers including TF-IDF models, Logistic Regression, Naive Bayes, and Linear SVC |
| `04_lstm_attention.ipynb` | Trains an LSTM with attention on the same split as the TF-IDF models |
| `05_transformer_models.ipynb` | Fine-tunes DistilBERT on balanced samples (256 and 384 tokens) |
| `06_rag_agent_demo.ipynb` | Demonstrates policy retrieval, analyst-review response drafting, and audit-style outputs |
| `07_powerbi_export_tables.ipynb` | Creates Power BI-ready fact, dimension, KPI, and monitoring tables |

## Modelling Strategy

The project uses a champion/challenger approach rather than assuming the most complex model is automatically the best model.

The TF-IDF linear SVC has the best scores on the full test set (accuracy 0.835, weighted F1 0.838). The app and API serve TF-IDF logistic regression (accuracy 0.809, macro F1 0.545), because the human-review rule needs a confidence score and the SVC does not output probabilities.

DistilBERT scored a higher macro F1 (0.679), but on a balanced 1,915-complaint test set, so the numbers are not comparable. It must be scored on the same 160,798-complaint test set before a promotion decision. See the [model card](model_card.md).

## Analyst Notes

The notebooks are designed to show not only technical implementation, but also business reasoning:

- Why complaint classification is useful for operational monitoring
- How class imbalance affects model selection
- Why macro F1 and weighted F1 should both be reviewed
- Why high-risk and low-confidence complaints require human review
- Why generated responses should be analyst-review support, not automatic customer communication

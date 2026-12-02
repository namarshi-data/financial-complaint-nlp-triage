"""Train a demo classifier on the 1,000-complaint sample.

Writes to *_sample paths so it never overwrites the full-data model
(models/baseline_tfidf_logreg.joblib) or its metrics (reports/baseline_metrics.json),
which come from notebook 03. To try the sample model in the app, set the sidebar
model path to models/baseline_tfidf_logreg_sample.joblib.
"""

from complaint_ai.models.train_baseline import train_baseline


if __name__ == "__main__":
    metrics = train_baseline(
        input_path="data/sample/complaints_sample_1000.csv",
        model_path="models/baseline_tfidf_logreg_sample.joblib",
        metrics_path="reports/baseline_metrics_sample.json",
    )
    print("Sample baseline training complete")
    print({k: v for k, v in metrics.items() if k != "classification_report"})

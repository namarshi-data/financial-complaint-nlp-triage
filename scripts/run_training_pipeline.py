"""Train the baseline classifier and rebuild the policy index.

With the default input (the 1,000-complaint sample), outputs go to *_sample paths so
the committed full-data model and metrics are not overwritten. Pass the full CFPB
extract (data/raw/complaints.csv) to write the main model and metrics paths.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from complaint_ai.models.train_baseline import train_baseline
from complaint_ai.rag.build_index import build_faiss_index

SAMPLE_INPUT = "data/sample/complaints_sample_1000.csv"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default=SAMPLE_INPUT)
    args = parser.parse_args()

    suffix = "_sample" if Path(args.input).as_posix() == SAMPLE_INPUT else ""
    train_baseline(
        input_path=args.input,
        model_path=f"models/baseline_tfidf_logreg{suffix}.joblib",
        metrics_path=f"reports/baseline_metrics{suffix}.json",
    )
    build_faiss_index(
        policy_dir="knowledge_base/policies",
        index_path="models/policy_faiss.index",
        metadata_path="models/policy_metadata.json",
        backend="tfidf",
    )
    print("Training pipeline completed.")


if __name__ == "__main__":
    main()

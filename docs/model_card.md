# Model Card: Financial Complaint Classification Model

## Model Name

Financial Complaint Category Classifier

---

## Model Purpose

The model classifies financial customer complaint narratives into product or complaint categories and supports operational triage.

The model is part of a broader complaint intelligence workflow that includes:

- complaint category prediction
- priority and escalation scoring
- policy guidance retrieval
- analyst-reviewable response drafting
- Power BI reporting outputs

---

## Intended Users

This model is intended for portfolio demonstration and analyst decision support.

Potential user groups:

- complaint operations analysts
- risk analysts
- customer experience analytics teams
- compliance reporting teams
- BI analysts
- data analysts building NLP workflows
- junior data scientists exploring financial text classification

---

## Not Intended For

The model is not intended for:

- final automated customer decisions
- legal advice
- regulatory determinations
- unsupervised customer communication
- denying customer claims
- replacing compliance review
- production deployment without validation and governance controls

---

## Training Data

The project uses public financial complaint records with narrative text and product/category labels.

Main fields used:

- `Consumer complaint narrative`
- `Product`
- `Issue`
- `Company`
- `Company response to consumer`
- `Timely response?`
- `Complaint ID`

Rows without usable complaint narratives should be excluded from text model training.

---

## Target Variable

The primary model target is:

```text
Product / complaint category
```

Example categories:

- Credit reporting
- Credit card or prepaid card
- Checking or savings account
- Debt collection
- Mortgage
- Student loan
- Vehicle loan or lease
- Money transfer or virtual currency

---

## Input

Model input:

```text
Customer complaint narrative
```

Example:

```text
There are unauthorized transactions on my bank account. I did not make these purchases and I am worried someone has access to my account.
```

---

## Output

Example output:

```json
{
  "label": "Bank account or service",
  "confidence": 0.82
}
```

The model output is passed to downstream priority scoring and RAG retrieval.

---

## Modeling Approach

| Model Level | Purpose |
|---|---|
| TF-IDF + Logistic Regression | Baseline model for fast, explainable local demo |
| RNN | Sequence-model foundation |
| LSTM | Improved long-text sequence modeling |
| LSTM + Attention | Better interpretability and text focus |
| BERT / RoBERTa | Transformer-based performance benchmark path |

The current local demo uses the baseline model because it is lightweight, fast, and stable for portfolio demonstration.

---

## Evaluation Metrics

Recommended metrics:

- accuracy
- macro F1
- weighted F1
- precision by class
- recall by class
- confusion matrix
- top-k accuracy
- confidence calibration
- inference latency

Macro F1 is especially important because complaint datasets are often imbalanced.

---

## Why Accuracy Alone Is Not Enough

If one category dominates the dataset, a model can achieve good accuracy while performing poorly on smaller categories. In complaint analytics, smaller categories can still be operationally important. Macro F1 and per-class recall help show whether the model handles minority categories responsibly.

---

## Known Risks

| Risk | Explanation | Control |
|---|---|---|
| Class imbalance | Some complaint categories have many more examples than others | Track macro F1 and per-class recall |
| Sensitive text | Complaint narratives may contain personal or financial information | Add PII redaction before LLM calls |
| Misclassification | Incorrect category may route complaint incorrectly | Use confidence threshold and human review |
| Model drift | Complaint language and category mix may change over time | Monitor category distribution and confidence |
| Hallucinated response | LLM-generated text may be inaccurate | Use RAG context and analyst-review requirement |
| Policy mismatch | Retrieved policy may not fully apply | Show policy source and require human validation |

---

## Human Review Policy

The system should route complaints to human review when:

- model confidence is low
- complaint contains fraud or identity-theft language
- complaint mentions legal action or regulatory complaint
- complaint appears urgent or unresolved
- priority score is High or Critical
- RAG retrieval score is weak
- generated response is incomplete or uncertain

---

## Monitoring Recommendations

A production version should monitor:

| Monitoring Area | Metric |
|---|---|
| Model performance | Macro F1, weighted F1, per-class recall |
| Confidence | Average confidence, low-confidence rate |
| Drift | Product/category distribution over time |
| RAG quality | Retrieval score, policy source frequency |
| Response generation | fallback rate, generation errors |
| Operations | high-priority volume, late response rate |
| Human review | override rate, escalation rate |
| System health | API latency, app errors, uptime |

---

## Model Governance

Recommended governance artifacts:

- model version
- training data version
- evaluation report
- confusion matrix
- feature/preprocessing version
- policy knowledge-base version
- prediction timestamp
- reviewer action
- monitoring dashboard

---

## Ethical and Compliance Considerations

The model should be used as decision support only. It should not automatically determine complaint outcomes, financial eligibility, legal responsibility, or customer compensation.

Generated text should be treated as a draft for analyst review. The final response should be verified against the customer record, policy, regulatory requirements, and internal procedures.

---

## Limitations

Current limitations:

- local baseline model is trained for portfolio demonstration
- advanced transformer models require additional compute and tuning
- labels may require normalization
- public complaint data may not represent internal bank workflows
- policy retrieval uses simplified documents
- human-review workflow is simulated
- production authentication and access controls are not fully implemented

---

## Recommended Next Improvements

- train on larger balanced dataset
- add model comparison table
- add confusion matrix visualization
- calibrate confidence scores
- add class weights or resampling
- add MLflow tracking
- add PII redaction module
- add model drift dashboard
- add reviewer feedback loop
- deploy model endpoint on Azure
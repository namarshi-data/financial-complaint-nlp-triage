# Model Card: Financial Complaint Category Classifier

## Purpose

Classifies a customer complaint narrative into a product category so it can be routed to the right team. The prediction and its confidence feed the priority rules, policy retrieval and reply drafting.

Intended for analyst decision support. Not intended for automated customer decisions, legal or regulatory determinations, unsupervised customer communication, or deciding compensation.

---

## Data

| Item | Value |
|---|---|
| Source | CFPB Consumer Complaint Database (U.S.), December 2011 to November 2021 |
| All complaints | 2,326,246 |
| With a usable narrative (40+ characters) | 803,989 |
| Training rows | 643,191 (80%, stratified) |
| Test rows | 160,798 (20%) |
| Input | `Consumer complaint narrative`, after removing CFPB redaction tokens (`XXXX`) and bracketed amounts |
| Target | `Product`, mapped to 15 labels |

Outcome fields (company response, timeliness, disputes) are not used as inputs.

---

## Models compared

| Model | Trained on | Tested on | Accuracy | Macro F1 | Weighted F1 | Status |
|---|---|---|---:|---:|---:|---|
| TF-IDF + linear SVC | 643,191 | 160,798 | 0.835 | 0.546 | 0.838 | Best scores |
| TF-IDF + logistic regression | 643,191 | 160,798 | 0.809 | 0.545 | 0.820 | Served by the app and API |
| TF-IDF + naive Bayes | 643,191 | 160,798 | 0.808 | 0.421 | 0.799 | Baseline |
| LSTM + attention | 643,178 | 160,795 | 0.780 | 0.544 | 0.801 | Benchmark |
| DistilBERT, 384 tokens, class-weighted | 7,659 (balanced) | 1,915 (balanced) | 0.698 | 0.679 | 0.690 | Not comparable yet |
| DistilBERT, 256 tokens | 2,396 (balanced) | 600 (balanced) | 0.525 | 0.484 | 0.484 | First run |

Sources: `reports/baseline_metrics.json`, `reports/lstm_attention_metrics.json`, `reports/distilbert_len384_weighted_metrics.json`, `reports/transformer_metrics.json`.

### Why the app serves logistic regression

The human-review rule needs a confidence score, and the linear SVC does not produce probabilities. Logistic regression has almost the same macro F1 (0.545 vs 0.546) and returns a probability for each class. Calibrating the SVC would let the app serve it instead.

### Why DistilBERT is not promoted

Its test set was balanced (143 complaints per class), which raises macro F1 by design. Recall per class does not depend on the test mix, and on that measure DistilBERT is lower than the SVC on all five largest categories, which hold 89% of complaints (for example credit reporting 78% vs 87%). It must be scored on the same 160,798-complaint test set before any promotion decision. Promotion would also need a confusion-matrix review, a check of recall on high-risk categories, a latency test and sign-off (see `reports/transformer_promotion_review.csv`).

---

## Known weaknesses

| Issue | Evidence | Next step |
|---|---|---|
| Retired product names | Six labels are CFPB product names retired in 2017 (`consumer_loan`, `money_transfers`, `other_financial_service`, `payday_loan`, `prepaid_card`, `virtual_currency`). They cover 1.8% of test complaints and average F1 0.24; the other nine labels average 0.75. | Map them onto current categories and retrain |
| Confidence not calibrated | Probabilities come from an uncalibrated model | Calibrate before relying on the 0.45 review threshold |
| Long narratives | 31% of narratives exceed 256 DistilBERT tokens (95th percentile: 688) | Keep 384+ tokens or chunk long narratives |

---

## Risks and controls

| Risk | Control |
|---|---|
| Misrouting | Confidence below 0.45 triggers human review |
| Sensitive text | CFPB masking is removed before modelling; production would need its own PII redaction before any LLM call |
| Drift | Monitor category mix and confidence distribution over time |
| Inaccurate drafts | Drafts include retrieved guidance and are labelled for analyst review |
| Policy mismatch | The retrieved policy source is shown with each draft |

---

## Monitoring a production version would need

| Area | Metric |
|---|---|
| Performance | Macro and weighted F1, per-class recall on labelled samples |
| Confidence | Average confidence and low-confidence rate |
| Drift | Category distribution over time |
| Retrieval | Retrieval score and policy source frequency |
| Drafting | Template fallback rate and generation errors |
| Human review | Override and escalation rates |
| System | API latency, errors and uptime |

---

## Limitations

- U.S. complaint data; categories follow CFPB product names.
- The policy documents are simplified demo policies.
- Human review is shown in the app, not connected to a case-management system.
- Authentication, audit logging and access controls are not implemented.

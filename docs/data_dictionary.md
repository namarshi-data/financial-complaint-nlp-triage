# Data Dictionary: Financial Complaint Intelligence Project

## Purpose

This data dictionary explains the fields used in the financial complaint intelligence project and how each field supports modeling, risk scoring, governance, and Power BI reporting.

The primary grain of the dataset is:

```text
One row = one customer complaint record
```

The primary transaction key is:

```text
Complaint ID
```

---

## Source Complaint Fields

| Column | Suggested Type | Meaning | Use in the Project | Data Quality / Governance Rule |
|---|---|---|---|---|
| `Date received` | Date | Date the complaint was received | Trend analysis, monthly volume, SLA aging | Must be parseable as a date |
| `Product` | Text / Category | Main financial product category | Primary classification target and dashboard slicer | Standardize labels before modeling |
| `Sub-product` | Text / Category | More detailed product category | Secondary segmentation | Group rare or missing values if needed |
| `Issue` | Text / Category | Complaint issue description | Root-cause and issue-level reporting | Standardize issue labels |
| `Sub-issue` | Text / Category | Detailed complaint issue | Fine-grained analysis | Optional; can be sparse |
| `Consumer complaint narrative` | Long text | Customer complaint description | Main NLP model input | Exclude blank narratives from text model training |
| `Company public response` | Text | Public response from company | Response analytics | Optional field; may be missing |
| `Company` | Text | Company associated with complaint | Company benchmarking and concentration analysis | Standardize company names when possible |
| `State` | Text | Consumer state/location | Geographic analysis | Replace missing values with `Unknown` for reporting |
| `Submitted via` | Text / Category | Complaint submission channel | Channel analysis | Monitor if channel variation is low |
| `Date sent to company` | Date | Date complaint was sent to company | SLA and response timing analysis | Must not precede `Date received` |
| `Company response to consumer` | Text / Category | Company resolution outcome | Outcome mix and response analysis | Standardize response categories |
| `Timely response?` | Boolean / Text | Whether company responded on time | SLA KPI and risk monitoring | Expected values should be standardized |
| `Consumer disputed?` | Boolean / Text | Whether consumer disputed response | Dissatisfaction signal | Optional depending on dataset version |
| `Complaint ID` | Text / Integer | Unique complaint identifier | Traceability and uniqueness check | Should be unique and non-null |

---

## Engineered Modeling Fields

| Field | Suggested Type | Meaning | Use |
|---|---|---|---|
| `clean_text` | Text | Normalized complaint narrative | Model input |
| `label_normalized` | Text | Standardized complaint category | Model target |
| `narrative_word_count` | Integer | Number of words in complaint narrative | Complexity analysis |
| `narrative_char_count` | Integer | Number of characters in complaint narrative | Data quality and complexity |
| `has_usable_narrative` | Boolean | Whether record can be used for NLP training | Model filtering |
| `train_test_split` | Text | Train/test assignment | Reproducible evaluation |
| `model_prediction` | Text | Predicted complaint category | Model output |
| `model_confidence` | Decimal | Prediction confidence score | Escalation and model monitoring |
| `low_confidence_flag` | Boolean | Whether confidence is below review threshold | Human review queue |
| `model_version` | Text | Model artifact version | Auditability |
| `prediction_timestamp` | DateTime | Time prediction was generated | Monitoring and traceability |

---

## Engineered Risk and Operations Fields

| Field | Suggested Type | Meaning | Use |
|---|---|---|---|
| `priority_score` | Numeric | Complaint risk score | Triage and escalation |
| `priority_band` | Text | Low, Medium, High, or Critical | Analyst workflow and dashboarding |
| `human_review_flag` | Boolean | Indicates whether manual review is needed | Governance and control |
| `escalation_reason` | Text | Explanation for escalation | Analyst interpretation |
| `fraud_language_flag` | Boolean | Complaint contains fraud/unauthorized language | Risk monitoring |
| `legal_language_flag` | Boolean | Complaint contains lawsuit/legal threat language | Escalation monitoring |
| `identity_theft_flag` | Boolean | Complaint indicates identity theft or account takeover | High-risk monitoring |
| `sla_risk_flag` | Boolean | Complaint may require urgent SLA attention | Operational risk |
| `response_status_group` | Text | Grouped company response outcome | Power BI reporting |

---

## RAG and Response-Agent Fields

| Field | Suggested Type | Meaning | Use |
|---|---|---|---|
| `retrieved_policy_source` | Text | Name of retrieved policy file or section | RAG audit trail |
| `retrieval_score` | Decimal | Similarity score from retrieval layer | Policy relevance monitoring |
| `retrieved_policy_text` | Text | Retrieved policy guidance | Analyst review |
| `response_generated_flag` | Boolean | Whether draft response was generated | Agent monitoring |
| `draft_response_preview` | Text | Single-line API-friendly preview | FastAPI / Swagger display |
| `draft_response` | Long text | Full analyst-reviewable draft response | Human review |
| `policy_version` | Text | Version of policy knowledge base | Governance |
| `final_action` | Text | Analyst action after review | Future workflow extension |

---

## Power BI Fact Table: `fact_complaints`

Recommended grain:

```text
One row per complaint
```

Recommended columns:

| Column Group | Example Fields |
|---|---|
| Complaint identity | `complaint_id`, `date_received`, `company`, `state` |
| Category fields | `product`, `sub_product`, `issue`, `sub_issue` |
| Text features | `narrative_word_count`, `narrative_complexity_band` |
| Response fields | `company_response`, `timely_response_flag`, `late_response_flag` |
| Model outputs | `predicted_category`, `model_confidence`, `priority_band` |
| Risk fields | `high_risk_flag`, `human_review_flag`, `escalation_reason` |
| RAG fields | `retrieved_policy_source`, `retrieval_score`, `response_generated_flag` |

---

## Power BI Aggregation Tables

### `monthly_category_kpis.csv`

Purpose: monthly trend reporting.

Suggested columns:

- `month`
- `product`
- `complaint_count`
- `high_risk_count`
- `late_response_count`
- `timely_response_rate`
- `avg_narrative_word_count`

### `company_category_summary.csv`

Purpose: company benchmarking.

Suggested columns:

- `company`
- `product`
- `complaint_count`
- `high_risk_count`
- `late_response_rate`
- `avg_model_confidence`
- `company_concentration_rate`

---

## Recommended Data Quality Checks

| Check | Why it matters |
|---|---|
| Complaint ID uniqueness | Prevents double counting |
| Missing narrative rate | Determines usable NLP training volume |
| Missing state rate | Supports geography reporting reliability |
| Date validity | Protects trend and SLA analysis |
| Timely response value standardization | Supports accurate KPI calculation |
| Product/category label normalization | Improves model and dashboard consistency |
| Rare category review | Helps manage class imbalance |
| Submission channel distribution | Identifies reporting limitations |
| Model confidence distribution | Supports review threshold tuning |
| RAG retrieval score distribution | Helps identify weak policy matches |
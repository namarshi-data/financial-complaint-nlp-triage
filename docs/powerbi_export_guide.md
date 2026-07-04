# Power BI Export Guide

This project prepares structured CSV outputs for Power BI reporting and operational monitoring.

## Generate Power BI Tables

From the project root:

```powershell
$env:PYTHONPATH="src"
python scripts/export_powerbi_tables.py
```

Expected outputs:

```text
data/processed/powerbi/fact_complaints.csv
data/processed/powerbi/monthly_category_kpis.csv
data/processed/powerbi/company_category_summary.csv
```

## Suggested Power BI Pages

| Page | Purpose |
|---|---|
| Executive Overview | Complaint volume, high-risk complaints, timely response rate, top products, and overall KPI summary |
| Risk and Timeliness Monitoring | Late response monitoring, escalation risk, complaint volume trends, and priority mix |
| Company Benchmarking | Company-level complaint volume, product mix, and risk indicators |
| Company Detail Drill-through | Detailed view for a selected company, including trends and high-risk drivers |
| Category and Issue Deep Dive | Product/category and issue-level complaint patterns |
| Data Quality and Governance | Missing values, narrative coverage, response completeness, and monitoring checks |
| AI Insights: High-Risk Complaint Drivers | Model-driven high-risk indicators, category drivers, and human-review flags |

## Recommended Data Model

A Power BI model can be structured using a star-schema style design:

```text
Dim_Date
Dim_Product
Dim_Company
Dim_State
Dim_Channel
Dim_Response
Fact_Complaints
```

## Example KPIs

- Complaint Count
- High-Risk Complaint Count
- Human Review Rate
- Timely Response Rate
- Late Response Count
- Complaint Volume by Month
- Complaint Volume by Product
- Company Complaint Share
- Average Priority Score
- Narrative Coverage Rate

## Governance Notes

Power BI outputs should be used for operational monitoring, risk review, and management reporting. Any AI-generated labels or priority scores should be clearly marked as model-assisted outputs and reviewed where required.

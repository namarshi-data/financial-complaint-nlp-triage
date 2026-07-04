
# Suggested Power BI DAX Measures

```DAX
Total Complaints =
COUNTROWS(fact_complaints)

Narrative Complaints =
CALCULATE(
    [Total Complaints],
    fact_complaints[has_narrative] = TRUE()
)

Narrative Coverage Rate =
DIVIDE(
    [Narrative Complaints],
    [Total Complaints]
)

Timely Response Rate =
DIVIDE(
    CALCULATE(
        [Total Complaints],
        fact_complaints[timely_response_flag] = TRUE()
    ),
    [Total Complaints]
)

Late Response Complaints =
CALCULATE(
    [Total Complaints],
    fact_complaints[late_response_flag] = TRUE()
)

Human Review Complaints =
CALCULATE(
    [Total Complaints],
    fact_complaints[human_review_required] = TRUE()
)

High-Risk Language Complaints =
CALCULATE(
    [Total Complaints],
    fact_complaints[high_risk_language_flag] = TRUE()
)

Avg Priority Score =
AVERAGE(fact_complaints[priority_score])

Avg Narrative Word Count =
AVERAGE(fact_complaints[narrative_word_count])

Complaint MoM Change =
VAR CurrentMonth = [Total Complaints]
VAR PreviousMonth =
    CALCULATE(
        [Total Complaints],
        DATEADD(dim_date[date], -1, MONTH)
    )
RETURN
    DIVIDE(CurrentMonth - PreviousMonth, PreviousMonth)

Late Response Rate =
DIVIDE(
    [Late Response Complaints],
    [Total Complaints]
)

Unknown State Complaints =
CALCULATE(
    [Total Complaints],
    fact_complaints[state_clean] = "Unknown"
)

Unknown State Rate =
DIVIDE(
    [Unknown State Complaints],
    [Total Complaints]
)
```

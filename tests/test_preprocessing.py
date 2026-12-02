import pandas as pd

from complaint_ai.data.preprocess import clean_text, normalize_label, prepare_text_classification_frame
from complaint_ai.agents.priority import score_priority


def test_clean_text_removes_redactions():
    text = "I paid {$270.00} on XX/XX/XXXX and XXXX said no."
    cleaned = clean_text(text)
    assert "XX/XX/XXXX" not in cleaned
    assert "{$270.00}" not in cleaned


def test_normalize_label_credit_reporting():
    label = "Credit reporting, credit repair services, or other personal consumer reports"
    assert normalize_label(label) == "credit_reporting"


def test_retired_product_names_map_to_current_labels():
    assert normalize_label("Money transfers") == "money_transfer"
    assert normalize_label("Virtual currency") == "money_transfer"
    assert normalize_label("Prepaid card") == "credit_card_or_prepaid_card"
    assert normalize_label("Payday loan") == "payday_loan_title_loan_or_personal_loan"


def test_retired_consumer_loan_uses_sub_product():
    narrative = "The lender added charges I never agreed to and will not explain the balance on my loan."
    df = pd.DataFrame(
        {
            "Consumer complaint narrative": [narrative, narrative],
            "Product": ["Consumer Loan", "Consumer Loan"],
            "Sub-product": ["Vehicle loan", "Installment loan"],
        }
    )
    labels = prepare_text_classification_frame(df)["label_clean"].tolist()
    assert labels == ["vehicle_loan_or_lease", "payday_loan_title_loan_or_personal_loan"]


def test_priority_detects_fraud():
    result = score_priority("There was unauthorized fraud on my account.", "bank_account", 0.8)
    assert result.priority in {"High", "Critical"}
    assert result.human_review_required is True

import re

import pandas as pd

REDACTION_PATTERNS = [
    r"XX/XX/XXXX",
    r"X{2,}",
    r"\{\$[\d,\.]+\}",
]


def clean_text(text: str) -> str:
    if text is None or pd.isna(text):
        return ""
    text = str(text)
    for pattern in REDACTION_PATTERNS:
        text = re.sub(pattern, " ", text)
    text = text.replace("\n", " ").replace("\r", " ")
    text = re.sub(r"[^A-Za-z0-9%$.,!?\-\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def normalize_label(label: str) -> str:
    if label is None or pd.isna(label):
        return "unknown"
    label = str(label).strip().lower()
    replacements = {
        "credit reporting, credit repair services, or other personal consumer reports": "credit_reporting",
        "credit reporting": "credit_reporting",
        "debt collection": "debt_collection",
        "mortgage": "mortgage",
        "credit card or prepaid card": "credit_card_or_prepaid_card",
        "credit card": "credit_card_or_prepaid_card",
        "checking or savings account": "bank_account",
        "bank account or service": "bank_account",
        "student loan": "student_loan",
        "vehicle loan or lease": "vehicle_loan_or_lease",
        "money transfer, virtual currency, or money service": "money_transfer",
        "payday loan, title loan, or personal loan": "payday_loan_title_loan_or_personal_loan",
        # Product names the CFPB retired in 2017, mapped to their current categories.
        "money transfers": "money_transfer",
        "virtual currency": "money_transfer",
        "prepaid card": "credit_card_or_prepaid_card",
        "payday loan": "payday_loan_title_loan_or_personal_loan",
        "consumer loan": "payday_loan_title_loan_or_personal_loan",
    }
    return replacements.get(label, re.sub(r"[^a-z0-9]+", "_", label).strip("_"))


VEHICLE_SUB_PRODUCTS = {"vehicle loan", "vehicle lease"}


def map_retired_consumer_loan(product: str, sub_product: str | None) -> str | None:
    """Return the current label for a retired 'Consumer Loan' complaint, using its sub-product.

    Vehicle loans and leases moved to 'Vehicle loan or lease'; the other Consumer Loan
    sub-products (installment loans, personal lines of credit, title and pawn loans)
    moved to 'Payday loan, title loan, or personal loan'.
    """
    if product is None or pd.isna(product) or str(product).strip().lower() != "consumer loan":
        return None
    if sub_product is not None and not pd.isna(sub_product) and str(sub_product).strip().lower() in VEHICLE_SUB_PRODUCTS:
        return "vehicle_loan_or_lease"
    return "payday_loan_title_loan_or_personal_loan"


def prepare_text_classification_frame(
    df: pd.DataFrame,
    text_col: str = "Consumer complaint narrative",
    label_col: str = "Product",
) -> pd.DataFrame:
    out = df.copy()
    out["text_clean"] = out[text_col].map(clean_text)
    out["label_clean"] = out[label_col].map(normalize_label)
    if "Sub-product" in out.columns:
        consumer_loan_labels = [
            map_retired_consumer_loan(product, sub_product)
            for product, sub_product in zip(out[label_col], out["Sub-product"])
        ]
        out["label_clean"] = [
            mapped if mapped is not None else current
            for mapped, current in zip(consumer_loan_labels, out["label_clean"])
        ]
    out = out[(out["text_clean"].str.len() > 40) & (out["label_clean"] != "unknown")]
    return out.reset_index(drop=True)

import pandas as pd

ALLOWED_CURRENCIES = {"USD", "EUR", "GBP"}
ALLOWED_STATUSES = {"completed", "pending", "failed"}


def run_quality_checks(file_path: str) -> dict:
    df = pd.read_csv(file_path)

    total_records = len(df)

    null_customer_ids = df["customer_id"].isna().sum()

    duplicate_transactions = df.duplicated(
        subset=["transaction_id"],
        keep=False
    ).sum()

    invalid_amounts = (df["amount"] <= 0).sum()

    invalid_currencies = (
        ~df["currency"].isin(ALLOWED_CURRENCIES)
    ).sum()

    invalid_statuses = (
        ~df["status"].isin(ALLOWED_STATUSES)
    ).sum()

    total_issues = (
        null_customer_ids
        + duplicate_transactions
        + invalid_amounts
        + invalid_currencies
        + invalid_statuses
    )

    quality_score = round(
        max(0, (1 - total_issues / total_records) * 100),
        2
    )

    rules = [
        {
            "rule_name": "customer_id_not_null",
            "severity": "HIGH",
            "failed_records": int(null_customer_ids),
            "status": "PASS" if null_customer_ids == 0 else "FAIL"
        },
        {
            "rule_name": "transaction_id_unique",
            "severity": "HIGH",
            "failed_records": int(duplicate_transactions),
            "status": "PASS" if duplicate_transactions == 0 else "FAIL"
        },
        {
            "rule_name": "amount_must_be_positive",
            "severity": "HIGH",
            "failed_records": int(invalid_amounts),
            "status": "PASS" if invalid_amounts == 0 else "FAIL"
        },
        {
            "rule_name": "currency_allowed_values",
            "severity": "MEDIUM",
            "failed_records": int(invalid_currencies),
            "status": "PASS" if invalid_currencies == 0 else "FAIL"
        },
        {
            "rule_name": "status_allowed_values",
            "severity": "MEDIUM",
            "failed_records": int(invalid_statuses),
            "status": "PASS" if invalid_statuses == 0 else "FAIL"
        }
    ]

    overall_status = "PASS" if total_issues == 0 else "FAIL"

    return {
        "dataset": "transactions.csv",
        "total_records": int(total_records),
        "quality_score": float(quality_score),
        "overall_status": overall_status,
        "total_issues": int(total_issues),
        "rules": rules
    }


if __name__ == "__main__":
    results = run_quality_checks(
        "app/data/transactions.csv"
    )

    print(results)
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
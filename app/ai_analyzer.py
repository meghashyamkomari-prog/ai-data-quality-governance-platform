def analyze_quality_issues(scan_result: dict) -> dict:
    rules = scan_result.get("rules", [])

    failed_rules = [
        rule for rule in rules
        if rule.get("status") == "FAIL"
    ]

    recommendations = []

    for rule in failed_rules:
        name = rule["rule_name"]
        failed = rule["failed_records"]

        if name == "customer_id_not_null":
            recommendation = (
                f"{failed} records have missing customer IDs. "
                "Validate customer IDs during ingestion."
            )

        elif name == "transaction_id_unique":
            recommendation = (
                f"{failed} duplicate transaction IDs were detected. "
                "Add deduplication and enforce transaction ID uniqueness."
            )

        elif name == "amount_must_be_positive":
            recommendation = (
                f"{failed} transactions contain invalid amounts. "
                "Validate amounts and quarantine invalid records."
            )

        elif name == "currency_allowed_values":
            recommendation = (
                f"{failed} records contain unsupported currencies. "
                "Validate currencies against an approved reference list."
            )

        elif name == "status_allowed_values":
            recommendation = (
                f"{failed} records contain invalid statuses. "
                "Standardize transaction status values."
            )

        else:
            recommendation = (
                f"Investigate {failed} records failing {name}."
            )

        recommendations.append({
            "rule": name,
            "severity": rule["severity"],
            "failed_records": failed,
            "recommendation": recommendation
        })

    risk_level = "LOW"

    if any(rule["severity"] == "HIGH" for rule in failed_rules):
        risk_level = "HIGH"
    elif failed_rules:
        risk_level = "MEDIUM"

    return {
        "risk_level": risk_level,
        "failed_rules": len(failed_rules),
        "recommendations": recommendations
    }
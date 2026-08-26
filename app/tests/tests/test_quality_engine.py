from app.quality_engine import run_quality_checks


def test_quality_scan():
    result = run_quality_checks(
        "app/data/transactions.csv"
    )

    assert result["total_records"] == 10030
    assert result["quality_score"] == 98.31
    assert result["overall_status"] == "FAIL"
    assert result["total_issues"] == 170


def test_quality_rules_exist():
    result = run_quality_checks(
        "app/data/transactions.csv"
    )

    rules = result["rules"]

    assert len(rules) == 5

    rule_names = [
        rule["rule_name"]
        for rule in rules
    ]

    assert "customer_id_not_null" in rule_names
    assert "transaction_id_unique" in rule_names
    assert "amount_must_be_positive" in rule_names
    assert "currency_allowed_values" in rule_names
    assert "status_allowed_values" in rule_names
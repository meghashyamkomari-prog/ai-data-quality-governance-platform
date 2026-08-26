from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_quality_scan_endpoint():
    response = client.get("/quality/scan")

    assert response.status_code == 200

    data = response.json()

    assert data["dataset"] == "transactions.csv"
    assert data["total_records"] == 10030
    assert data["quality_score"] == 98.31
    assert data["overall_status"] == "FAIL"
    assert data["total_issues"] == 170


def test_quality_analyze_endpoint():
    response = client.get("/quality/analyze")

    assert response.status_code == 200

    data = response.json()

    assert data["analysis"]["risk_level"] == "HIGH"
    assert data["analysis"]["failed_rules"] == 5
# AI Data Quality & Governance Platform

A production-style **AI-assisted data quality and governance platform** built with Python, FastAPI, PostgreSQL, Docker, Pytest, and OpenAI API integration.

The platform scans transactional datasets, executes deterministic data-quality rules, calculates quality scores, classifies issues by severity, persists scan history in PostgreSQL, and generates root-cause and remediation recommendations.

---

## 🚀 Project Highlights

- Processed **10,030 synthetic transaction records**
- Detected **170 data-quality issues**
- Calculated a **98.31% data-quality score**
- Implemented **5 reusable data-governance rules**
- Added **HIGH / MEDIUM severity classification**
- Added dataset-level **PASS / FAIL quality status**
- Persisted historical scan results in **PostgreSQL**
- Built REST APIs using **FastAPI**
- Containerized the API and PostgreSQL using **Docker Compose**
- Added deterministic root-cause and remediation analysis
- Integrated the **OpenAI API** for grounded LLM-assisted explanations
- Added automated unit and API testing using **Pytest**
- Current automated test result: **5 passed**

---

## 🏗️ Architecture

```text
                     +----------------------+
                     | Transaction Dataset  |
                     |   transactions.csv   |
                     +----------+-----------+
                                |
                                v
                     +----------------------+
                     |  Data Quality Engine |
                     |   Python + Pandas    |
                     +----------+-----------+
                                |
                                v
                 +-------------------------------+
                 |       Governance Rules        |
                 |                               |
                 | • Null Validation             |
                 | • Duplicate Detection         |
                 | • Amount Validation           |
                 | • Currency Validation         |
                 | • Status Validation           |
                 +---------------+---------------+
                                 |
                                 v
                    +-------------------------+
                    | Quality Score + Status  |
                    | Severity Classification |
                    +-----------+-------------+
                                |
                 +--------------+--------------+
                 |                             |
                 v                             v
        +-------------------+        +----------------------+
        |    PostgreSQL     |        |     AI Analyzer      |
        | Scan History      |        | Root Cause Analysis  |
        | Auditability      |        | Remediation Advice   |
        +---------+---------+        +----------+-----------+
                  |                             |
                  +--------------+--------------+
                                 |
                                 v
                       +------------------+
                       |     FastAPI      |
                       |   REST Services  |
                       +--------+---------+
                                |
                                v
                       +------------------+
                       |    Swagger UI    |
                       |  /docs endpoint  |
                       +------------------+
```

---

## 🛠️ Technology Stack

### Backend
- Python
- FastAPI
- Uvicorn

### Data Processing
- Pandas
- Deterministic validation rules

### Database
- PostgreSQL
- SQLAlchemy
- Psycopg2

### AI
- OpenAI API
- Grounded LLM prompts
- Deterministic remediation analysis

### DevOps
- Docker
- Docker Compose

### Testing
- Pytest
- HTTPX
- FastAPI TestClient

---

## 🔍 Data Quality Rules

| Rule | Severity | Failed Records |
|---|---|---:|
| Customer ID must not be null | HIGH | 50 |
| Transaction ID must be unique | HIGH | 60 |
| Transaction amount must be positive | HIGH | 25 |
| Currency must be an approved value | MEDIUM | 20 |
| Transaction status must be valid | MEDIUM | 15 |

These rules demonstrate validation across **completeness, uniqueness, validity, and business-rule conformance**.

---

## 📊 Quality Scan Result

Example scan result:

```json
{
  "scan_id": 3,
  "dataset": "transactions.csv",
  "total_records": 10030,
  "quality_score": 98.31,
  "overall_status": "FAIL",
  "total_issues": 170
}
```

The quality score remains high because the majority of records pass validation, while the overall governance status is `FAIL` because critical HIGH-severity rules contain violations.

---

## 🌐 API Endpoints

FastAPI automatically exposes interactive API documentation through Swagger UI.

### Health Check

```http
GET /health
```

Example response:

```json
{
  "status": "healthy"
}
```

---

### Run Data Quality Scan

```http
GET /quality/scan
```

The endpoint:

- Loads the transaction dataset
- Executes governance rules
- Calculates the quality score
- Determines PASS / FAIL status
- Counts failed records
- Persists the scan result in PostgreSQL

Example response:

```json
{
  "scan_id": 3,
  "dataset": "transactions.csv",
  "total_records": 10030,
  "quality_score": 98.31,
  "overall_status": "FAIL",
  "total_issues": 170,
  "rules": [
    {
      "rule_name": "customer_id_not_null",
      "severity": "HIGH",
      "failed_records": 50,
      "status": "FAIL"
    },
    {
      "rule_name": "transaction_id_unique",
      "severity": "HIGH",
      "failed_records": 60,
      "status": "FAIL"
    },
    {
      "rule_name": "amount_must_be_positive",
      "severity": "HIGH",
      "failed_records": 25,
      "status": "FAIL"
    },
    {
      "rule_name": "currency_allowed_values",
      "severity": "MEDIUM",
      "failed_records": 20,
      "status": "FAIL"
    },
    {
      "rule_name": "status_allowed_values",
      "severity": "MEDIUM",
      "failed_records": 15,
      "status": "FAIL"
    }
  ]
}
```

---

### Scan History

```http
GET /quality/history
```

Returns historical data-quality scans persisted in PostgreSQL.

Example:

```json
[
  {
    "total_records": 10030,
    "overall_status": "FAIL",
    "dataset": "transactions.csv",
    "created_at": "2026-08-26T02:32:51.338017",
    "id": 2,
    "quality_score": 98.31,
    "total_issues": 170
  }
]
```

Historical persistence provides an audit trail and creates a foundation for future data-quality trend monitoring.

---

### Grounded Quality Explanation

```http
GET /quality/explain
```

Produces a human-readable explanation of detected quality problems.

The LLM integration receives deterministic validation evidence generated by the quality engine rather than analyzing the source dataset independently.

---

### Quality Analysis

```http
GET /quality/analyze
```

Returns overall risk classification and remediation recommendations.

Example:

```json
{
  "dataset": "transactions.csv",
  "quality_score": 98.31,
  "overall_status": "FAIL",
  "analysis": {
    "risk_level": "HIGH",
    "failed_rules": 5,
    "recommendations": [
      {
        "rule": "customer_id_not_null",
        "severity": "HIGH",
        "failed_records": 50,
        "recommendation": "50 records have missing customer IDs. Validate customer IDs during ingestion."
      },
      {
        "rule": "transaction_id_unique",
        "severity": "HIGH",
        "failed_records": 60,
        "recommendation": "60 duplicate transaction IDs were detected. Add deduplication and enforce transaction ID uniqueness."
      },
      {
        "rule": "amount_must_be_positive",
        "severity": "HIGH",
        "failed_records": 25,
        "recommendation": "25 transactions contain invalid amounts. Validate amounts and quarantine invalid records."
      },
      {
        "rule": "currency_allowed_values",
        "severity": "MEDIUM",
        "failed_records": 20,
        "recommendation": "20 records contain unsupported currencies. Validate currencies against an approved reference list."
      },
      {
        "rule": "status_allowed_values",
        "severity": "MEDIUM",
        "failed_records": 15,
        "recommendation": "15 records contain invalid statuses. Standardize transaction status values."
      }
    ]
  }
}
```

---

## 🗄️ PostgreSQL Persistence

Every quality scan stores:

- Scan ID
- Dataset name
- Total record count
- Quality score
- Overall status
- Total detected issues
- UTC timestamp

This creates a historical audit trail and provides the foundation for:

- Quality trend monitoring
- SLA reporting
- Governance dashboards
- Regression detection
- Data-quality observability

---

## 🤖 AI / LLM Grounding Strategy

The architecture separates **deterministic validation** from **generative AI analysis**.

```text
Dataset
   |
   v
Deterministic Rules
   |
   v
Structured Quality Evidence
   |
   v
LLM Analysis
   |
   v
Human-Readable Explanation
```

The LLM receives structured evidence such as:

- Dataset name
- Quality score
- Total issue count
- Failed rules
- Severity
- Failed-record counts

The model is instructed not to invent:

- Record counts
- Quality metrics
- Validation results
- Failed-rule results
- Unsupported facts

This design keeps AI-generated explanations grounded in deterministic data-quality results.

> **Note:** OpenAI API integration is implemented. Live LLM responses require an OpenAI API account with available quota.

---

## 🐳 Docker

The application is containerized using Docker Compose.

The stack contains two services:

```text
quality-platform-api
quality-platform-db
```

### Build

```bash
docker compose build
```

### Start

```bash
docker compose up
```

### Stop

```bash
docker compose down
```

Once running, Swagger UI is available at:

```text
http://127.0.0.1:8000/docs
```

PostgreSQL is exposed locally through:

```text
localhost:5433
```

The API communicates with PostgreSQL through Docker's internal network.

---

## 🧪 Automated Testing

The project includes automated unit and API tests.

Run:

```bash
python -m pytest -v
```

Current result:

```text
5 passed
```

Tests cover:

- FastAPI health endpoint
- Data-quality scan endpoint
- Quality-analysis endpoint
- Quality-score calculation
- Governance-rule validation

Example:

```text
test_health_endpoint PASSED
test_quality_scan_endpoint PASSED
test_quality_analyze_endpoint PASSED
test_quality_scan PASSED
test_quality_rules_exist PASSED

5 passed
```

---

## 📁 Project Structure

```text
ai-data-quality-governance-platform/
│
├── app/
│   ├── data/
│   │   ├── generate_transactions.py
│   │   └── transactions.csv
│   │
│   ├── ai_analyzer.py
│   ├── database.py
│   ├── llm_service.py
│   ├── main.py
│   ├── models.py
│   ├── quality_engine.py
│   └── schemas.py
│
├── tests/
│   ├── test_api.py
│   └── test_quality_engine.py
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .dockerignore
├── .gitignore
└── README.md
```

---

## ⚙️ Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/meghashyamkomari-prog/ai-data-quality-governance-platform.git
```

Enter the project directory:

```bash
cd ai-data-quality-governance-platform
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment on Windows

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```text
DATABASE_URL=your_postgresql_connection_string
OPENAI_API_KEY=your_openai_api_key
```

Never commit `.env` to source control.

### 6. Start FastAPI

```bash
python -m uvicorn app.main:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

## 🔐 Security

Secrets and local development files are excluded from source control through `.gitignore`.

Never commit:

- `.env`
- OpenAI API keys
- Database passwords
- Production credentials
- Virtual environments

Environment-specific secrets should be injected at runtime.

---

## 🔮 Future Improvements

Potential extensions include:

- Dataset upload API
- Configurable governance rules
- Schema-drift detection
- Historical quality-trend dashboard
- Rule configuration stored in PostgreSQL
- Role-based access control
- HIGH-severity failure alerts
- CI/CD using GitHub Actions
- Cloud deployment
- Automated remediation workflows
- LLM response persistence
- LLM evaluation and observability
- Data-quality SLA monitoring
- Additional dataset connectors

---

## 💼 Skills Demonstrated

This project demonstrates practical experience with:

- Data Quality Engineering
- Data Governance
- Python
- Pandas
- FastAPI
- REST API Development
- PostgreSQL
- SQLAlchemy
- Docker
- Docker Compose
- Automated Testing
- Pytest
- API Testing
- LLM Integration
- Grounded AI Workflows
- Root-Cause Analysis
- Remediation Recommendations
- Data Platform Architecture

---

## 👤 Author

**Meghashyam Komari**

Data Engineer | AWS Certified | Python | PySpark | Spark | Airflow | SQL

GitHub: `meghashyamkomari-prog`

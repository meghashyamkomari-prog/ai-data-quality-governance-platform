from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal, engine, Base
from app.models import ScanResult
from app.quality_engine import run_quality_checks
from app.llm_service import generate_explanation
from app.ai_analyzer import analyze_quality_issues

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Data Quality & Governance Platform",
    description="API for automated data quality validation and AI-assisted analysis",
    version="1.0.0"
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {
        "status": "running",
        "message": "AI Data Quality & Governance Platform"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/quality/scan")
def scan_data_quality(db: Session = Depends(get_db)):
    results = run_quality_checks("app/data/transactions.csv")

    scan = ScanResult(
        dataset=results["dataset"],
        total_records=results["total_records"],
        quality_score=results["quality_score"],
        overall_status=results["overall_status"],
        total_issues=results["total_issues"]
    )

    db.add(scan)
    db.commit()
    db.refresh(scan)

    return {
        "scan_id": scan.id,
        **results
    }


@app.get("/quality/history")
def get_scan_history(db: Session = Depends(get_db)):
    scans = (
        db.query(ScanResult)
        .order_by(ScanResult.created_at.desc())
        .all()
    )

    return scans


@app.get("/quality/explain")
def explain_quality():
    results = run_quality_checks("app/data/transactions.csv")
    explanation = generate_explanation(results)

    return {
        "dataset": results["dataset"],
        "quality_score": results["quality_score"],
        "overall_status": results["overall_status"],
        "total_issues": results["total_issues"],
        "explanation": explanation
    }


@app.get("/quality/analyze")
def analyze_quality():
    results = run_quality_checks("app/data/transactions.csv")
    analysis = analyze_quality_issues(results)

    return {
        "dataset": results["dataset"],
        "quality_score": results["quality_score"],
        "overall_status": results["overall_status"],
        "analysis": analysis
    }
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.models.loan_application import LoanApplication

def test_create_loan_application(client: TestClient, session: Session):
    response = client.post(
        "/loan-applications/",
        json={
            "applicant_name": "Test Applicant",
            "credit_score": 750,
            "annual_income": 60000.0,
            "existing_loan_payments": 500.0
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["applicant_name"] == "Test Applicant"
    assert data["credit_score"] == 750
    assert data["annual_income"] == 60000.0
    assert data["existing_loan_payments"] == 500.0
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data

    # Verify the application is in the database
    application = session.query(LoanApplication).filter(LoanApplication.id == data["id"]).first()
    assert application is not None
    assert application.applicant_name == "Test Applicant"

from sqlalchemy import Column, Integer, String, Float, DateTime, func
from app.core.database import Base

class LoanApplication(Base):
    __tablename__ = "loan_applications"

    id = Column(Integer, primary_key=True, index=True)
    applicant_name = Column(String, index=True)
    credit_score = Column(Integer)
    annual_income = Column(Float)
    existing_loan_payments = Column(Float)
    dti_ratio = Column(Float, nullable=True) # Debt-to-Income Ratio
    decision_recommendation = Column(String, nullable=True) # Approve, Review Manually, Decline
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

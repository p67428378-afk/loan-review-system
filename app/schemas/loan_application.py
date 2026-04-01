from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class LoanApplicationBase(BaseModel):
    applicant_name: str = Field(..., example="John Doe")
    credit_score: int = Field(..., example=750)
    annual_income: float = Field(..., example=60000.0)
    existing_loan_payments: float = Field(..., example=500.0)

class LoanApplicationCreate(LoanApplicationBase):
    pass

class LoanApplicationUpdate(LoanApplicationBase):
    credit_score: Optional[int] = None
    annual_income: Optional[float] = None
    existing_loan_payments: Optional[float] = None

class LoanApplicationInDB(LoanApplicationBase):
    id: int
    dti_ratio: Optional[float] = None
    decision_recommendation: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

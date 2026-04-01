from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models.loan_application import LoanApplication
from app.schemas.loan_application import LoanApplicationCreate, LoanApplicationInDB

router = APIRouter(
    prefix="/loan-applications",
    tags=["loan-applications"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=LoanApplicationInDB)
def create_loan_application(
    application: LoanApplicationCreate,
    db: Session = Depends(get_db)
):
    db_application = LoanApplication(**application.model_dump())
    db.add(db_application)
    db.commit()
    db.refresh(db_application)
    return db_application

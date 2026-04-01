from fastapi import FastAPI
from app.core.database import engine, Base
from app.api.endpoints import loan_applications

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(loan_applications.router)


from fastapi import FastAPI
from app.database import Base, engine
from app import models
from app.routes import router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Student Admission Management API",
    description="REST API for managing student admission records using FastAPI and SQLite",
    version="1.0.0"
)

app.include_router(router)



@app.get("/")
def home():
    return {
        "message": "Welcome to Student Admission Management API",
        "status": "Application is running successfully"
    }


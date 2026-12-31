from fastapi import FastAPI
from app.core.config import settings
app = FastAPI(title=settings.app_name)
@app.get("/")
async def home():
    return {"message": "Welcome to the Job Tracker API!"}
@app.get("/health")
async def health_check():
    return {"status": "healthy"}
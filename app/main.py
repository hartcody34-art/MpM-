import os
from fastapi import FastAPI

app = FastAPI(title="MPM API", version="0.1.0")

@app.get("/")
def root():
    return {"message": "MPM API is running"}

@app.get("/health")
def health():
    return {
        "status": "ok",
        "has_db": bool(os.getenv("DATABASE_URL")),
        "has_sportsdata_key": bool(os.getenv("SPORTSDATA_API_KEY")),
        "hca_cap": os.getenv("HCA_CAP", "2.0"),
    }

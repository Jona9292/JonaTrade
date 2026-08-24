from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="SMC Futures Scanner",
    description="Backend du scanner institutionnel Futures",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "status": "online",
        "name": "SMC Futures Scanner",
        "version": "1.0.0",
        "message": "Backend opérationnel"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

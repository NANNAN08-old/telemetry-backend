import logging
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.db import SessionLocal, engine
from app.models import Base, Telemetry
from app.schemas import TelemetryCreate

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="Telemetry Backend MVP")

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/health")
def health():
    return {"status": "OK"}

@app.post("/telemetry")
def ingest(data: TelemetryCreate, db: Session = Depends(get_db)):
    row = Telemetry(**data.model_dump())
    db.add(row)
    db.commit()
    logging.info(f"Telemetry received from device_id={data.device_id}")
    return {"status": "stored", "id": row.id}

@app.get("/telemetry/{device_id}")
def get_telemetry(device_id: str, db: Session = Depends(get_db)):
    rows = db.query(Telemetry).filter(Telemetry.device_id == device_id).order_by(Telemetry.timestamp.desc()).limit(100).all()
    return [
        {
            "id": r.id,
            "device_id": r.device_id,
            "temperature": r.temperature,
            "status": r.status,
            "timestamp": r.timestamp,
        }
        for r in rows
    ]
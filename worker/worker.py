import time
import logging
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.db import SessionLocal
from app.models import Telemetry

logging.basicConfig(level=logging.INFO)

def run_worker():
    while True:
        db: Session = SessionLocal()
        try:
            avg_temp = db.query(func.avg(Telemetry.temperature)).scalar()
            cnt = db.query(func.count(Telemetry.id)).scalar()
            if cnt and avg_temp is not None:
                logging.info(f"[worker] count={cnt}, avg_temp={avg_temp:.2f}")
            else:
                logging.info("[worker] no data yet")
        finally:
            db.close()

        time.sleep(10)

if __name__ == "__main__":
    run_worker()
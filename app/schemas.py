from pydantic import BaseModel
from datetime import datetime

class TelemetryCreate(BaseModel):
    device_id: str
    temperature: float
    status: str
    timestamp: datetime
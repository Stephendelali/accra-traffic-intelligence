from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime

class TrafficIncidentCreate(BaseModel):
    incident_id: str
    icon_category: Optional[int] = None
    magnitude_of_delay: Optional[int] = None
    delay_seconds: Optional[int] = None
    delay_minutes: Optional[float] = None
    length_meters: Optional[float] = None
    length_km: Optional[float] = None
    from_location: Optional[str] = None
    to_location: Optional[str] = None
    road_numbers: Optional[Any] = None
    event_description: Optional[str] = None
    event_code: Optional[int] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    coordinates: Optional[Any] = None

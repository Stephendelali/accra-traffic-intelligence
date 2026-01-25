from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db, test_connection
from app.schemas import TrafficIncidentCreate
from app.models import TrafficIncident

app = FastAPI(title="Accra Traffic Intelligence API")


@app.on_event("startup")
def startup():
    # Optional: test DB connection on startup
    test_connection()


@app.post("/traffic/incidents", status_code=201)
def create_traffic_incident(
    payload: TrafficIncidentCreate,
    db: Session = Depends(get_db)
):
    # Check for duplicate incident_id
    existing = db.query(TrafficIncident).filter(
        TrafficIncident.incident_id == payload.incident_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Incident with this incident_id already exists"
        )

    incident = TrafficIncident(**payload.dict())

    db.add(incident)
    db.commit()
    db.refresh(incident)

    return {
        "message": "Traffic incident saved successfully ✅",
        "incident": incident.to_dict()
    }

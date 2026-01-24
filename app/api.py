from fastapi import FastAPI
from app.traffic import get_traffic_incidents

app = FastAPI(title="Accra Traffic Intelligence API")

@app.get("/")
def root():
    return {"status": "API running 🚦"}

@app.get("/incidents")
def fetch_incidents():
    # Accra bounding box
    SW_LAT, SW_LON = 5.50, -0.30
    NE_LAT, NE_LON = 5.70, -0.05
    
    data = get_traffic_incidents(SW_LAT, SW_LON, NE_LAT, NE_LON)
    return data

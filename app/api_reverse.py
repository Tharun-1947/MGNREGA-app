from fastapi import APIRouter, Query
from geopy.geocoders import Nominatim
from sqlalchemy.orm import Session
from fastapi import Depends
from .database import SessionLocal
from . import models

router = APIRouter()

geolocator = Nominatim(user_agent="mgnrega-app")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/reverse")
def reverse_geocode(
    lat: float = Query(...),
    lon: float = Query(...),
    db: Session = Depends(get_db)
):
    location = geolocator.reverse((lat, lon), language="en")

    if not location:
        return {"district_id": None}

    addr = location.raw.get("address", {})
    district_name = addr.get("county") or addr.get("state_district") or addr.get("district")

    if not district_name:
        return {"district_id": None}

    district_name = district_name.strip()

    row = db.query(models.District).filter(models.District.district_name == district_name).first()

    if row:
        return {"district_id": row.id, "district_name": district_name}

    return {"district_id": None}

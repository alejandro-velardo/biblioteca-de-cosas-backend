from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Location
from app.schemas import LocationCreate, LocationRead

router = APIRouter()

# Dependencia para la sesión
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -----------------------
# READ ALL
# -----------------------
@router.get("/", response_model=list[LocationRead])
def list_locations(db: Session = Depends(get_db)):
    return db.query(Location).all()

# -----------------------
# READ ONE
# -----------------------
@router.get("/{location_id}", response_model=LocationRead)
def get_location(location_id: int, db: Session = Depends(get_db)):
    db_loc = db.query(Location).filter(Location.id == location_id).first()
    if not db_loc:
        raise HTTPException(status_code=404, detail="Location not found")
    return db_loc

# -----------------------
# CREATE
# -----------------------
@router.post("/", response_model=LocationRead)
def create_location(location: LocationCreate, db: Session = Depends(get_db)):
    db_loc = Location(**location.dict())
    db.add(db_loc)
    db.commit()
    db.refresh(db_loc)
    return db_loc

# -----------------------
# UPDATE
# -----------------------
@router.put("/{location_id}", response_model=LocationRead)
def update_location(location_id: int, location: LocationCreate, db: Session = Depends(get_db)):
    db_loc = db.query(Location).filter(Location.id == location_id).first()
    if not db_loc:
        raise HTTPException(status_code=404, detail="Location not found")

    db_loc.name = location.name
    db_loc.latitude = location.latitude
    db_loc.longitude = location.longitude

    db.commit()
    db.refresh(db_loc)
    return db_loc

# -----------------------
# DELETE
# -----------------------
@router.delete("/{location_id}", response_model=dict)
def delete_location(location_id: int, db: Session = Depends(get_db)):
    db_loc = db.query(Location).filter(Location.id == location_id).first()
    if not db_loc:
        raise HTTPException(status_code=404, detail="Location not found")

    db.delete(db_loc)
    db.commit()
    return {"message": f"Location {location_id} deleted"}

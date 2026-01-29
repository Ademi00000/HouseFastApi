from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from house_app.database.models import District, City
from house_app.database.schema import DistrictInputSchema, DistrictOutSchema
from house_app.database.db import SessionLocal

district_router = APIRouter(prefix="/district", tags=["District"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE
@district_router.post("/", response_model=DistrictOutSchema)
def create_district(district: DistrictInputSchema, db: Session = Depends(get_db)):
    # City бар-жогун текшеребиз
    city = db.query(City).filter(City.id == district.city_id).first()
    if not city:
        raise HTTPException(status_code=400, detail="City табылган жок")

    district_db = District(**district.model_dump())
    db.add(district_db)
    db.commit()
    db.refresh(district_db)
    return district_db


# LIST
@district_router.get("/", response_model=List[DistrictOutSchema])
def list_districts(db: Session = Depends(get_db)):
    return db.query(District).all()


# DETAIL
@district_router.get("/{district_id}", response_model=DistrictOutSchema)
def detail_district(district_id: int, db: Session = Depends(get_db)):
    district_db = db.query(District).filter(District.id == district_id).first()
    if not district_db:
        raise HTTPException(status_code=404, detail="District табылган жок")
    return district_db


# UPDATE
@district_router.put("/{district_id}", response_model=DistrictOutSchema)
def update_district(
    district_id: int,
    district: DistrictInputSchema,
    db: Session = Depends(get_db),
):
    district_db = db.query(District).filter(District.id == district_id).first()
    if not district_db:
        raise HTTPException(status_code=404, detail="District табылган жок")

    city = db.query(City).filter(City.id == district.city_id).first()
    if not city:
        raise HTTPException(status_code=400, detail="City табылган жок")

    for key, value in district.model_dump().items():
        setattr(district_db, key, value)

    db.commit()
    db.refresh(district_db)
    return district_db


# DELETE
@district_router.delete("/{district_id}")
def delete_district(district_id: int, db: Session = Depends(get_db)):
    district_db = db.query(District).filter(District.id == district_id).first()
    if not district_db:
        raise HTTPException(status_code=404, detail="District табылган жок")

    db.delete(district_db)
    db.commit()
    return {"message": "District ийгиликтүү өчүрүлдү"}

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from house_app.database.models import Region
from house_app.database.schema import RegionInputSchema, RegionOutSchema
from house_app.database.db import SessionLocal

region_router = APIRouter(prefix="/region", tags=["Region"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@region_router.post("/", response_model=RegionOutSchema)
def create_region(region: RegionInputSchema, db: Session = Depends(get_db)):
    region_db = Region(**region.dict())
    db.add(region_db)
    db.commit()
    db.refresh(region_db)
    return region_db

@region_router.get("/", response_model=List[RegionOutSchema])
def list_regions(db: Session = Depends(get_db)):
    return db.query(Region).all()

@region_router.get("/{region_id}", response_model=RegionOutSchema)
def detail_region(region_id: int, db: Session = Depends(get_db)):
    region_db = db.query(Region).filter(Region.id == region_id).first()
    if not region_db:
        raise HTTPException(400, "Region табылган жок")
    return region_db

@region_router.put("/{region_id}", response_model=RegionOutSchema)
def update_region(region_id: int, region: RegionInputSchema, db: Session = Depends(get_db)):
    region_db = db.query(Region).filter(Region.id == region_id).first()
    if not region_db:
        raise HTTPException(400, "Region табылган жок")

    for key, value in region.dict().items():
        setattr(region_db, key, value)

    db.commit()
    db.refresh(region_db)
    return region_db

@region_router.delete("/{region_id}")
def delete_region(region_id: int, db: Session = Depends(get_db)):
    region_db = db.query(Region).filter(Region.id == region_id).first()
    if not region_db:
        raise HTTPException(400, "Region табылган жок")

    db.delete(region_db)
    db.commit()
    return {"message": "Region өчүрүлдү"}

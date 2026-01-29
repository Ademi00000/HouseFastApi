from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from house_app.database.models import Property
from house_app.database.schema import PropertyInputSchema, PropertyOutSchema
from house_app.database.db import SessionLocal

property_router = APIRouter(prefix="/property", tags=["Property"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@property_router.post("/", response_model=PropertyOutSchema)
def create_property(prop: PropertyInputSchema, db: Session = Depends(get_db)):
    prop_db = Property(**prop.dict())
    db.add(prop_db)
    db.commit()
    db.refresh(prop_db)
    return prop_db

@property_router.get("/", response_model=List[PropertyOutSchema])
def list_properties(db: Session = Depends(get_db)):
    return db.query(Property).all()

@property_router.get("/{property_id}", response_model=PropertyOutSchema)
def detail_property(property_id: int, db: Session = Depends(get_db)):
    prop_db = db.query(Property).filter(Property.id == property_id).first()
    if not prop_db:
        raise HTTPException(400, "Property табылган жок")
    return prop_db

@property_router.put("/{property_id}", response_model=PropertyOutSchema)
def update_property(property_id: int, prop: PropertyInputSchema, db: Session = Depends(get_db)):
    prop_db = db.query(Property).filter(Property.id == property_id).first()
    if not prop_db:
        raise HTTPException(400, "Property табылган жок")

    for key, value in prop.dict().items():
        setattr(prop_db, key, value)

    db.commit()
    db.refresh(prop_db)
    return prop_db

@property_router.delete("/{property_id}")
def delete_property(property_id: int, db: Session = Depends(get_db)):
    prop_db = db.query(Property).filter(Property.id == property_id).first()
    if not prop_db:
        raise HTTPException(400, "Property табылган жок")

    db.delete(prop_db)
    db.commit()
    return {"message": "Property өчүрүлдү"}

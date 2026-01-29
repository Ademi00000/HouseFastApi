from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from house_app.database.models import PropertyImage
from house_app.database.schema import PropertyImageInputSchema, PropertyImageOutSchema
from house_app.database.db import SessionLocal

property_image_router = APIRouter(prefix="/property-image", tags=["PropertyImage"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@property_image_router.post("/", response_model=PropertyImageOutSchema)
def create_property_image(img: PropertyImageInputSchema, db: Session = Depends(get_db)):
    img_db = PropertyImage(**img.dict())
    db.add(img_db)
    db.commit()
    db.refresh(img_db)
    return img_db

@property_image_router.get("/", response_model=List[PropertyImageOutSchema])
def list_property_images(db: Session = Depends(get_db)):
    return db.query(PropertyImage).all()

@property_image_router.get("/{image_id}", response_model=PropertyImageOutSchema)
def detail_property_image(image_id: int, db: Session = Depends(get_db)):
    img_db = db.query(PropertyImage).filter(PropertyImage.id == image_id).first()
    if not img_db:
        raise HTTPException(400, "PropertyImage табылган жок")
    return img_db

@property_image_router.put("/{image_id}", response_model=PropertyImageOutSchema)
def update_property_image(image_id: int, img: PropertyImageInputSchema, db: Session = Depends(get_db)):
    img_db = db.query(PropertyImage).filter(PropertyImage.id == image_id).first()
    if not img_db:
        raise HTTPException(400, "PropertyImage табылган жок")

    for key, value in img.dict().items():
        setattr(img_db, key, value)

    db.commit()
    db.refresh(img_db)
    return img_db

@property_image_router.delete("/{image_id}")
def delete_property_image(image_id: int, db: Session = Depends(get_db)):
    img_db = db.query(PropertyImage).filter(PropertyImage.id == image_id).first()
    if not img_db:
        raise HTTPException(400, "PropertyImage табылган жок")

    db.delete(img_db)
    db.commit()
    return {"message": "PropertyImage өчүрүлдү"}

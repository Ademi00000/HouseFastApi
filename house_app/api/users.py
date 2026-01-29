from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from house_app.database.models import UserProfile
from house_app.database.schema import UserProfileInputSchema, UserProfileOutSchema, UserLoginSchema
from house_app.database.db import SessionLocal

user_router = APIRouter(prefix="/user", tags=["UserProfile"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def hash_password(password: str) -> str:
    # TODO: passlib/bcrypt колдон
    return password + "_hashed"

def verify_password(password: str, hashed: str) -> bool:
    return hash_password(password) == hashed


@user_router.post("/", response_model=UserProfileOutSchema)
def create_user(user: UserProfileInputSchema, db: Session = Depends(get_db)):

    exists = db.query(UserProfile).filter(UserProfile.username == user.username).first()
    if exists:
        raise HTTPException(status_code=400, detail="Бул username бар экен")


    data = user.dict(exclude={"password", "hash_password"})
    user_db = UserProfile(**data)

    user_db.hash_password = hash_password(user.password)

    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db


@user_router.post("/login", response_model=UserProfileOutSchema)
def login(data: UserLoginSchema, db: Session = Depends(get_db)):
    user = db.query(UserProfile).filter(UserProfile.username == data.username).first()
    if not user:
        raise HTTPException(status_code=400, detail="Туура эмес маалымат")

    if not verify_password(data.password, user.hash_password):
        raise HTTPException(status_code=400, detail="Туура эмес маалымат")

    return user


@user_router.get("/", response_model=List[UserProfileOutSchema])
def list_users(db: Session = Depends(get_db)):
    return db.query(UserProfile).all()

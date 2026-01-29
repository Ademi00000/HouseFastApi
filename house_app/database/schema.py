from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age:int
    password: str
    phone_number: Optional[str] = None
    user_image: Optional[str] = None

    created_date: datetime

    model_config = {"from_attributes": True}



class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    user_image: str
    age: int
    phone_number: Optional[str] = None
    user_image: Optional[str] = None

class RefreshTokenOutSchema(BaseModel):
    id: int
    user_id: int
    token: str
    created_date: datetime


class UserLoginSchema(BaseModel):
    username: str
    hash_password: str


class RegionOutSchema(BaseModel):
    id: int
    region_name: str
    region_image: Optional[str] = None

    model_config = {"from_attributes": True}


class RegionInputSchema(BaseModel):
    region_name: str
    region_image: Optional[str] = None



class CityOutSchema(BaseModel):
    id: int
    city_name: str
    city_image: Optional[str] = None
    region_id: int

    model_config = {"from_attributes": True}


class CityInputSchema(BaseModel):
    city_name: str
    city_image: Optional[str] = None
    region_id: int



class DistrictOutSchema(BaseModel):
    id: int
    district_name: str
    district_image: Optional[str] = None
    city_id: int

    model_config = {"from_attributes": True}


class DistrictInputSchema(BaseModel):
    district_name: str
    district_image: Optional[str] = None
    city_id: int


class PropertyOutSchema(BaseModel):
    id: int
    title: str
    description:str
    address: str
    price: int
    area: Optional[int] = None

    region_id: int
    city_id: int
    district_id: int
    owner_id: int

    created_date: Optional[datetime] = None

    model_config = {"from_attributes": True}


class PropertyInputSchema(BaseModel):
    title: str
    description: Optional[str] = None
    address: str
    price: int
    area: Optional[int] = None

    region_id: int
    city_id: int
    district_id: int
    owner_id: int


class PropertyImageOutSchema(BaseModel):
    id: int
    image: str
    property_id: int

    model_config = {"from_attributes": True}


class PropertyImageInputSchema(BaseModel):
    image: str
    property_id: int


class ReviewOutSchema(BaseModel):
    id: int
    rating: int
    text: str
    user_id: int
    property_id: int

    model_config = {"from_attributes": True}


class ReviewInputSchema(BaseModel):
    rating: int
    text: str
    user_id: int
    property_id: int



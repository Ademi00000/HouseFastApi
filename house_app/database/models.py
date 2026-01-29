from .db import Base
from sqlalchemy import Integer, String, Enum, DateTime, ForeignKey, Text, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import datetime, date

class RoleChoices(str, PyEnum):
    seller = 'seller'
    buyer = 'buyer'

class PropertyChoices(str, PyEnum):
    Communal_apartment = 'Communal_apartment'
    Penthouse = 'Penthouse'
    Studio_apartment = 'Studio_apartment'
    Room = 'Room'
    Apartment = 'Apartment'
    Villa = 'Villa'
    Cottage = 'Cottage'
    Country_house = 'Country_house'
    House = 'House'

class ConditionChoices(str, PyEnum):
    Euro_renovation = 'Euro_renovation'
    Needs_renovation = 'Needs_renovation'
    Designer_renovation = 'Designer_renovation'
    Luxury = 'Luxury'
    After_renovation = 'After_renovation'
    In_good_condition = 'In_good_condition'





class UserProfile(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(60), unique=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))
    user_image : Mapped[str] = mapped_column(nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String)
    date_registered: Mapped[date] = mapped_column(Date, default=date.today)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.buyer)
    email: Mapped[str] = mapped_column(String, unique=True)
    hashed_password: Mapped[str] = mapped_column(String, nullable=False)

    user: Mapped[List['Property']] = relationship('Property', back_populates='user',
                                                  cascade='all, delete-orphan')
    user_token: Mapped[List['RefreshToken']] = relationship(back_populates='token_user',
                                                            cascade='all, delete-orphan')



class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    token_user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_token')
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    def str(self):
        return f'{self.token_user}'


class Region(Base):
    __tablename__ = 'region'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    region_name: Mapped[str] = mapped_column(String(30))
    citys: Mapped[List['City']] = relationship('City', back_populates='region',
                                               cascade='all, delete-orphan')
    propertys: Mapped[List['Property']] = relationship('Property', back_populates='region',
                                                       cascade='all, delete-orphan')

class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String(30))
    region_id: Mapped[int] = mapped_column(ForeignKey('region.id'))
    region: Mapped[Region] = relationship(Region, back_populates='citys')
    districts: Mapped[List['District']] = relationship('District', back_populates='city',
                                                       cascade='all, delete-orphan')
    cityss: Mapped[List['Property']] = relationship('Property', back_populates='city',
                                                    cascade='all, delete-orphan')

class District(Base):
    __tablename__ = 'district'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    district_name: Mapped[str] = mapped_column(String(30))
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))
    city: Mapped[City] = relationship(City, back_populates='districts')
    districtts: Mapped[List['Property']] = relationship('Property', back_populates='district',
                                                        cascade='all, delete-orphan')


class Property(Base):
    __tablename__ = 'property'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(Text)
    description: Mapped[str] = mapped_column(Text)
    property_type: Mapped[PropertyChoices] = mapped_column(Enum(PropertyChoices), default=PropertyChoices.Apartment)
    address_name: Mapped[str] = mapped_column(String)
    price: Mapped[int] = mapped_column(Integer)
    room_number: Mapped[int] = mapped_column(Integer)
    floor: Mapped[int] = mapped_column(Integer)
    total_floors: Mapped[int] = mapped_column(Integer)
    condition: Mapped[ConditionChoices] = mapped_column(Enum(ConditionChoices))
    documents: Mapped[str] = mapped_column(String)

    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user')

    region_id: Mapped[int] = mapped_column(ForeignKey('region.id'))
    region: Mapped[Region] = relationship(Region, back_populates='propertys')

    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))
    city: Mapped[City] = relationship(City, back_populates='cityss')

    district_id: Mapped[int] = mapped_column(ForeignKey('district.id'))
    district: Mapped[District] = relationship(District, back_populates='districtts')

    property_images: Mapped[List['PropertyImage']] = relationship(
        'PropertyImage', back_populates='property', cascade='all, delete-orphan')


class PropertyImage(Base):
    __tablename__ = 'property_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)

    property_image: Mapped[str] = mapped_column(String)

    property_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    property: Mapped[Property] = relationship(Property, back_populates='property_images')


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    author: Mapped[str] = mapped_column(Text)
    seller: Mapped[str] = mapped_column(Text)
    rating: Mapped[int] = mapped_column(Integer)
    comment: Mapped[str] = mapped_column(Text)



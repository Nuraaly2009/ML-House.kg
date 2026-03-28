from mysite.database.db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Enum, Date, ForeignKey, DateTime, Text, Numeric, Float
from enum import Enum as PyEnum
from typing import Optional, List
from datetime import date, datetime


class RoleChoices(str, PyEnum):
    admin = "admin"
    seller = "seller"
    buyer = "buyer"


class Property_Type_Choices(str, PyEnum):
    apartment = "apartment"
    house = "house"
    land = "land"
    commercial = "commercial"


class Condition_Choices(str, PyEnum):
    new = "new"
    average = "average"
    good = "good"
    renovated = "renovated"



class UserProfile(Base):
    __tablename__ = 'profile'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String, unique=True)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.buyer)
    data_registered: Mapped[date] = mapped_column(Date, default=date.today())

    seller_user: Mapped[List['Property']] = relationship(back_populates='seller', cascade='all, delete-orphan')
    reviews_written: Mapped[List["Review"]] = relationship(foreign_keys="Review.author_id", back_populates="author")
    reviews_received: Mapped[List["Review"]] = relationship(foreign_keys="Review.seller_id", back_populates="seller")
    profile_token: Mapped[List["RefreshToken"]] = relationship(
        "RefreshToken",
        back_populates="token_user",
        cascade="all, delete-orphan"
    )

class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    token_user: Mapped[UserProfile] = relationship("UserProfile", back_populates='profile_token')
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

class Property(Base):

    __tablename__ = "properties"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title:Mapped[str] = mapped_column(String(50))
    description:Mapped[str] = mapped_column(Text, nullable=True)
    property_type: Mapped[Property_Type_Choices] = mapped_column(Enum(Property_Type_Choices))
    address: Mapped[str] = mapped_column(String(40))
    condition: Mapped[Condition_Choices] = mapped_column(Enum(Condition_Choices), nullable=True)
    images: Mapped[str] = mapped_column(String(255), nullable=True)
    documents: Mapped[str] = mapped_column(String(255), nullable=True)
    seller_id: Mapped[int] = mapped_column(ForeignKey("profile.id"))
    seller: Mapped['UserProfile'] = relationship('UserProfile', back_populates='seller_user')
    rooms: Mapped[int] = mapped_column(Integer)
    floor: Mapped[int] = mapped_column(Integer)
    total_floors: Mapped[int] = mapped_column(Integer)
    price: Mapped[float] = mapped_column(Numeric(10, 2), nullable=True)
    area: Mapped[float] = mapped_column(Float, nullable=True)

class Region(Base):
    __tablename__ = "regions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    region_name: Mapped[str] = mapped_column(String(50))
    cities: Mapped[List["City"]] = relationship(back_populates="region",  cascade='all, delete-orphan')

class City(Base):
    __tablename__ = "cities"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    region_id: Mapped[int] = mapped_column(Integer, ForeignKey("regions.id"))
    region: Mapped["Region"] = relationship(back_populates="cities")
    city_name: Mapped[str] = mapped_column(String(100))
    districts: Mapped[List["District"]] = relationship(back_populates="city", cascade='all, delete-orphan')

class District(Base):
    __tablename__ = "districts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    district_name: Mapped[str] = mapped_column(String(90))
    city_id: Mapped[int] = mapped_column(Integer, ForeignKey("cities.id"))
    city: Mapped["City"] = relationship(back_populates="districts")


class Review(Base):
    __tablename__ = "reviews"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    author_id: Mapped[int] = mapped_column(Integer, ForeignKey("profile.id"))
    seller_id: Mapped[int] = mapped_column(Integer, ForeignKey("profile.id"))
    rating: Mapped[int] = mapped_column(Integer)
    comment: Mapped[str] = mapped_column(Text)
    created_at:  Mapped[date] = mapped_column(Date, default=date.today())

    author: Mapped["UserProfile"] = relationship(foreign_keys=[author_id], back_populates="reviews_written")
    seller: Mapped["UserProfile"] = relationship(foreign_keys=[seller_id], back_populates="reviews_received")
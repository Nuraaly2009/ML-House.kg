from mysite.database.models import RoleChoices,Property_Type_Choices,Condition_Choices
from pydantic import BaseModel, Field
from typing import Optional
from datetime import date

class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    age: Optional[int] = None
    phone_number: Optional[str] = None
    role: RoleChoices = RoleChoices.buyer


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    age: Optional[int] = None
    phone_number: Optional[str] = None
    role: RoleChoices
    data_registered: date


class PropertyInputSchema(BaseModel):
    title: str
    description: Optional[str] = None
    property_type: Property_Type_Choices
    address: str
    condition: Optional[Condition_Choices] = None
    images: Optional[str] = None
    documents: Optional[str] = None
    rooms: int
    floor: int
    total_floors: int
    price: Optional[float] = None
    area: Optional[float] = None


class PropertyOutSchema(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    property_type: Property_Type_Choices
    address: str
    condition: Optional[Condition_Choices] = None
    images: Optional[str] = None
    documents: Optional[str] = None
    rooms: int
    floor: int
    total_floors: int
    price: Optional[float] = None
    area: Optional[float] = None
    seller_id: int


class RegionInputSchema(BaseModel):
    region_name: str


class RegionOutSchema(BaseModel):
    id: int
    region_name: str


class CityInputSchema(BaseModel):
    city_name: str
    region_id: int


class CityOutSchema(BaseModel):
    id: int
    city_name: str
    region_id: int


class DistrictInputSchema(BaseModel):
    district_name: str
    city_id: int


class DistrictOutSchema(BaseModel):
    id: int
    district_name: str
    city_id: int


class ReviewInputSchema(BaseModel):
    seller_id: int
    rating: int = Field(ge=1, le=5)
    comment: str


class ReviewOutSchema(BaseModel):
    id: int
    author_id: int
    seller_id: int
    rating: int
    comment: str
    created_at: date


class UserLoginShema(BaseModel):
    user_name:str
    password: str

class HouseSchema(BaseModel):
    GrLivArea:int
    YearBuilt:int
    GarageCars:int
    TotalBsmtSF:int
    FullBath:int
    OverallQual:int
    Neighborhood:str
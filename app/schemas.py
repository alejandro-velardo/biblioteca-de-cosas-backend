from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

# -----------------------
# User
# -----------------------
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

class UserRead(BaseModel):
    id: int
    name: str
    email: EmailStr
    is_active: bool
    role: Optional[str]
    points_balance: int
    created_at: datetime

    class Config:
        orm_mode = True

# -----------------------
# Category
# -----------------------
class CategoryCreate(BaseModel):
    name: str
    description: Optional[str] = None

class CategoryRead(BaseModel):
    id: int
    name: str
    description: Optional[str]

    class Config:
        orm_mode = True

# -----------------------
# Location
# -----------------------
class LocationCreate(BaseModel):
    name: str
    address: str
    latitude: float
    longitude: float

class LocationRead(BaseModel):
    id: int
    name: str
    address: str
    latitude: float
    longitude: float

    class Config:
        orm_mode = True

# -----------------------
# Item
# -----------------------
class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    category_id: int
    owner_id: int
    location_id: int
    points_cost: int
    is_available: Optional[bool] = True

class ItemRead(BaseModel):
    id: int
    name: str
    description: Optional[str]
    category_id: int
    owner_id: int
    location_id: int
    points_cost: int
    is_available: bool

    class Config:
        orm_mode = True

# -----------------------
# Loan
# -----------------------
class LoanCreate(BaseModel):
    item_id: int
    borrower_id: int
    start_date: Optional[datetime] = None

class LoanRead(BaseModel):
    id: int
    item_id: int
    borrower_id: int
    start_date: datetime
    end_date: Optional[datetime]
    status: str

    class Config:
        orm_mode = True

# -----------------------
# PointsTransaction
# -----------------------
class PointsTransactionCreate(BaseModel):
    user_id: int
    change: int
    reason: Optional[str] = None

class PointsTransactionRead(BaseModel):
    id: int
    user_id: int
    change: int
    reason: Optional[str]
    created_at: datetime

    class Config:
        orm_mode = True

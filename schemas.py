from pydantic import BaseModel, EmailStr, Field
from datetime import date
from typing import Optional


# ===========================
# User Schemas
# ===========================

class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True


# ===========================
# Member Schemas
# ===========================

class MemberCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str
    membership_type: str
    status: str


class MemberUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    membership_type: Optional[str] = None
    status: Optional[str] = None


class MemberResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    membership_type: str
    status: str

    class Config:
        from_attributes = True


# ===========================
# Subscription Schemas
# ===========================

class SubscriptionCreate(BaseModel):
    member_id: int
    plan_name: str
    start_date: date
    end_date: date
    amount: float = Field(gt=0)
    status: str


class SubscriptionUpdate(BaseModel):
    plan_name: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    amount: Optional[float] = Field(default=None, gt=0)
    status: Optional[str] = None


class SubscriptionResponse(BaseModel):
    id: int
    member_id: int
    plan_name: str
    start_date: date
    end_date: date
    amount: float
    status: str

    class Config:
        from_attributes = True


# ===========================
# Payment Schemas
# ===========================

class PaymentCreate(BaseModel):
    subscription_id: int
    amount: float = Field(gt=0)
    payment_date: date
    payment_method: str


class PaymentResponse(BaseModel):
    id: int
    subscription_id: int
    amount: float
    payment_date: date
    payment_method: str

    class Config:
        from_attributes = True
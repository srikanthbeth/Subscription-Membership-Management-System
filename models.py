from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


# ------------------------
# User Model
# ------------------------
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, nullable=False)


# ------------------------
# Member Model
# ------------------------
class Member(Base):
    __tablename__ = "members"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"), unique=True)

    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String, nullable=False)
    membership_type = Column(String, nullable=False)
    status = Column(String, nullable=False)

    user = relationship("User")

    subscriptions = relationship(
        "Subscription",
        back_populates="member",
        cascade="all, delete"
    )


# ------------------------
# Subscription Model
# ------------------------
class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, index=True)

    member_id = Column(Integer, ForeignKey("members.id"))

    plan_name = Column(String, nullable=False)

    start_date = Column(Date, nullable=False)

    end_date = Column(Date, nullable=False)

    amount = Column(Float, nullable=False)

    status = Column(String, nullable=False)

    member = relationship(
        "Member",
        back_populates="subscriptions"
    )

    payments = relationship(
        "Payment",
        back_populates="subscription",
        cascade="all, delete"
    )


# ------------------------
# Payment Model
# ------------------------
class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)

    subscription_id = Column(
        Integer,
        ForeignKey("subscriptions.id")
    )

    amount = Column(Float, nullable=False)

    payment_date = Column(Date, nullable=False)

    payment_method = Column(String, nullable=False)

    subscription = relationship(
        "Subscription",
        back_populates="payments"
    )
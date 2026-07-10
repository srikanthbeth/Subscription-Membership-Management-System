from sqlalchemy.orm import Session

import models
import schemas
from utils import hash_password, verify_password
from auth import create_access_token


# ==========================
# Register User
# ==========================

def register_user(db: Session, user: schemas.UserRegister):

    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if existing_user:
        return None

    new_user = models.User(
        name=user.name,
        email=user.email,
        hashed_password=hash_password(user.password),
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Automatically create Member record if role is Member
    if user.role == "Member":

        member = models.Member(
            user_id=new_user.id,
            name=user.name,
            email=user.email,
            phone="0000000000",
            membership_type="Basic",
            status="Active"
        )

        db.add(member)
        db.commit()

    return new_user


# ==========================
# Login User
# ==========================

def login_user(db: Session, user: schemas.UserLogin):

    db_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if db_user is None:
        return None

    if not verify_password(user.password, db_user.hashed_password):
        return None

    token = create_access_token(
        {
            "user_id": db_user.id,
            "role": db_user.role
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }
# ==========================
# Member CRUD Operations
# ==========================

def create_member(db: Session, member: schemas.MemberCreate):

    existing_member = db.query(models.Member).filter(
        models.Member.email == member.email
    ).first()

    if existing_member:
        return None

    new_member = models.Member(
        name=member.name,
        email=member.email,
        phone=member.phone,
        membership_type=member.membership_type,
        status=member.status
    )

    db.add(new_member)
    db.commit()
    db.refresh(new_member)

    return new_member


def get_members(db: Session):

    return db.query(models.Member).all()


def get_member(db: Session, member_id: int):

    return db.query(models.Member).filter(
        models.Member.id == member_id
    ).first()


def update_member(
    db: Session,
    member_id: int,
    member: schemas.MemberUpdate
):

    db_member = get_member(db, member_id)

    if db_member is None:
        return None

    update_data = member.model_dump(exclude_unset=True)

    if "email" in update_data:
        existing = db.query(models.Member).filter(
            models.Member.email == update_data["email"],
            models.Member.id != member_id
        ).first()

        if existing:
            return "email_exists"

    for key, value in update_data.items():
        setattr(db_member, key, value)

    db.commit()
    db.refresh(db_member)

    return db_member


def delete_member(db: Session, member_id: int):

    db_member = get_member(db, member_id)

    if db_member is None:
        return None

    db.delete(db_member)
    db.commit()

    return True
# ==========================
# Subscription CRUD
# ==========================

def create_subscription(db: Session, subscription: schemas.SubscriptionCreate):

    # Check member exists
    member = db.query(models.Member).filter(
        models.Member.id == subscription.member_id
    ).first()

    if member is None:
        return "member_not_found"

    # End date validation
    if subscription.end_date <= subscription.start_date:
        return "invalid_dates"

    # Only one active subscription
    if subscription.status == "Active":

        active = db.query(models.Subscription).filter(
            models.Subscription.member_id == subscription.member_id,
            models.Subscription.status == "Active"
        ).first()

        if active:
            return "active_exists"

    new_subscription = models.Subscription(
        member_id=subscription.member_id,
        plan_name=subscription.plan_name,
        start_date=subscription.start_date,
        end_date=subscription.end_date,
        amount=subscription.amount,
        status=subscription.status
    )

    db.add(new_subscription)
    db.commit()
    db.refresh(new_subscription)

    return new_subscription


def get_subscriptions(db: Session):
    return db.query(models.Subscription).all()


def get_subscription(db: Session, subscription_id: int):
    return db.query(models.Subscription).filter(
        models.Subscription.id == subscription_id
    ).first()


def update_subscription(
    db: Session,
    subscription_id: int,
    subscription: schemas.SubscriptionUpdate
):

    db_subscription = get_subscription(db, subscription_id)

    if db_subscription is None:
        return None

    # Expired subscriptions cannot be updated
    if db_subscription.status == "Expired":
        return "expired"

    update_data = subscription.model_dump(exclude_unset=True)

    start_date = update_data.get(
        "start_date",
        db_subscription.start_date
    )

    end_date = update_data.get(
        "end_date",
        db_subscription.end_date
    )

    if end_date <= start_date:
        return "invalid_dates"

    status = update_data.get(
        "status",
        db_subscription.status
    )

    if status == "Active":

        active = db.query(models.Subscription).filter(
            models.Subscription.member_id == db_subscription.member_id,
            models.Subscription.status == "Active",
            models.Subscription.id != subscription_id
        ).first()

        if active:
            return "active_exists"

    for key, value in update_data.items():
        setattr(db_subscription, key, value)

    db.commit()
    db.refresh(db_subscription)

    return db_subscription
# ==========================
# Payment CRUD
# ==========================

def create_payment(db: Session, payment: schemas.PaymentCreate):

    subscription = db.query(models.Subscription).filter(
        models.Subscription.id == payment.subscription_id
    ).first()

    if subscription is None:
        return None

    new_payment = models.Payment(
        subscription_id=payment.subscription_id,
        amount=payment.amount,
        payment_date=payment.payment_date,
        payment_method=payment.payment_method
    )

    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)

    return new_payment


def get_payments(db: Session):

    return db.query(models.Payment).all()


def get_member_payments(db: Session, member_id: int):

    return (
        db.query(models.Payment)
        .join(models.Subscription)
        .filter(models.Subscription.member_id == member_id)
        .all()
    )
# ==========================
# Reports & Search
# ==========================

from sqlalchemy import or_


def get_active_subscriptions(db: Session):

    return db.query(models.Subscription).filter(
        models.Subscription.status == "Active"
    ).all()


def search_members(db: Session, keyword: str):

    return db.query(models.Member).filter(
        or_(
            models.Member.name.ilike(f"%{keyword}%"),
            models.Member.email.ilike(f"%{keyword}%")
        )
    ).all()


def filter_subscriptions(db: Session, status: str):

    return db.query(models.Subscription).filter(
        models.Subscription.status == status
    ).all()


def get_subscriptions_with_pagination(
    db: Session,
    page: int,
    limit: int
):

    offset = (page - 1) * limit

    return db.query(models.Subscription).offset(offset).limit(limit).all()
def get_my_subscriptions(db: Session, user_id: int):

    member = db.query(models.Member).filter(
        models.Member.user_id == user_id
    ).first()

    if member is None:
        return []

    return db.query(models.Subscription).filter(
        models.Subscription.member_id == member.id
    ).all()
def get_my_payments(db: Session, user_id: int):

    member = db.query(models.Member).filter(
        models.Member.user_id == user_id
    ).first()

    if member is None:
        return []

    return (
        db.query(models.Payment)
        .join(models.Subscription)
        .filter(models.Subscription.member_id == member.id)
        .all()
    )
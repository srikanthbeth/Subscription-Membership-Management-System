from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas

from database import get_db
from dependencies import get_current_admin, get_current_user

router = APIRouter(
    prefix="/subscriptions",
    tags=["Subscriptions"]
)


# ==========================
# Create Subscription (Admin Only)
# ==========================
@router.post("/", response_model=schemas.SubscriptionResponse)
def create_subscription(
    subscription: schemas.SubscriptionCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    result = crud.create_subscription(db, subscription)

    if result == "member_not_found":
        raise HTTPException(
            status_code=404,
            detail="Member not found"
        )

    if result == "invalid_dates":
        raise HTTPException(
            status_code=400,
            detail="End date must be greater than start date"
        )

    if result == "active_exists":
        raise HTTPException(
            status_code=400,
            detail="Only one active subscription is allowed"
        )

    return result


# ==========================
# Get All Subscriptions (Admin Only)
# ==========================
@router.get("/", response_model=list[schemas.SubscriptionResponse])
def get_subscriptions(
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    return crud.get_subscriptions(db)


# ==========================
# Get Subscription by ID (Admin Only)
# ==========================
@router.get("/{subscription_id}", response_model=schemas.SubscriptionResponse)
def get_subscription(
    subscription_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    subscription = crud.get_subscription(
        db,
        subscription_id
    )

    if subscription is None:
        raise HTTPException(
            status_code=404,
            detail="Subscription not found"
        )

    return subscription


# ==========================
# Update Subscription (Admin Only)
# ==========================
@router.put("/{subscription_id}",
            response_model=schemas.SubscriptionResponse)
def update_subscription(
    subscription_id: int,
    subscription: schemas.SubscriptionUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    result = crud.update_subscription(
        db,
        subscription_id,
        subscription
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Subscription not found"
        )

    if result == "expired":
        raise HTTPException(
            status_code=400,
            detail="Expired subscriptions cannot be updated"
        )

    if result == "invalid_dates":
        raise HTTPException(
            status_code=400,
            detail="End date must be greater than start date"
        )

    if result == "active_exists":
        raise HTTPException(
            status_code=400,
            detail="Only one active subscription is allowed"
        )

    return result


# ==========================
# Logged-in Member - View Own Subscriptions
# ==========================
@router.get("/my", response_model=list[schemas.SubscriptionResponse])
def my_subscriptions(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return crud.get_my_subscriptions(
        db,
        current_user.id
    )
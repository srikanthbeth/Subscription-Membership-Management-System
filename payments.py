from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas

from database import get_db
from dependencies import get_current_admin, get_current_user

router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)


# ==========================
# Create Payment (Admin Only)
# ==========================
@router.post("/", response_model=schemas.PaymentResponse)
def create_payment(
    payment: schemas.PaymentCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    result = crud.create_payment(db, payment)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Subscription not found"
        )

    return result


# ==========================
# Get All Payments (Admin Only)
# ==========================
@router.get("/", response_model=list[schemas.PaymentResponse])
def get_payments(
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    return crud.get_payments(db)


# ==========================
# Logged-in Member - View Own Payments
# ==========================
@router.get("/my", response_model=list[schemas.PaymentResponse])
def my_payments(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return crud.get_my_payments(
        db,
        current_user.id
    )


# ==========================
# Admin - View Payments of Any Member
# ==========================
@router.get("/member/{member_id}", response_model=list[schemas.PaymentResponse])
def get_member_payments(
    member_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    return crud.get_member_payments(
        db,
        member_id
    )
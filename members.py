from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas

from database import get_db
from dependencies import get_current_admin

router = APIRouter(
    prefix="/members",
    tags=["Members"]
)


@router.post("/", response_model=schemas.MemberResponse)
def create_member(
    member: schemas.MemberCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    new_member = crud.create_member(db, member)

    if new_member is None:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    return new_member


@router.get("/", response_model=list[schemas.MemberResponse])
def get_members(
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    return crud.get_members(db)


@router.get("/{member_id}", response_model=schemas.MemberResponse)
def get_member(
    member_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    member = crud.get_member(db, member_id)

    if member is None:
        raise HTTPException(
            status_code=404,
            detail="Member not found"
        )

    return member


@router.put("/{member_id}", response_model=schemas.MemberResponse)
def update_member(
    member_id: int,
    member: schemas.MemberUpdate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    updated = crud.update_member(
        db,
        member_id,
        member
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Member not found"
        )

    if updated == "email_exists":
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    return updated


@router.delete("/{member_id}")
def delete_member(
    member_id: int,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    deleted = crud.delete_member(
        db,
        member_id
    )

    if deleted is None:
        raise HTTPException(
            status_code=404,
            detail="Member not found"
        )

    return {
        "message": "Member deleted successfully"
    }
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import crud
import schemas

from database import get_db
from dependencies import get_current_admin

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


# Active Subscriptions
@router.get("/active-subscriptions",
            response_model=list[schemas.SubscriptionResponse])
def active_subscriptions(
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    return crud.get_active_subscriptions(db)


# Search Members
@router.get("/search-members",
            response_model=list[schemas.MemberResponse])
def search_members(
    keyword: str,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    return crud.search_members(db, keyword)


# Filter Subscriptions
@router.get("/filter-subscriptions",
            response_model=list[schemas.SubscriptionResponse])
def filter_subscriptions(
    status: str,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    return crud.filter_subscriptions(db, status)


# Pagination
@router.get("/subscriptions",
            response_model=list[schemas.SubscriptionResponse])
def paginated_subscriptions(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):

    return crud.get_subscriptions_with_pagination(
        db,
        page,
        limit
    )
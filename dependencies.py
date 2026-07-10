from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from database import get_db
from auth import verify_token
import models

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):

    payload = verify_token(token)

    if payload is None:

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Token"
        )

    user = db.query(models.User).filter(
        models.User.id == payload.get("user_id")
    ).first()

    if user is None:

        raise HTTPException(
            status_code=401,
            detail="User Not Found"
        )

    return user


def get_current_admin(
    current_user: models.User = Depends(get_current_user)
):

    if current_user.role != "Admin":

        raise HTTPException(
            status_code=403,
            detail="Only Admin can perform this action."
        )

    return current_user
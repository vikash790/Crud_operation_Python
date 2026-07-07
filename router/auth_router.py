from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from auth_handler import oauth2_scheme

from database import get_db

from Schema.user_Schema import (
    UserCreate,
    UserResponse,
    UserLogin
)

from Services import auth_service

from auth_handler import (
    create_access_token,
    get_current_user
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=UserResponse
)
def register(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    return auth_service.create_user(
        db,
        user
    )


@router.post("/login")
def login(
    login_data: UserLogin,
    db: Session = Depends(get_db)
):

    user = auth_service.authenticate_user(
        db,
        login_data.username,
        login_data.password
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    token = create_access_token(
        data={
            "sub": user.username
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


@router.get("/me")
def get_me(
    current_user=Depends(get_current_user)
):

    return {
        "id": current_user.id,
        "username": current_user.username,
        "role": current_user.role
    }


@router.get("/test-token")
def test_token(
    current_user=Depends(get_current_user)
):
    return {
        "username": current_user.username
    }

@router.get("/debug-token")
def debug_token(
    token: str = Depends(oauth2_scheme)
):
    return {
        "token": token
    }
from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.auth import UserRegister, UserLogin
from app.schemas.token import Token
from app.services.auth_service import AuthService
from app.api.deps import get_current_user


router = APIRouter( prefix="/auth", tags=["Authentication"] )


@router.post("/register")
def register( data: UserRegister, db: Session = Depends(get_db) ):
    return AuthService.register(db, data)


@router.post("/login", response_model=Token)
def login( form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db) ):

    data = UserLogin( username=form_data.username, password=form_data.password )

    return AuthService.login(db, data)


@router.get("/me")
def me( current_user = Depends(get_current_user) ):
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "full_name": current_user.full_name
    }
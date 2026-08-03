from fastapi import APIRouter, Depends, Response
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.auth import UserLogin, Token
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login", response_model=Token)
def login(
    response: Response,
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    data = UserLogin(
        username=form_data.username,
        password=form_data.password
    )

    result = AuthService.login(db, data)

    # ذخیره توکن داخل کوکی
    response.set_cookie(
        key="access_token",
        value=result["access_token"],
        httponly=True,
        max_age=60 * 60 * 24 * 7,
        samesite="lax"
    )

    return result
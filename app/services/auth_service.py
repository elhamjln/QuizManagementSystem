from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.core.security import (
    get_password_hash,
    verify_password,
    create_access_token
)
from app.schemas.auth import UserRegister, UserLogin


class AuthService:

    @staticmethod
    def register(db: Session, data: UserRegister):

        if UserRepository.get_by_username(db, data.username):
            raise HTTPException( status_code=status.HTTP_400_BAD_REQUEST, detail="Username already exists" )

        if UserRepository.get_by_email(db, data.email):
            raise HTTPException( status_code=status.HTTP_400_BAD_REQUEST, detail="Email already exists" )

        user = User( full_name=data.full_name, username=data.username, email=data.email, password_hash=get_password_hash(data.password) )

        return UserRepository.create(db, user)

    @staticmethod
    def login(db: Session, data: UserLogin):

        user = UserRepository.get_by_username(db, data.username)

        if not user:
            raise HTTPException( status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials" )

        if not verify_password(data.password, user.password_hash):
            raise HTTPException( status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials" )

        token = create_access_token({"sub": user.username})

        return { "access_token": token, "token_type": "bearer" }
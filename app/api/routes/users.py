from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.user import User


router = APIRouter( prefix="/users", tags=["Users"] )


@router.get("/")
def get_users( db: Session = Depends(get_db) ):
    return db.query(User).all()


@router.get("/{user_id}")
def get_user( user_id: int, db: Session = Depends(get_db) ):

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user


@router.delete("/{user_id}")
def delete_user( user_id: int, db: Session = Depends(get_db) ):

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()

    return {"message": "User deleted"}
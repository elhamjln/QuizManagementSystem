from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.option import Option

router = APIRouter(prefix="/options", tags=["Options"])

@router.get("/")
def get_options(db: Session = Depends(get_db)):
    return db.query(Option).all()
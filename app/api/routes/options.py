
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.option import Option
from app.schemas.option import OptionPublic


router = APIRouter(prefix="/options", tags=["Options"])


@router.get("/", response_model=list[OptionPublic])
def get_options(db: Session = Depends(get_db)):
    return db.query(Option).all()

from datetime import datetime

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.contest import Contest
from app.api.deps import get_current_user


router = APIRouter(prefix="/contests", tags=["Contests"])


@router.post("/")
def create_contest( title: str, description: str, start_time: datetime, end_time: datetime, db: Session = Depends(get_db), current_user = Depends(get_current_user) ):

    contest = Contest( title=title, description=description, start_time=start_time, end_time=end_time, is_active=True, created_by=current_user.id )

    db.add(contest)
    db.commit()
    db.refresh(contest)

    return contest


@router.get("/")
def get_contests(db: Session = Depends(get_db)):
    return db.query(Contest).all()
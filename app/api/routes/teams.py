import random
import string
  
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
  
from app.database.session import get_db
from app.models.team import Team
 
router = APIRouter(prefix="/teams", tags=["Teams"])

def generate_invite_code(length: int = 8):
    return "".join(random.choices(string.ascii_uppercase + string.digits, k=length))

@router.post("/")
def create_team(name: str, db: Session = Depends(get_db)):
    existing = db.query(Team).filter(Team.name == name).first()

    if existing:
        raise HTTPException(status_code=400, detail="Team already exists")

    team = Team(name=name, invite_code=generate_invite_code())

    db.add(team)
    db.commit()
    db.refresh(team)
 
    return team
 
@router.get("/")
def get_teams(db: Session = Depends(get_db)):
    return db.query(Team).all()
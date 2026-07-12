from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.session import get_db
from app.models.submission import Submission
from app.models.team import Team

router = APIRouter(prefix="/leaderboard", tags=["Leaderboard"])

@router.get("/")
def get_leaderboard(db: Session = Depends(get_db)):
    results = (
        db.query(
            Team.id.label("team_id"),
            Team.name.label("team_name"),
            func.sum(Submission.score).label("total_score")
        )
        .join(Submission, Submission.team_id == Team.id)
        .group_by(Team.id, Team.name)
        .order_by(func.sum(Submission.score).desc())
        .all()
    )

    return [
        {
            "team_id": r.team_id,
            "team_name": r.team_name,
            "total_score": float(r.total_score or 0)
        }
        for r in results
    ]
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.submission import Submission
from app.models.question import Question
from app.models.option import Option
from app.models.team import Team
from app.api.deps import get_current_user


router = APIRouter(prefix="/submissions", tags=["Submissions"])


@router.post("/")
def submit_answer( team_id: int, question_id: int, selected_option_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user) ):

    team = db.query(Team).filter(Team.id == team_id).first()
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")

    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    option = db.query(Option).filter( Option.id == selected_option_id, Option.question_id == question_id ).first()

    if not option:
        raise HTTPException(status_code=404, detail="Option not found")

    is_correct = option.is_correct

    submission = Submission( team_id=team_id, question_id=question_id, answer=option.text, score=question.score if is_correct else 0, is_final=True )

    db.add(submission)
    db.commit()
    db.refresh(submission)

    return {
        "submission_id": submission.id,
        "answer": option.text,
        "is_correct": is_correct,
        "score": submission.score
    }


@router.get("/")
def get_submissions(db: Session = Depends(get_db)):
    return db.query(Submission).all()
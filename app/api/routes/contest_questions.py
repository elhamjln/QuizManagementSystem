from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.contest import Contest
from app.models.question import Question
from app.models.contest_question import ContestQuestion
from app.api.deps import get_current_user


router = APIRouter(prefix="/contest-questions", tags=["Contest Questions"])


@router.post("/")
def add_question_to_contest( contest_id: int, question_id: int, order: int = 1, db: Session = Depends(get_db), current_user = Depends(get_current_user) ):

    contest = db.query(Contest).filter(Contest.id == contest_id).first()
    if not contest:
        raise HTTPException(status_code=404, detail="Contest not found")

    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    exists = db.query(ContestQuestion).filter( ContestQuestion.contest_id == contest_id, ContestQuestion.question_id == question_id ).first()

    if exists:
        raise HTTPException(status_code=400, detail="Question already added to contest")

    cq = ContestQuestion( contest_id=contest_id, question_id=question_id, order=order )

    db.add(cq)
    db.commit()
    db.refresh(cq)

    return cq
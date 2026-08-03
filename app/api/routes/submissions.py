from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.submission import Submission
from app.models.question import Question
from app.models.option import Option
from app.models.team import Team
from app.models.submission_history import SubmissionHistory
from app.api.deps import get_current_user
from app.schemas.submission import SubmissionUpdate

router = APIRouter(prefix="/submissions", tags=["Submissions"])


@router.post("/")
def submit_answer(team_id: int, question_id: int, selected_option_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    team = db.query(Team).filter(Team.id == team_id).first()
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")

    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    option = db.query(Option).filter(Option.id == selected_option_id, Option.question_id == question_id).first()
    if not option:
        raise HTTPException(status_code=404, detail="Option not found")

    is_correct = option.is_correct

    submission = Submission(
        team_id=team_id,
        question_id=question_id,
        answer=option.text,
        score=question.score if is_correct else 0,
        is_final=True
    )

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


@router.put("/{submission_id}")
def update_submission(submission_id: int, data: SubmissionUpdate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    submission = db.query(Submission).filter(Submission.id == submission_id).first()
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")

    history = SubmissionHistory(
        submission_id=submission.id,
        previous_answer=submission.answer,
        previous_score=submission.score
    )
    db.add(history)

    if data.answer is not None:
        submission.answer = data.answer

    if data.score is not None:
        submission.score = data.score

    if data.is_final is not None:
        submission.is_final = data.is_final

    db.commit()
    db.refresh(submission)
    return submission


@router.delete("/{submission_id}")
def delete_submission(submission_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    submission = db.query(Submission).filter(Submission.id == submission_id).first()
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")

    db.delete(submission)
    db.commit()

    return {"message": "Submission deleted successfully"}
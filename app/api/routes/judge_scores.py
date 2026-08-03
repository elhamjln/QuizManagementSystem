from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.judge_score import JudgeScore
from app.models.submission import Submission
from app.schemas.judge_score import JudgeScoreCreate, JudgeScoreUpdate
from app.api.deps import get_current_user

router = APIRouter(prefix="/judge-scores", tags=["Judge Scores"])


@router.post("/")
def create_judge_score(data: JudgeScoreCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    submission = db.query(Submission).filter(Submission.id == data.submission_id).first()
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")

    judge_score = JudgeScore(
        submission_id=data.submission_id,
        judge_id=current_user.id,
        score=data.score,
        comment=data.comment
    )

    db.add(judge_score)
    submission.score += data.score
    db.commit()
    db.refresh(judge_score)
    return judge_score


@router.get("/")
def get_judge_scores(db: Session = Depends(get_db)):
    return db.query(JudgeScore).all()


@router.put("/{judge_score_id}")
def update_judge_score(judge_score_id: int, data: JudgeScoreUpdate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    judge_score = db.query(JudgeScore).filter(JudgeScore.id == judge_score_id).first()
    if not judge_score:
        raise HTTPException(status_code=404, detail="Judge score not found")

    submission = db.query(Submission).filter(Submission.id == judge_score.submission_id).first()

    if data.score is not None:
        submission.score -= judge_score.score
        submission.score += data.score
        judge_score.score = data.score

    if data.comment is not None:
        judge_score.comment = data.comment

    db.commit()
    db.refresh(judge_score)
    return judge_score


@router.delete("/{judge_score_id}")
def delete_judge_score(judge_score_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    judge_score = db.query(JudgeScore).filter(JudgeScore.id == judge_score_id).first()
    if not judge_score:
        raise HTTPException(status_code=404, detail="Judge score not found")

    submission = db.query(Submission).filter(Submission.id == judge_score.submission_id).first()
    submission.score -= judge_score.score

    db.delete(judge_score)
    db.commit()

    return {"message": "Judge score deleted successfully"}
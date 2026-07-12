from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.question import Question
from app.models.option import Option
from app.api.deps import get_current_user


router = APIRouter(prefix="/questions", tags=["Questions"])


@router.post("/")
def create_question( title: str, body: str, score: int, is_multiple_choice: bool = True, option1: str = "", option2: str = "", option3: str = "", option4: str = "", correct_option: int = 1, db: Session = Depends(get_db), current_user = Depends(get_current_user) ):

    question = Question( title=title, body=body, score=score, is_multiple_choice=is_multiple_choice, created_by=current_user.id )

    db.add(question)
    db.flush()

    options = [option1, option2, option3, option4]

    for index, text in enumerate(options, start=1):
        if text.strip():
            db.add( Option( question_id=question.id, text=text, is_correct=(index == correct_option) ) )

    db.commit()
    db.refresh(question)

    return question


@router.get("/")
def get_questions(db: Session = Depends(get_db)):
    return db.query(Question).all()
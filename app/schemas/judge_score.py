from pydantic import BaseModel
from typing import Optional


class JudgeScoreCreate(BaseModel):
    submission_id: int
    score: float
    comment: Optional[str] = None


class JudgeScoreUpdate(BaseModel):
    score: Optional[float] = None
    comment: Optional[str] = None
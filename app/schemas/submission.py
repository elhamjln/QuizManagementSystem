from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class SubmissionCreate(BaseModel):
    team_id: int
    question_id: int
    selected_option_id: int


class SubmissionUpdate(BaseModel):
    answer: Optional[str] = None
    score: Optional[float] = None
    is_final: Optional[bool] = None


class SubmissionResponse(BaseModel):
    id: int
    team_id: int
    question_id: int
    answer: Optional[str] = None
    score: float
    is_final: bool
    submitted_at: datetime

    class Config:
        from_attributes = True
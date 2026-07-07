from sqlalchemy import (
    Column,
    Integer,
    Text,
    ForeignKey,
    DateTime,
    Float,
    Boolean
)

from sqlalchemy.sql import func

from sqlalchemy.orm import relationship

from app.database.session import Base


class Submission(Base):

    __tablename__ = "submissions"

    id = Column(Integer, primary_key=True)

    team_id = Column(
        Integer,
        ForeignKey("teams.id"),
        nullable=False
    )

    question_id = Column(
        Integer,
        ForeignKey("questions.id"),
        nullable=False
    )

    answer = Column(Text)

    score = Column(Float, default=0)

    is_final = Column(Boolean, default=False)

    submitted_at = Column(
        DateTime,
        server_default=func.now()
    )

    team = relationship("Team")

    question = relationship("Question")

    histories = relationship(
        "SubmissionHistory",
        back_populates="submission",
        cascade="all, delete-orphan"
    )

    judge_scores = relationship(
        "JudgeScore",
        back_populates="submission",
        cascade="all, delete-orphan"
    )
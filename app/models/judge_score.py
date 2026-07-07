from sqlalchemy import (
    Column,
    Integer,
    Float,
    Text,
    DateTime,
    ForeignKey
)

from sqlalchemy.sql import func

from sqlalchemy.orm import relationship

from app.database.session import Base


class JudgeScore(Base):

    __tablename__ = "judge_scores"

    id = Column(Integer, primary_key=True)

    submission_id = Column(
        Integer,
        ForeignKey("submissions.id"),
        nullable=False
    )

    judge_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    score = Column(Float)

    comment = Column(Text)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    submission = relationship(
        "Submission",
        back_populates="judge_scores"
    )

    judge = relationship("User")
from sqlalchemy import (
    Column,
    Integer,
    Text,
    DateTime,
    ForeignKey
)

from sqlalchemy.sql import func

from sqlalchemy.orm import relationship

from app.database.session import Base


class SubmissionHistory(Base):

    __tablename__ = "submission_histories"

    id = Column(Integer, primary_key=True)

    submission_id = Column(
        Integer,
        ForeignKey("submissions.id"),
        nullable=False
    )

    answer = Column(Text)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )

    submission = relationship(
        "Submission",
        back_populates="histories"
    )
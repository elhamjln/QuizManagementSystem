from sqlalchemy import Column, Integer, ForeignKey

from sqlalchemy.orm import relationship

from app.database.session import Base


class ContestQuestion(Base):

    __tablename__ = "contest_questions"

    id = Column(Integer, primary_key=True)

    contest_id = Column(
        Integer,
        ForeignKey("contests.id"),
        nullable=False
    )

    question_id = Column(
        Integer,
        ForeignKey("questions.id"),
        nullable=False
    )

    order = Column(Integer, default=1)

    contest = relationship(
        "Contest",
        back_populates="questions"
    )

    question = relationship("Question")
    question = relationship(
    "Question",
    back_populates="contests"
)
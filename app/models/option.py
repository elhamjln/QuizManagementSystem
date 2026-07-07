from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from app.database.session import Base


class Option(Base):

    __tablename__ = "options"

    id = Column(Integer, primary_key=True)

    question_id = Column(
        Integer,
        ForeignKey("questions.id"),
        nullable=False
    )

    text = Column(String(500), nullable=False)

    is_correct = Column(Boolean, default=False)

    question = relationship(
        "Question",
        back_populates="options"
    )
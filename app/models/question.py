from sqlalchemy import Column, Integer, String, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class Question(BaseModel):
    __tablename__ = "questions"

    title = Column(String(255))

    body = Column(Text)

    is_multiple_choice = Column(Boolean)

    score = Column(Integer)

    created_by = Column( Integer, ForeignKey("users.id"), nullable=False )

    creator = relationship( "User", back_populates="created_questions", foreign_keys=[created_by] )

    options = relationship( "Option", back_populates="question", cascade="all, delete-orphan" )

    contests = relationship( "ContestQuestion", back_populates="question", cascade="all, delete-orphan" )

    submissions = relationship( "Submission", back_populates="question", cascade="all, delete-orphan" )
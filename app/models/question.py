from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import Boolean
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship
from app.models.base_model import BaseModel


class Question(BaseModel):

    __tablename__ = "questions"


    title = Column(String(255))

    body = Column(Text)

    is_multiple_choice = Column(Boolean)

    score = Column(Integer)

    options = relationship(
        "Option",
        back_populates="question",
        cascade="all, delete-orphan"
    )
from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class Contest(BaseModel):
    __tablename__ = "contests"

    title = Column(String(200), nullable=False)

    description = Column(String)

    start_time = Column(DateTime)

    end_time = Column(DateTime)

    is_active = Column(Boolean, default=False)

    created_by = Column( Integer, ForeignKey("users.id"), nullable=False )

    creator = relationship( "User", back_populates="created_contests", foreign_keys=[created_by] )

    questions = relationship( "ContestQuestion", back_populates="contest", cascade="all, delete-orphan" )

    leaderboards = relationship( "Leaderboard", back_populates="contest", cascade="all, delete-orphan" )
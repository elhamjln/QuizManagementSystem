from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class Team(BaseModel):
    __tablename__ = "teams"

    name = Column(String(100), nullable=False)

    invite_code = Column(String(20), unique=True)

    members = relationship( "TeamMember", back_populates="team", cascade="all, delete-orphan" )

    leaderboards = relationship( "Leaderboard", back_populates="team", cascade="all, delete-orphan" )
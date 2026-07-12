from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class Leaderboard(BaseModel):
    __tablename__ = "leaderboards"

    contest_id = Column(Integer, ForeignKey("contests.id"), nullable=False)

    team_id = Column(Integer, ForeignKey("teams.id"), nullable=False)

    total_score = Column(Float, default=0)

    rank = Column(Integer)

    contest = relationship( "Contest", back_populates="leaderboards" )

    team = relationship( "Team", back_populates="leaderboards" )
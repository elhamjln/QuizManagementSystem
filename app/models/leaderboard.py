from sqlalchemy import (
    Column,
    Integer,
    Float,
    ForeignKey
)

from sqlalchemy.orm import relationship

from app.database.session import Base


class Leaderboard(Base):

    __tablename__ = "leaderboards"

    id = Column(Integer, primary_key=True)

    contest_id = Column(
        Integer,
        ForeignKey("contests.id"),
        nullable=False
    )

    team_id = Column(
        Integer,
        ForeignKey("teams.id"),
        nullable=False
    )

    total_score = Column(
        Float,
        default=0
    )

    rank = Column(
        Integer
    )
    contest = relationship(
    "Contest",
    back_populates="leaderboard"
)

team = relationship(
    "Team",
    back_populates="leaderboard"
)
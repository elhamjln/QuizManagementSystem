from sqlalchemy import Column, Integer, String

from sqlalchemy.orm import relationship

from app.database.session import Base


class Team(Base):

    __tablename__ = "teams"

    id = Column(Integer, primary_key=True)

    name = Column(String(100), nullable=False)

    invite_code = Column(String(20), unique=True)

    members = relationship(
        "TeamMember",
        back_populates="team",
        cascade="all, delete-orphan"
    )
    leaderboard = relationship(
    "Leaderboard",
    back_populates="team",
    cascade="all, delete-orphan"
)
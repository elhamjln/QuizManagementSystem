from sqlalchemy import Column, Integer, ForeignKey

from sqlalchemy.orm import relationship

from app.database.session import Base


class TeamMember(Base):

    __tablename__ = "team_members"

    id = Column(Integer, primary_key=True)

    user_id = Column(Integer, ForeignKey("users.id"))

    team_id = Column(Integer, ForeignKey("teams.id"))

    team = relationship(
        "Team",
        back_populates="members"
    )

    user = relationship(
    "User",
    back_populates="teams"
)
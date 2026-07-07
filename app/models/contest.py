from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime
from sqlalchemy import Boolean

from sqlalchemy.orm import relationship

from app.database.session import Base


class Contest(Base):

    __tablename__ = "contests"

    id = Column(Integer, primary_key=True)

    title = Column(String(200), nullable=False)

    description = Column(String)

    start_time = Column(DateTime)

    end_time = Column(DateTime)

    is_active = Column(Boolean, default=False)

    questions = relationship(
        "ContestQuestion",
        back_populates="contest",
        cascade="all, delete-orphan"
    )
    leaderboard = relationship(
    "Leaderboard",
    back_populates="contest",
    cascade="all, delete-orphan"
)
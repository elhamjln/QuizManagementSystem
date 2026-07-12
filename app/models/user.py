from sqlalchemy import Boolean, Column, String
from sqlalchemy.orm import relationship

from app.models.base_model import BaseModel


class User(BaseModel):
    __tablename__ = "users"

    full_name = Column(String(100), nullable=False)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)

    roles = relationship( "UserRole", back_populates="user", cascade="all, delete-orphan" )

    teams = relationship( "TeamMember", back_populates="user", cascade="all, delete-orphan" )

    audit_logs = relationship( "AuditLog", back_populates="user", cascade="all, delete-orphan" )

    created_questions = relationship( "Question", back_populates="creator", foreign_keys="Question.created_by", cascade="all, delete-orphan" )

    created_contests = relationship( "Contest", back_populates="creator", foreign_keys="Contest.created_by", cascade="all, delete-orphan" )
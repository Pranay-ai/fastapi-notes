from __future__ import annotations

from typing import TYPE_CHECKING
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, DateTime
from app.db.base import Base
from datetime import datetime


if TYPE_CHECKING:
    from .note import Note  # only for type-checking

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)

    token_version: Mapped[int] = mapped_column(default=1, nullable=False)
    password_changed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True) , default=None)

    notes: Mapped[list["Note"]] = relationship(
        back_populates="owner",
        cascade="all, delete-orphan"
    )
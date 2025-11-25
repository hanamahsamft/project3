from __future__ import annotations
from typing import List, TYPE_CHECKING
from Base.base import BaseModel
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from Student.models import Student

class Parent(BaseModel):
    __tablename__ = "parents"

    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    phone_number: Mapped[str] = mapped_column(String(15), nullable=False, index=True)

    students: Mapped[List[Student]] = relationship(
        "Student",
        back_populates="parent",
        lazy="joined",
        cascade="all, delete-orphan"
    )

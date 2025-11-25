from __future__ import annotations
from typing import List, TYPE_CHECKING
from Base.base import BaseModel
from sqlalchemy import String,UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from Student.models import Student

class SchoolClass(BaseModel):
    __tablename__ = "school_classes"

    title: Mapped[str] = mapped_column(String(255), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    teacher_name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)

    __table_args__ = (
        UniqueConstraint("title", name="uq_schoolclass_title_owner"),
    )

    students: Mapped[List[Student]] = relationship(
        "Student",
        back_populates="school_class",
        lazy="joined",
    )

from __future__ import annotations
from typing import TYPE_CHECKING
from Base.base import BaseModel
from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

if TYPE_CHECKING:
    from School.models import SchoolClass
    from Parent.models import Parent

class Student(BaseModel):
    __tablename__ = "students"

    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    score: Mapped[int | None] = mapped_column(Integer, nullable=True)
    age: Mapped[int] = mapped_column(Integer, nullable=False)

    school_class_id: Mapped[int] = mapped_column(ForeignKey("school_classes.id", ondelete="CASCADE"), nullable=False)
    school_class: Mapped["SchoolClass"] = relationship(
        "SchoolClass",
        back_populates="students"
    )

    parent_id: Mapped[int] = mapped_column(ForeignKey("parents.id", ondelete="CASCADE"), nullable=False)
    parent: Mapped["Parent"] = relationship(
        "Parent",
        back_populates="students"
    )

    def __repr__(self):
        return f"<Student id={self.id} name={self.name} score={self.score} school_class_id={self.school_class_id} parent_id={self.parent_id}>"

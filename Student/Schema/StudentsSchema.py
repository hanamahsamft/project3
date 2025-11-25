from __future__ import annotations
from typing import Optional, TYPE_CHECKING
from pydantic import BaseModel, Field, field_validator
from datetime import datetime
import jdatetime
from School.Schema.ClassSchema import ClassResponse
from Parent.Schema.ParentSchema import ParentResponse
    
def datetime_to_jalali(dt: Optional[datetime]) -> Optional[str]:
    if dt:
        return jdatetime.datetime.fromgregorian(datetime=dt).strftime("%Y/%m/%d %H:%M:%S")
    return None


class StudentCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=255)
    age: int = Field(..., ge=1)
    score: Optional[int] = Field(None, ge=0, le=100)
    school_class_id: int = Field(..., gt=0)
    parent_id: int = Field(..., gt=0)
    model_config = {"from_attributes": True}

    @field_validator("name")
    def validate_name_characters(cls, v):
        allowed_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZآ-یء "
        for ch in v:
            if ch not in allowed_chars:
                raise ValueError("نام شامل کاراکتر غیرمجاز است.")
        return v

    def check_score_age_logic(self):
        if self.score is not None and self.age < 5:
            raise ValueError("برای سن کمتر از ۵ سال نمره نمی‌توان ثبت کرد.")
        return self

class GetMyStudentsValidator(BaseModel):
    school_class_id: Optional[int] = None
    skip: int = Field(0, ge=0)
    limit: int = Field(100, ge=1)


class DeleteStudentValidator(BaseModel):
    id: int


class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    score: Optional[int]
    created_at: Optional[str] = None
    updated_at: Optional[str] = None
    school_class: ClassResponse
    parent : ParentResponse
    @field_validator("created_at", "updated_at", mode="before")
    def convert_datetime_to_string(cls, v):
            if v is not None:
                return v.strftime("%Y/%m/%d %H:%M:%S") 
            return v
    model_config = {"from_attributes": True}


    

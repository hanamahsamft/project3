from fastapi import APIRouter, Depends, Query, Request, Body, status
from fastapi.responses import JSONResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from db.database import get_db
from Student.models import Student
from Parent.models import Parent
from School.models import SchoolClass
from Student.Schema.StudentsSchema import StudentResponse, StudentCreate, GetMyStudentsValidator, DeleteStudentValidator

router = APIRouter(prefix="/studentsApi")


@router.post("/", response_model=StudentResponse)
async def add_student(request: Request, data: StudentCreate = Body(...), db: AsyncSession = Depends(get_db)):
    school_class = await db.get(SchoolClass, data.school_class_id)
    if not school_class:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"status": "error", "message": "School class not found."}
        )
    parent = await db.get(Parent, data.parent_id)
    if not parent:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"status": "error", "message": "Parent not found."}
        )
    existing_student = await db.execute(select(Student).where(Student.name == data.name.strip(), Student.school_class_id == data.school_class_id))
    if existing_student.scalars().first():
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"status": "error", "message": "Student with this name already exists in the class."}
        )
    student = Student(name=data.name.strip(), age=data.age, score=data.score,
                      school_class_id=data.school_class_id, parent_id=data.parent_id)
    db.add(student)
    await db.commit()
    await db.refresh(student, attribute_names=["school_class", "parent"])
    request.scope['code'] = 7806
    return student


@router.get("/", response_model=list[StudentResponse])
async def get_students(request: Request, data: GetMyStudentsValidator = Depends(), db: AsyncSession = Depends(get_db)):
    student_query = select(Student).options(selectinload(Student.school_class), selectinload(
        Student.parent))
    if data.school_class_id:
        student_query = student_query.where(
            Student.school_class_id == data.school_class_id)
    result = await db.execute(student_query)
    students = result.scalars().all()
    if not students:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"status": "error", "message": "No students found."}
        )

    return list[StudentResponse]


@router.delete("/")
async def delete_student(request: Request, data: DeleteStudentValidator = Query(...), db: AsyncSession = Depends(get_db)):
    student = await db.get(Student, data.id)
    if not student:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"status": "error", "message": "Student not found."}
        )
    await db.delete(student)
    await db.commit()
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={"status": "success", "message": "Student deleted successfully."}
    )

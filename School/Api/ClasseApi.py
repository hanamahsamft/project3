from fastapi import APIRouter, Depends, Request, Body, Query,status
from fastapi.responses import JSONResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from School.Schema.ClassSchema import ClassCreate, ClassResponse, DeleteClassValidator, GetMyClassesValidator
from db.database import get_db
from School.models import SchoolClass

router = APIRouter(prefix="/schoolClassesApi")

@router.post("/", response_model=ClassResponse)
async def add_class(request: Request, data: ClassCreate = Body(...), db: AsyncSession = Depends(get_db)):
    class_query = select(SchoolClass).where(SchoolClass.title == data.title)
    result = await db.execute(class_query)
    existing_class = result.scalars().first()
    if existing_class:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"status": "error", "message": "A class with this title already exists."}
        )

    new_class = SchoolClass(title=data.title, name=data.name, teacher_name=data.teacher_name)
    db.add(new_class)
    await db.commit()
    await db.refresh(new_class, attribute_names=["students"])
    request.scope["code"] = 7802
    return new_class

@router.get("/", response_model=list[ClassResponse])
async def get_classes(request: Request, data: GetMyClassesValidator = Body(...), db: AsyncSession = Depends(get_db)):
    class_query = select(SchoolClass).options(selectinload(SchoolClass.students))
    if data.class_id:
        class_query = class_query.where(SchoolClass.id == data.class_id)
    result = await db.execute(class_query)
    classes = result.scalars().all()
  
    if not classes:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"status": "error", "message": "No classes found."}
        )
    return classes

@router.delete("/")
async def delete_class(request: Request, data: DeleteClassValidator = Query(...), db: AsyncSession = Depends(get_db)):
    class_query = select(SchoolClass).where(SchoolClass.id == data.id)
    result = await db.execute(class_query)
    school_class = result.scalars().first()
    if not school_class:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"status": "error", "message": "Class not found."}
        )
    await db.delete(school_class)
    await db.commit()
    return JSONResponse(status_code=200, content={"status":"success","message":"Class deleted"})

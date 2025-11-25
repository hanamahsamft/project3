from typing import Optional
from fastapi import APIRouter, Depends, Request, Body, Query, HTTPException, status
from fastapi.responses import JSONResponse
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from db.database import get_db
from Parent.models import Parent
from Parent.Schema.ParentSchema import ParentResponse, ParentCreate

router = APIRouter(prefix="/parentsApi")

@router.post("/", response_model=ParentResponse, status_code=status.HTTP_201_CREATED)
async def add_parent(
    request: Request,
    data: ParentCreate = Body(...),
    db: AsyncSession = Depends(get_db)
):
    parent_query = select(Parent).where(Parent.phone_number == data.phone_number)
    result = await db.execute(parent_query)
    existing_parent = result.scalars().first()
    
    if existing_parent:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Parent with this phone number already exists"
        )

    new_parent = Parent(name=data.name, phone_number=data.phone_number)
    db.add(new_parent)
    await db.commit()
    await db.refresh(new_parent, attribute_names=["students"])
    return ParentResponse.from_orm(new_parent)


@router.get("/", response_model=list[ParentResponse])
async def get_parents(
    request: Request,
    name: Optional[str] = Query(None),
    phone_number: Optional[str] = Query(None),
    db: AsyncSession = Depends(get_db)
):
    try:
        parent_query = select(Parent)

        if name:
            parent_query = parent_query.where(Parent.name.ilike(f"%{name}%"))
        if phone_number:
            parent_query = parent_query.where(Parent.phone_number == phone_number)

        parent_query = parent_query.options(selectinload(Parent.students))
        result = await db.execute(parent_query)
        parent_list = result.scalars().all()

        return parent_list

    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error while fetching parents"
        )

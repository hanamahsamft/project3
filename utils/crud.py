# utils/crud.py
from typing import Type, Any, Dict
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import DeclarativeMeta

async def create_object(db: AsyncSession, model: Type[DeclarativeMeta], payload: Dict[str, Any]):
    """
    Generic async create helper.
    - می‌سازد، add می‌کند، commit می‌کند، refresh می‌کند و instance را برمی‌گرداند.
    - مدل باید کلاسِ declarative SQLAlchemy باشد.
    """
    instance = model(**payload)
    db.add(instance)
    await db.commit()
    # refresh to load default/generated columns (and relations if requested)
    await db.refresh(instance)
    return instance


# یک helper کوچک برای پیدا کردن یک رکورد با شرط‌های ساده (اختیاری)
async def get_first(db: AsyncSession, model: Type[DeclarativeMeta], *where_clauses):
    stmt = select(model).where(*where_clauses)
    result = await db.execute(stmt)
    return result.scalars().first()

from fastapi import FastAPI
from db.database import init_db
from Student.Api.StudentApi import router as students_router
from Parent.Api.ParentApi import router as parents_router
from School.Api.ClasseApi import router as SchoolClassApi_router

app = FastAPI()

@app.get("/test")
async def test_endpoint():
    return {"status": "ok"}

@app.on_event("startup")
async def on_startup():
    await init_db()


app.include_router(SchoolClassApi_router, prefix="/classes", tags=["Classes"])
app.include_router(parents_router, prefix="/parents", tags=["Parents"])
app.include_router(students_router, prefix="/students", tags=["Students"])

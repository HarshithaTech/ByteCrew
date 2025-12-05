from fastapi import APIRouter, status
from typing import List
from models.data_models import Teacher
from services.service import GradeService
from repos.repo import GradeRepo
from constants import DB_NAME

router = APIRouter()
repo = GradeRepo(DB_NAME)
service = GradeService(repo)

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_teacher(teacher: Teacher):
    return await service.create_teacher(teacher)

@router.get("/", response_model=List[Teacher])
async def get_all_teachers():
    return await service.get_all_teachers()

@router.get("/{teacher_id}")
async def get_teacher(teacher_id: str):
    return await service.get_teacher(teacher_id)

@router.get("/subject/{subject}")
async def get_teacher_by_subject(subject: str):
    return await service.get_teacher_by_subject(subject)
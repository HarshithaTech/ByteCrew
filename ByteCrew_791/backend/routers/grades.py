from fastapi import APIRouter, status
from typing import List
from models.data_models import Grade
from services.service import GradeService
from repos.repo import GradeRepo
from constants import DB_NAME

router = APIRouter()
repo = GradeRepo(DB_NAME)
service = GradeService(repo)

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_grade(grade: Grade):
    return await service.create_grade(grade)

@router.get("/", response_model=List[Grade])
async def get_all_grades():
    return await service.get_all_grades()

@router.put("/{grade_id}")
async def update_grade(grade_id: str, grade: Grade):
    return await service.update_grade(grade_id, grade)

@router.delete("/{grade_id}")
async def delete_grade(grade_id: str):
    return await service.delete_grade(grade_id)

#SERVICE PY
from typing import List, Dict, Union
from fastapi import HTTPException
from models.data_models import Grade, Teacher
from repos.repo import GradeRepo
import uuid

class GradeService:
    def __init__(self, repo: GradeRepo):
        self.repo = repo

    async def init(self):
        await self.repo.init_db()

    async def create_grade(self, grade: Grade):
        await self.repo.init_db()
        if isinstance(grade, dict):
            grade = Grade(**grade)
        existing = await self.repo.get(grade.id)
        if existing:
            raise HTTPException(status_code=409, detail="Grade already exists")
        await self.repo.insert(grade)
        return grade

    async def get_all_grades(self) -> List[Grade]:
        await self.repo.init_db()
        return await self.repo.list_all()

    async def update_grade(self, grade_id: str, grade: Grade):
        await self.repo.init_db()
        if isinstance(grade, dict):
            grade = Grade(**grade)
        grade.id = grade_id
        updated = await self.repo.update(grade)
        if not updated:
            raise HTTPException(status_code=404, detail="Grade not found")
        return grade

    async def delete_grade(self, grade_id: str):
        await self.repo.init_db()
        deleted = await self.repo.delete(grade_id)
        if deleted == 0:
            raise HTTPException(status_code=404, detail="Grade not found")
        return {"message": f"Deleted {grade_id}"}

    async def add_grade(self, student_name: str, subject_grades: Dict[str, int]) -> str:
        """Add grade data for a student with multiple subjects"""
        await self.repo.init_db()
        
        # Create a new grade record with the provided subjects
        grade_data = {
            "id": str(uuid.uuid4()),
            "student": student_name,
            "maths": subject_grades.get("Maths", 0),
            "science": subject_grades.get("Science", 0),
            "social": subject_grades.get("Social", 0),
            "sanskrit": subject_grades.get("Sanskrit", 0),
            "goal": None
        }
        
        grade = Grade(**grade_data)
        await self.repo.insert(grade)
        return "success"

    async def get_grades_by_student(self, student_name: str) -> List[Dict[str, Union[str, int]]]:
        """Get all grades for a specific student"""
        await self.repo.init_db()
        grades = await self.repo.get_by_student(student_name)
        return [{
            "student": grade.student,
            "maths": grade.maths,
            "science": grade.science,
            "social": grade.social,
            "sanskrit": grade.sanskrit,
            "goal": grade.goal
        } for grade in grades]

    async def query_grades(self, subject: str, min_score: int) -> List[str]:
        """Query students who scored above min_score in a subject"""
        await self.repo.init_db()
        return await self.repo.get_students_by_score(subject.lower(), min_score)

    async def update_goal_score(self, student_name: str, new_goal_score: int) -> str:
        """Update goal score for a student"""
        await self.repo.init_db()
        updated = await self.repo.update_goal_score(student_name, new_goal_score)
        return "success" if updated else "failed"

    async def remove_student_grades(self, student_name: str) -> str:
        """Remove all grade records for a student"""
        await self.repo.init_db()
        deleted = await self.repo.delete_by_student(student_name)
        return "success" if deleted > 0 else "failed"

    # Teacher methods
    async def create_teacher(self, teacher: Teacher):
        await self.repo.init_db()
        if isinstance(teacher, dict):
            teacher = Teacher(**teacher)
        existing = await self.repo.get_teacher(teacher.teacher_id)
        if existing:
            raise HTTPException(status_code=409, detail="Teacher already exists")
        await self.repo.insert_teacher(teacher)
        return teacher

    async def get_all_teachers(self) -> List[Teacher]:
        await self.repo.init_db()
        return await self.repo.list_all_teachers()

    async def get_teacher_by_subject(self, subject: str) -> Teacher:
        await self.repo.init_db()
        return await self.repo.get_teacher_by_subject(subject)

    async def get_teacher(self, teacher_id: str) -> Teacher:
        await self.repo.init_db()
        return await self.repo.get_teacher(teacher_id)
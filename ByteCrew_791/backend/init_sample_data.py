#!/usr/bin/env python3
"""
Initialize sample data for the Grade Board
"""
import asyncio
import uuid
from services.service import GradeService
from repos.repo import GradeRepo
from models.data_models import Grade
from constants import DB_NAME

async def init_sample_data():
    """Initialize sample grade data"""
    repo = GradeRepo(DB_NAME)
    service = GradeService(repo)
    await service.init()
    
    # Check if data already exists
    existing_grades = await service.get_all_grades()
    if existing_grades:
        print(f"Database already has {len(existing_grades)} records. Skipping initialization.")
        return
    
    # Sample students data
    sample_students = [
        Grade(
            id=str(uuid.uuid4()),
            student="Rohit Kumar",
            maths=85,
            science=92,
            social=78,
            sanskrit=88,
            goal=350
        ),
        Grade(
            id=str(uuid.uuid4()),
            student="Asha",
            maths=95,
            science=89,
            social=91,
            sanskrit=87,
            goal=400
        ),
        Grade(
            id=str(uuid.uuid4()),
            student="Priya",
            maths=88,
            science=94,
            social=86,
            sanskrit=90,
            goal=380
        ),
        Grade(
            id=str(uuid.uuid4()),
            student="Arjun",
            maths=82,
            science=96,
            social=80,
            sanskrit=85,
            goal=360
        )
    ]
    
    # Insert sample data
    for grade in sample_students:
        await service.create_grade(grade)
        print(f"Added grade record for {grade.student}")
    
    print(f"Successfully initialized {len(sample_students)} sample grade records!")

if __name__ == "__main__":
    asyncio.run(init_sample_data())
#!/usr/bin/env python3
"""
Test the Grade Board API endpoints
"""
import asyncio
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.services.service import GradeService
from backend.repos.repo import GradeRepo
from backend.constants import DB_NAME

async def test_api():
    """Test the API functionality"""
    repo = GradeRepo(DB_NAME)
    service = GradeService(repo)
    await service.init()
    
    print("Testing Grade Board API...")
    print("=" * 30)
    
    # Test get all grades
    grades = await service.get_all_grades()
    print(f"Current grades in database: {len(grades)}")
    for grade in grades:
        print(f"  {grade.student}: M={grade.maths}, S={grade.science}, So={grade.social}, Sa={grade.sanskrit}")
    
    print("\nAPI test completed!")

if __name__ == "__main__":
    asyncio.run(test_api())
#!/usr/bin/env python3
"""
Test script for conversational Grade Board operations
"""
import asyncio
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.services.service import GradeService
from backend.repos.repo import GradeRepo
from backend.constants import DB_NAME

async def test_conversational_operations():
    """Test the conversational grade operations"""
    
    # Initialize service
    repo = GradeRepo(DB_NAME)
    service = GradeService(repo)
    await service.init()
    
    print("Testing Conversational Grade Board Operations...")
    print("=" * 50)
    
    # Test 1: Add sample grade data
    print("1. Adding sample grade data for students...")
    
    students_data = [
        ("Rohit Kumar", {"Maths": 85, "Science": 92, "Social": 78, "Sanskrit": 88}),
        ("Asha", {"Maths": 95, "Science": 89, "Social": 91, "Sanskrit": 87}),
        ("John", {"Maths": 76, "Science": 82, "Social": 85, "Sanskrit": 79}),
        ("Priya", {"Maths": 88, "Science": 94, "Social": 86, "Sanskrit": 90})
    ]
    
    for student_name, grades in students_data:
        result = await service.add_grade(student_name, grades)
        print(f"   Added grades for {student_name}: {result}")
    
    print()
    
    # Test 2: Show all grades for a specific student
    print("2. Showing all grades for 'Rohit Kumar'...")
    rohit_grades = await service.get_grades_by_student("Rohit Kumar")
    if rohit_grades:
        for grade in rohit_grades:
            print(f"   Rohit Kumar - Maths: {grade['maths']}, Science: {grade['science']}, Social: {grade['social']}, Sanskrit: {grade['sanskrit']}")
    else:
        print("   No grades found for Rohit Kumar")
    
    print()
    
    # Test 3: Query students who scored above 90 in Science
    print("3. Students who scored above 90 in Science...")
    high_scorers = await service.query_grades("science", 90)
    if high_scorers:
        print(f"   Students: {', '.join(high_scorers)}")
    else:
        print("   No students scored above 90 in Science")
    
    print()
    
    # Test 4: Update goal score for Asha
    print("4. Updating goal score for 'Asha' to 450...")
    update_result = await service.update_goal_score("Asha", 450)
    print(f"   Update result: {update_result}")
    
    print()
    
    # Test 5: Remove grade record for John
    print("5. Removing grade record for 'John'...")
    remove_result = await service.remove_student_grades("John")
    print(f"   Remove result: {remove_result}")
    
    print()
    
    # Test 6: Show all remaining grades
    print("6. All remaining grades in the system...")
    all_grades = await service.get_all_grades()
    for grade in all_grades:
        print(f"   {grade.student} - Maths: {grade.maths}, Science: {grade.science}, Social: {grade.social}, Sanskrit: {grade.sanskrit}, Goal: {grade.goal}")
    
    print("\nTest completed successfully!")

if __name__ == "__main__":
    asyncio.run(test_conversational_operations())
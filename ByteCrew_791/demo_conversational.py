#!/usr/bin/env python3
"""
Demo script showing conversational Grade Board operations
"""
import asyncio
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.agent.tools import (
    add_grade_data,
    show_grades_for_student,
    query_students_by_score,
    update_student_goal_score,
    remove_student_record,
    get_grades
)

async def demo_conversational_queries():
    """Demo the conversational queries as specified in the requirements"""
    
    print("Grade Board Conversational AI Demo")
    print("=" * 40)
    
    # Query 1: Add sample grade data for students
    print("Query 1: Add sample grade data for students (Maths, Science, Social, Sanskrit)")
    print("-" * 70)
    
    # Add sample data for multiple students
    students = [
        ("Rohit Kumar", 85, 92, 78, 88),
        ("Asha", 95, 89, 91, 87),
        ("John", 76, 82, 85, 79),
        ("Priya", 88, 94, 86, 90),
        ("Arjun", 82, 96, 80, 85)
    ]
    
    for name, maths, science, social, sanskrit in students:
        result = await add_grade_data(name, maths, science, social, sanskrit)
        print(f"✓ {result}")
    
    print()
    
    # Query 2: Show all grades for student 'Rohit Kumar'
    print("Query 2: Show all grades for student 'Rohit Kumar'")
    print("-" * 50)
    result = await show_grades_for_student("Rohit Kumar")
    print(result)
    
    # Query 3: Which students scored above 90 in Science?
    print("Query 3: Which students scored above 90 in Science?")
    print("-" * 45)
    result = await query_students_by_score("Science", 90)
    print(result)
    print()
    
    # Query 4: Update the goal score for student 'Asha' to 450
    print("Query 4: Update the goal score for student 'Asha' to 450")
    print("-" * 52)
    result = await update_student_goal_score("Asha", 450)
    print(result)
    print()
    
    # Query 5: Remove grade record for 'John'
    print("Query 5: Remove grade record for 'John'")
    print("-" * 35)
    result = await remove_student_record("John")
    print(result)
    print()
    
    # Show final state
    print("Final Grade Board State:")
    print("-" * 25)
    all_grades = await get_grades()
    for grade in all_grades:
        print(f"• {grade.student}: Maths={grade.maths}, Science={grade.science}, Social={grade.social}, Sanskrit={grade.sanskrit}, Goal={grade.goal}")
    
    print("\\n🎉 Demo completed! All conversational operations are working.")

if __name__ == "__main__":
    asyncio.run(demo_conversational_queries())
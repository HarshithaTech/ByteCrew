#!/usr/bin/env python3
"""
Demo script for Challenge 5: Multi-modal Teacher Operations
"""
import asyncio
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.agent.tools import (
    create_teacher_record,
    get_teacher_of_highest_scoring_subject,
    get_students_achieved_goals_under_teacher,
    get_teacher_with_most_improvement
)

async def demo_multimodal_queries():
    """Demo the multi-modal queries as specified in Challenge 5"""
    
    print("Grade Board Multi-modal Support - Challenge 5 Demo")
    print("=" * 52)
    
    # Query 1: Implement Teacher model (teacher_id, name, subject_handled)
    print("Query 1: Implement Teacher model (teacher_id, name, subject_handled)")
    print("-" * 68)
    
    # Create sample teachers to demonstrate the model
    sample_teachers = [
        ("T101", "Dr. Smith", "maths"),
        ("T102", "Prof. Johnson", "science"),
        ("T103", "Ms. Davis", "social"),
        ("T104", "Mr. Kumar", "sanskrit")
    ]
    
    print("✓ Creating Teacher model with sample data:")
    for teacher_id, name, subject in sample_teachers:
        result = await create_teacher_record(teacher_id, name, subject)
        print(f"  {result}")
    print()
    
    # Query 2: Which teacher teaches the highest scoring subject?
    print("Query 2: Which teacher teaches the highest scoring subject?")
    print("-" * 55)
    result = await get_teacher_of_highest_scoring_subject()
    print(f"✓ {result}")
    print()
    
    # Query 3: How many students achieved goals under teacher 'T102'?
    print("Query 3: How many students achieved goals under teacher 'T102'?")
    print("-" * 60)
    result = await get_students_achieved_goals_under_teacher("T102")
    print(f"✓ {result}")
    print()
    
    # Query 4: Which teacher's subject shows the most improvement?
    print("Query 4: Which teacher's subject shows the most improvement?")
    print("-" * 57)
    result = await get_teacher_with_most_improvement()
    print(f"✓ {result}")
    print()
    
    # Additional multi-modal examples
    print("Additional Multi-modal Examples:")
    print("-" * 35)
    
    # Test other teachers
    other_teachers = ["T101", "T103", "T104"]
    for teacher_id in other_teachers:
        result = await get_students_achieved_goals_under_teacher(teacher_id)
        teacher_name = result.split("Under teacher ")[1].split(" (ID:")[0] if "Under teacher" in result else f"Teacher {teacher_id}"
        print(f"• {teacher_name}: {result.split(': ')[1] if ': ' in result else 'No data'}")
    
    print()
    print("🎉 Challenge 5 Multi-modal Demo completed!")
    print()
    print("Multi-modal Features Implemented:")
    print("✅ Teacher Model: (teacher_id, name, subject_handled)")
    print("✅ Teacher-Subject Relationship: Links teachers to subjects")
    print("✅ Cross-Model Analytics: Combines teacher and grade data")
    print("✅ Multi-entity Queries: Supports complex teacher-student analysis")
    print()
    print("Frontend Chat Queries to Try:")
    print("• 'Implement Teacher model (teacher_id, name, subject_handled)'")
    print("• 'Which teacher teaches the highest scoring subject?'")
    print("• 'How many students achieved goals under teacher T102?'")
    print("• 'Which teacher's subject shows the most improvement?'")

if __name__ == "__main__":
    asyncio.run(demo_multimodal_queries())
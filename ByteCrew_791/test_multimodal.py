#!/usr/bin/env python3
"""
Test script for multi-modal functionality - Challenge 5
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

async def test_multimodal():
    """Test all multi-modal teacher functions"""
    
    print("Testing Multi-modal Teacher Functions - Challenge 5")
    print("=" * 55)
    
    # Test 1: Implement Teacher model by creating sample teachers
    print("1. Testing Teacher model implementation...")
    teachers = [
        ("T101", "Dr. Smith", "maths"),
        ("T102", "Prof. Johnson", "science"),
        ("T103", "Ms. Davis", "social"),
        ("T104", "Mr. Kumar", "sanskrit")
    ]
    
    for teacher_id, name, subject in teachers:
        result = await create_teacher_record(teacher_id, name, subject)
        print(f"   {result}")
    print()
    
    # Test 2: Which teacher teaches the highest scoring subject?
    print("2. Testing teacher of highest scoring subject...")
    result = await get_teacher_of_highest_scoring_subject()
    print(f"   Result: {result}")
    print()
    
    # Test 3: How many students achieved goals under teacher 'T102'?
    print("3. Testing students achieved goals under teacher T102...")
    result = await get_students_achieved_goals_under_teacher("T102")
    print(f"   Result: {result}")
    print()
    
    # Test 4: Which teacher's subject shows the most improvement?
    print("4. Testing teacher with most improvement...")
    result = await get_teacher_with_most_improvement()
    print(f"   Result: {result}")
    print()
    
    print("✅ All multi-modal tests completed!")

if __name__ == "__main__":
    asyncio.run(test_multimodal())
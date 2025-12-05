#!/usr/bin/env python3
"""
Test script for analytics functionality
"""
import asyncio
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.agent.tools import (
    get_total_grade_records,
    get_full_marks_count,
    get_highest_average_subject,
    get_highest_total_marks_student
)

async def test_analytics():
    """Test all analytics functions"""
    
    print("Testing Analytics Functions")
    print("=" * 40)
    
    # Test 1: Total grade records
    print("1. Testing total grade records...")
    result = await get_total_grade_records()
    print(f"   Result: {result}")
    print()
    
    # Test 2: Full marks in each subject
    print("2. Testing full marks count...")
    subjects = ['Maths', 'Science', 'Social', 'Sanskrit']
    for subject in subjects:
        result = await get_full_marks_count(subject)
        print(f"   {subject}: {result}")
    print()
    
    # Test 3: Highest average subject
    print("3. Testing highest average subject...")
    result = await get_highest_average_subject()
    print(f"   Result: {result}")
    print()
    
    # Test 4: Highest total marks student
    print("4. Testing highest total marks student...")
    result = await get_highest_total_marks_student()
    print(f"   Result: {result}")
    print()
    
    print("✅ All analytics tests completed!")

if __name__ == "__main__":
    asyncio.run(test_analytics())
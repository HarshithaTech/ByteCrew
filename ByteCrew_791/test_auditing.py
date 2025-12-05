#!/usr/bin/env python3
"""
Test script for auditing functionality - Challenge 4
"""
import asyncio
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from backend.agent.tools import (
    get_most_recently_updated_student,
    get_students_below_threshold,
    get_most_improved_student
)

async def test_auditing():
    """Test all auditing functions"""
    
    print("Testing Auditing Functions - Challenge 4")
    print("=" * 45)
    
    # Test 1: Most recently updated student
    print("1. Testing most recently updated student...")
    result = await get_most_recently_updated_student()
    print(f"   Result: {result}")
    print()
    
    # Test 2: Students below threshold (40)
    print("2. Testing students below threshold (40)...")
    result = await get_students_below_threshold(40)
    print(f"   Result: {result}")
    print()
    
    # Test 3: Students below threshold (60) - more restrictive
    print("3. Testing students below threshold (60)...")
    result = await get_students_below_threshold(60)
    print(f"   Result: {result}")
    print()
    
    # Test 4: Most improved student
    print("4. Testing most improved student...")
    result = await get_most_improved_student()
    print(f"   Result: {result}")
    print()
    
    print("✅ All auditing tests completed!")

if __name__ == "__main__":
    asyncio.run(test_auditing())
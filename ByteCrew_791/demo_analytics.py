#!/usr/bin/env python3
"""
Demo script for Challenge 3: Analytics conversational queries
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

async def demo_analytics_queries():
    """Demo the analytics queries as specified in Challenge 3"""
    
    print("Grade Board Analytics - Challenge 3 Demo")
    print("=" * 45)
    
    # Query 1: How many total grade records exist?
    print("Query 1: How many total grade records exist?")
    print("-" * 45)
    result = await get_total_grade_records()
    print(f"✓ {result}")
    print()
    
    # Query 2: How many students scored full marks in Maths?
    print("Query 2: How many students scored full marks in Maths?")
    print("-" * 50)
    result = await get_full_marks_count("Maths")
    print(f"✓ {result}")
    print()
    
    # Query 3: Which subject has the highest average score?
    print("Query 3: Which subject has the highest average score?")
    print("-" * 48)
    result = await get_highest_average_subject()
    print(f"✓ {result}")
    print()
    
    # Query 4: Which student achieved the highest total marks?
    print("Query 4: Which student achieved the highest total marks?")
    print("-" * 52)
    result = await get_highest_total_marks_student()
    print(f"✓ {result}")
    print()
    
    # Additional analytics examples
    print("Additional Analytics Examples:")
    print("-" * 35)
    
    # Full marks in all subjects
    subjects = ['Science', 'Social', 'Sanskrit']
    for subject in subjects:
        result = await get_full_marks_count(subject)
        print(f"• Full marks in {subject}: {result.split(': ')[1] if ': ' in result else result}")
    
    print()
    print("🎉 Challenge 3 Analytics Demo completed!")
    print()
    print("Frontend Chat Queries to Try:")
    print("• 'How many total grade records exist?'")
    print("• 'How many students scored full marks in Science?'")
    print("• 'Which subject has the highest average score?'")
    print("• 'Which student achieved the highest total marks?'")

if __name__ == "__main__":
    asyncio.run(demo_analytics_queries())
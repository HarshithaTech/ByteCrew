#!/usr/bin/env python3
"""
Demo script for Challenge 4: Auditing conversational queries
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

async def demo_auditing_queries():
    """Demo the auditing queries as specified in Challenge 4"""
    
    print("Grade Board Auditing - Challenge 4 Demo")
    print("=" * 42)
    
    # Query 1: Which student's grade was updated most recently?
    print("Query 1: Which student's grade was updated most recently?")
    print("-" * 55)
    result = await get_most_recently_updated_student()
    print(f"✓ {result}")
    print()
    
    # Query 2: List all students whose grades are below 40 in any subject
    print("Query 2: List all students whose grades are below 40 in any subject")
    print("-" * 68)
    result = await get_students_below_threshold(40)
    print(f"✓ {result}")
    print()
    
    # Query 3: Which student improved the most compared to previous goals?
    print("Query 3: Which student improved the most compared to previous goals?")
    print("-" * 68)
    result = await get_most_improved_student()
    print(f"✓ {result}")
    print()
    
    # Additional auditing examples with different thresholds
    print("Additional Auditing Examples:")
    print("-" * 32)
    
    # Test with different thresholds
    thresholds = [50, 60, 70]
    for threshold in thresholds:
        result = await get_students_below_threshold(threshold)
        if "No students" not in result:
            print(f"• Students below {threshold}: {result.split(':', 1)[1].strip() if ':' in result else result}")
        else:
            print(f"• Students below {threshold}: None found")
    
    print()
    print("🎉 Challenge 4 Auditing Demo completed!")
    print()
    print("Frontend Chat Queries to Try:")
    print("• 'Which student's grade was updated most recently?'")
    print("• 'List all students whose grades are below 40 in any subject'")
    print("• 'Which student improved the most compared to previous goals?'")
    print("• 'Which student was updated most recently?'")
    print("• 'Show me students with low grades'")

if __name__ == "__main__":
    asyncio.run(demo_auditing_queries())
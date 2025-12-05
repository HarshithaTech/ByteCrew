# AGENT PY
from google.adk.agents import LlmAgent
from agent.prompt import *
from agent.tools import (
    get_grades,
    add_grade_data,
    show_grades_for_student,
    query_students_by_score,
    update_student_goal_score,
    remove_student_record,
    get_total_grade_records,
    get_full_marks_count,
    get_highest_average_subject,
    get_highest_total_marks_student,
    get_most_recently_updated_student,
    get_students_below_threshold,
    get_most_improved_student,
    create_teacher_record,
    get_teacher_of_highest_scoring_subject,
    get_students_achieved_goals_under_teacher,
    get_teacher_with_most_improvement,
)
from constants import AGENT_NAME, AGENT_DESCRIPTION, AGENT_MODEL

print("DEBUG: agent.py - tools and constants imported.")

root_agent = LlmAgent(
    name=AGENT_NAME,
    model=AGENT_MODEL,
    description=AGENT_DESCRIPTION,
    instruction=ROOT_AGENT_PROMPT,
    tools=[
        get_grades,
        add_grade_data,
        show_grades_for_student,
        query_students_by_score,
        update_student_goal_score,
        remove_student_record,
        get_total_grade_records,
        get_full_marks_count,
        get_highest_average_subject,
        get_highest_total_marks_student,
        get_most_recently_updated_student,
        get_students_below_threshold,
        get_most_improved_student,
        create_teacher_record,
        get_teacher_of_highest_scoring_subject,
        get_students_achieved_goals_under_teacher,
        get_teacher_with_most_improvement,
    ]
)

print("DEBUG: agent.py - root_agent initialized.")
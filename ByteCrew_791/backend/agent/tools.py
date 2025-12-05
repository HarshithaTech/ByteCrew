# TOOLS. PY
from models.data_models import Grade
from services.service import GradeService
from repos.repo import GradeRepo
from constants import DB_NAME
from typing import List, Dict, Union

# Initialize Service
repo = GradeRepo(DB_NAME)
service = GradeService(repo)

print("DEBUG: tools.py - Starting repo and service initialization...")

try:
    repo = GradeRepo(DB_NAME)
    print(f"DEBUG: tools.py - GradeRepo initialized with DB: {DB_NAME}")
    service = GradeService(repo)
    print("DEBUG: tools.py - GradeService initialized successfully.")
except Exception as e:
    print(f"FATAL ERROR in tools.py initialization: {e}")
    # You might even want to re-raise the exception to force a full traceback
    # raise e

# --- Existing Tool ---
async def get_grades() -> dict:
    """Returns all grade records for all students."""
    return await service.get_all_grades()

# --- New Tools for Conversational Operations ---

async def add_grade_data(student_name: str, maths: int = 0, science: int = 0, social: int = 0, sanskrit: int = 0) -> str:
    """
    Adds new grade records for a student.
    
    Args:
        student_name: The name of the student (e.g., 'Rohit Kumar').
        maths: Score in Maths (default: 0).
        science: Score in Science (default: 0).
        social: Score in Social (default: 0).
        sanskrit: Score in Sanskrit (default: 0).
        
    Returns:
        A confirmation message about the success or failure of the operation.
    """
    subject_grades = {
        "Maths": maths,
        "Science": science,
        "Social": social,
        "Sanskrit": sanskrit
    }
    
    result = await service.add_grade(student_name, subject_grades)
    return f"Successfully added grades for {student_name}: Maths={maths}, Science={science}, Social={social}, Sanskrit={sanskrit}"

async def show_grades_for_student(student_name: str) -> str:
    """
    Shows all grade records for a specific student.
    
    Args:
        student_name: The name of the student to fetch grades for (e.g., 'Rohit Kumar').
        
    Returns:
        A formatted string with the student's grades.
    """
    grades = await service.get_grades_by_student(student_name)
    if not grades:
        return f"No grades found for student '{student_name}'"
    
    result = f"Grades for {student_name}:\n"
    for grade in grades:
        result += f"- Maths: {grade['maths']}, Science: {grade['science']}, Social: {grade['social']}, Sanskrit: {grade['sanskrit']}"
        if grade['goal']:
            result += f", Goal: {grade['goal']}"
        result += "\n"
    return result

async def query_students_by_score(subject: str, min_score: int) -> str:
    """
    Queries students who scored above a certain score in a specific subject.
    
    Args:
        subject: The subject to query (e.g., 'Science').
        min_score: The minimum score the student must have achieved (e.g., 90).
        
    Returns:
        A formatted string with student names who meet the criteria.
    """
    students = await service.query_grades(subject, min_score)
    if not students:
        return f"No students scored above {min_score} in {subject}"
    
    return f"Students who scored above {min_score} in {subject}: {', '.join(students)}"

async def update_student_goal_score(student_name: str, new_goal_score: int) -> str:
    """
    Updates the goal score for a specific student.
    
    Args:
        student_name: The name of the student (e.g., 'Asha').
        new_goal_score: The new goal score to set (e.g., 450).
        
    Returns:
        A confirmation message about the success or failure of the update.
    """
    result = await service.update_goal_score(student_name, new_goal_score)
    if result == "success":
        return f"Goal score for {student_name} updated to {new_goal_score}"
    else:
        return f"Failed to update goal score for {student_name}"

async def remove_student_record(student_name: str) -> str:
    """
    Removes all grade records for a specific student.
    
    Args:
        student_name: The name of the student whose records should be removed (e.g., 'John').
        
    Returns:
        A confirmation message about the success or failure of the removal.
    """
    result = await service.remove_student_grades(student_name)
    if result == "success":
        return f"All grade records for {student_name} have been removed"
    else:
        return f"Failed to remove grade records for {student_name} (student may not exist)"

# --- Analytics Tools ---

async def get_total_grade_records() -> str:
    """
    Returns the total number of grade records in the system.
    
    Returns:
        A message with the total count of grade records.
    """
    grades = await service.get_all_grades()
    count = len(grades)
    return f"Total grade records in the system: {count}"

async def get_full_marks_count(subject: str) -> str:
    """
    Returns the count of students who scored full marks (100) in a specific subject.
    
    Args:
        subject: The subject to check (e.g., 'Maths', 'Science', 'Social', 'Sanskrit').
        
    Returns:
        A message with the count of students who scored full marks.
    """
    grades = await service.get_all_grades()
    subject_lower = subject.lower()
    full_marks_students = [g for g in grades if getattr(g, subject_lower, 0) == 100]
    count = len(full_marks_students)
    
    if count > 0:
        student_names = [g.student for g in full_marks_students]
        return f"{count} student(s) scored full marks in {subject}: {', '.join(student_names)}"
    else:
        return f"No students scored full marks in {subject}"

async def get_highest_average_subject() -> str:
    """
    Returns the subject with the highest average score.
    
    Returns:
        A message with the subject that has the highest average score.
    """
    grades = await service.get_all_grades()
    if not grades:
        return "No grade records found"
    
    subjects = ['maths', 'science', 'social', 'sanskrit']
    subject_averages = {}
    
    for subject in subjects:
        scores = [getattr(g, subject, 0) for g in grades]
        if scores:
            subject_averages[subject] = sum(scores) / len(scores)
    
    if not subject_averages:
        return "No subject data found"
    
    highest_subject = max(subject_averages, key=subject_averages.get)
    highest_avg = subject_averages[highest_subject]
    
    return f"Subject with highest average score: {highest_subject.title()} (Average: {highest_avg:.2f})"

async def get_highest_total_marks_student() -> str:
    """
    Returns the student who achieved the highest total marks across all subjects.
    
    Returns:
        A message with the student who has the highest total marks.
    """
    grades = await service.get_all_grades()
    if not grades:
        return "No grade records found"
    
    student_totals = {}
    
    for grade in grades:
        total = grade.maths + grade.science + grade.social + grade.sanskrit
        if grade.student not in student_totals or total > student_totals[grade.student]['total']:
            student_totals[grade.student] = {
                'total': total,
                'breakdown': f"Maths: {grade.maths}, Science: {grade.science}, Social: {grade.social}, Sanskrit: {grade.sanskrit}"
            }
    
    if not student_totals:
        return "No student data found"
    
    top_student = max(student_totals, key=lambda x: student_totals[x]['total'])
    top_total = student_totals[top_student]['total']
    breakdown = student_totals[top_student]['breakdown']
    
    return f"Student with highest total marks: {top_student} (Total: {top_total}/400)\n{breakdown}"

# --- Auditing Tools ---

async def get_most_recently_updated_student() -> str:
    """
    Returns the student whose grade was updated most recently.
    Note: Since we don't have timestamps in current model, we'll use the most recent record by ID.
    
    Returns:
        A message with the most recently updated student.
    """
    grades = await service.get_all_grades()
    if not grades:
        return "No grade records found"
    
    # Sort by ID (assuming higher ID means more recent)
    most_recent = max(grades, key=lambda x: x.id)
    
    return f"Most recently updated student: {most_recent.student}\nGrades: Maths={most_recent.maths}, Science={most_recent.science}, Social={most_recent.social}, Sanskrit={most_recent.sanskrit}"

async def get_students_below_threshold(threshold: int = 40) -> str:
    """
    Returns all students who have grades below the specified threshold in any subject.
    
    Args:
        threshold: The minimum score threshold (default: 40).
        
    Returns:
        A message with students who have low grades.
    """
    grades = await service.get_all_grades()
    if not grades:
        return "No grade records found"
    
    low_performers = []
    subjects = ['maths', 'science', 'social', 'sanskrit']
    
    for grade in grades:
        low_subjects = []
        for subject in subjects:
            score = getattr(grade, subject, 0)
            if score < threshold:
                low_subjects.append(f"{subject.title()}: {score}")
        
        if low_subjects:
            low_performers.append({
                'student': grade.student,
                'low_subjects': low_subjects
            })
    
    if not low_performers:
        return f"No students have grades below {threshold} in any subject"
    
    result = f"Students with grades below {threshold}:\n"
    for performer in low_performers:
        result += f"• {performer['student']}: {', '.join(performer['low_subjects'])}\n"
    
    return result.strip()

async def get_most_improved_student() -> str:
    """
    Returns the student who improved the most compared to their goals.
    
    Returns:
        A message with the most improved student based on goal achievement.
    """
    grades = await service.get_all_grades()
    if not grades:
        return "No grade records found"
    
    # Filter students who have goals set
    students_with_goals = [g for g in grades if g.goal is not None and g.goal > 0]
    
    if not students_with_goals:
        return "No students have goals set to measure improvement"
    
    improvements = []
    
    for grade in students_with_goals:
        current_total = grade.maths + grade.science + grade.social + grade.sanskrit
        goal = grade.goal
        
        # Calculate improvement as percentage of goal achieved
        goal_achievement = (current_total / goal) * 100 if goal > 0 else 0
        
        improvements.append({
            'student': grade.student,
            'current_total': current_total,
            'goal': goal,
            'achievement_percent': goal_achievement,
            'improvement': current_total - goal if goal else 0
        })
    
    # Sort by goal achievement percentage
    improvements.sort(key=lambda x: x['achievement_percent'], reverse=True)
    
    if not improvements:
        return "No improvement data available"
    
    best_performer = improvements[0]
    
    if best_performer['achievement_percent'] >= 100:
        return f"Most improved student: {best_performer['student']}\nCurrent total: {best_performer['current_total']}/400\nGoal: {best_performer['goal']}\nAchievement: {best_performer['achievement_percent']:.1f}% of goal (Exceeded goal by {best_performer['improvement']} points!)"
    else:
        return f"Most improved student: {best_performer['student']}\nCurrent total: {best_performer['current_total']}/400\nGoal: {best_performer['goal']}\nAchievement: {best_performer['achievement_percent']:.1f}% of goal"

# --- Multi-modal Teacher Tools ---

async def create_teacher_record(teacher_id: str, name: str, subject_handled: str) -> str:
    """
    Creates a new teacher record.
    
    Args:
        teacher_id: Unique identifier for the teacher (e.g., 'T102').
        name: Teacher's name (e.g., 'Dr. Smith').
        subject_handled: Subject taught by the teacher (e.g., 'maths', 'science', 'social', 'sanskrit').
        
    Returns:
        A confirmation message about the teacher creation.
    """
    from models.data_models import Teacher
    
    teacher = Teacher(
        teacher_id=teacher_id,
        name=name,
        subject_handled=subject_handled.lower()
    )
    
    try:
        await service.create_teacher(teacher)
        return f"Teacher record created successfully: {name} (ID: {teacher_id}) teaches {subject_handled}"
    except Exception as e:
        return f"Failed to create teacher record: {str(e)}"

async def get_teacher_of_highest_scoring_subject() -> str:
    """
    Returns the teacher who teaches the subject with the highest average score.
    
    Returns:
        A message with the teacher and subject information.
    """
    # Get highest scoring subject
    grades = await service.get_all_grades()
    if not grades:
        return "No grade records found"
    
    subjects = ['maths', 'science', 'social', 'sanskrit']
    subject_averages = {}
    
    for subject in subjects:
        scores = [getattr(g, subject, 0) for g in grades]
        if scores:
            subject_averages[subject] = sum(scores) / len(scores)
    
    if not subject_averages:
        return "No subject data found"
    
    highest_subject = max(subject_averages, key=subject_averages.get)
    highest_avg = subject_averages[highest_subject]
    
    # Get teacher for this subject
    teacher = await service.get_teacher_by_subject(highest_subject)
    
    if teacher:
        return f"Teacher of highest scoring subject: {teacher.name} (ID: {teacher.teacher_id})\nSubject: {highest_subject.title()} (Average: {highest_avg:.2f})"
    else:
        return f"Highest scoring subject is {highest_subject.title()} (Average: {highest_avg:.2f}), but no teacher assigned"

async def get_students_achieved_goals_under_teacher(teacher_id: str) -> str:
    """
    Returns the count of students who achieved their goals under a specific teacher.
    
    Args:
        teacher_id: The teacher's ID (e.g., 'T102').
        
    Returns:
        A message with the count of students who achieved goals.
    """
    # Get teacher info
    teacher = await service.get_teacher(teacher_id)
    if not teacher:
        return f"Teacher with ID '{teacher_id}' not found"
    
    # Get all grades
    grades = await service.get_all_grades()
    if not grades:
        return "No grade records found"
    
    # Filter students with goals and check achievement in teacher's subject
    subject = teacher.subject_handled
    students_with_goals = [g for g in grades if g.goal is not None and g.goal > 0]
    
    if not students_with_goals:
        return f"No students have goals set for {teacher.name}'s subject ({subject.title()})"
    
    # Calculate achievement based on total score vs goal
    achieved_count = 0
    total_students = len(students_with_goals)
    
    for grade in students_with_goals:
        current_total = grade.maths + grade.science + grade.social + grade.sanskrit
        if current_total >= grade.goal:
            achieved_count += 1
    
    return f"Under teacher {teacher.name} (ID: {teacher_id}, Subject: {subject.title()}): {achieved_count} out of {total_students} students achieved their goals"

async def get_teacher_with_most_improvement() -> str:
    """
    Returns the teacher whose subject shows the most improvement.
    Note: Since we don't have historical data, we'll use goal achievement as a proxy for improvement.
    
    Returns:
        A message with the teacher whose subject shows most improvement.
    """
    # Get all teachers
    teachers = await service.get_all_teachers()
    if not teachers:
        return "No teachers found in the system"
    
    # Get all grades
    grades = await service.get_all_grades()
    if not grades:
        return "No grade records found"
    
    teacher_improvements = []
    
    for teacher in teachers:
        subject = teacher.subject_handled
        
        # Calculate average score for this subject
        subject_scores = [getattr(g, subject, 0) for g in grades]
        if subject_scores:
            avg_score = sum(subject_scores) / len(subject_scores)
            
            # Calculate goal achievement rate for students with goals
            students_with_goals = [g for g in grades if g.goal is not None and g.goal > 0]
            if students_with_goals:
                achieved = sum(1 for g in students_with_goals 
                             if (g.maths + g.science + g.social + g.sanskrit) >= g.goal)
                achievement_rate = (achieved / len(students_with_goals)) * 100
            else:
                achievement_rate = 0
            
            # Use combination of average score and achievement rate as improvement metric
            improvement_score = (avg_score * 0.7) + (achievement_rate * 0.3)
            
            teacher_improvements.append({
                'teacher': teacher,
                'subject': subject,
                'avg_score': avg_score,
                'achievement_rate': achievement_rate,
                'improvement_score': improvement_score
            })
    
    if not teacher_improvements:
        return "No improvement data available"
    
    # Sort by improvement score
    teacher_improvements.sort(key=lambda x: x['improvement_score'], reverse=True)
    best = teacher_improvements[0]
    
    return f"Teacher with most improvement: {best['teacher'].name} (ID: {best['teacher'].teacher_id})\nSubject: {best['subject'].title()}\nAverage Score: {best['avg_score']:.2f}\nGoal Achievement Rate: {best['achievement_rate']:.1f}%"
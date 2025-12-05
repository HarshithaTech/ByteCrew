import aiosqlite
from typing import List, Optional
from models.data_models import Grade, Teacher
from constants import DB_NAME, TABLE_NAME

class GradeRepo:
    def __init__(self, db_path: str = DB_NAME):
        self.db_path = db_path

    async def init_db(self):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(f"""
                CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
                    id TEXT PRIMARY KEY,
                    student TEXT,
                    maths INTEGER,
                    science INTEGER,
                    social INTEGER,
                    sanskrit INTEGER,
                    goal INTEGER
                )
            """)
            await db.execute("""
                CREATE TABLE IF NOT EXISTS teachers (
                    teacher_id TEXT PRIMARY KEY,
                    name TEXT,
                    subject_handled TEXT
                )
            """)
            await db.commit()

    async def insert(self, grade: Grade):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(f"""
                INSERT INTO {TABLE_NAME} (id, student, maths, science, social, sanskrit, goal)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                grade.id,
                grade.student,
                grade.maths,
                grade.science,
                grade.social,
                grade.sanskrit,
                grade.goal
            ))
            await db.commit()

    async def list_all(self) -> List[Grade]:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"SELECT id, student, maths, science, social, sanskrit, goal FROM {TABLE_NAME}")
            rows = await cursor.fetchall()
            return [
                Grade(
                    id=row[0],
                    student=row[1],
                    maths=row[2],
                    science=row[3],
                    social=row[4],
                    sanskrit=row[5],
                    goal=row[6],
                )
                for row in rows
            ]

    async def get(self, grade_id: str) -> Optional[Grade]:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"""
                SELECT id, student, maths, science, social, sanskrit, goal
                FROM {TABLE_NAME} WHERE id = ?
            """, (grade_id,))
            row = await cursor.fetchone()
            if row:
                return Grade(
                    id=row[0], student=row[1], maths=row[2], science=row[3],
                    social=row[4], sanskrit=row[5], goal=row[6]
                )
            return None

    async def update(self, grade: Grade) -> bool:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"""
                UPDATE {TABLE_NAME}
                SET student = ?, maths = ?, science = ?, social = ?, sanskrit = ?, goal = ?
                WHERE id = ?
            """, (
                grade.student,
                grade.maths,
                grade.science,
                grade.social,
                grade.sanskrit,
                grade.goal,
                grade.id
            ))
            await db.commit()
            return cursor.rowcount > 0

    async def delete(self, grade_id: str) -> int:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"DELETE FROM {TABLE_NAME} WHERE id = ?", (grade_id,))
            await db.commit()
            return cursor.rowcount

    async def get_by_student(self, student_name: str) -> List[Grade]:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"""
                SELECT id, student, maths, science, social, sanskrit, goal
                FROM {TABLE_NAME} WHERE student = ?
            """, (student_name,))
            rows = await cursor.fetchall()
            return [
                Grade(
                    id=row[0], student=row[1], maths=row[2], science=row[3],
                    social=row[4], sanskrit=row[5], goal=row[6]
                )
                for row in rows
            ]

    async def get_students_by_score(self, subject: str, min_score: int) -> List[str]:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"""
                SELECT DISTINCT student FROM {TABLE_NAME} WHERE {subject} > ?
            """, (min_score,))
            rows = await cursor.fetchall()
            return [row[0] for row in rows]

    async def update_goal_score(self, student_name: str, new_goal_score: int) -> bool:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"""
                UPDATE {TABLE_NAME} SET goal = ? WHERE student = ?
            """, (new_goal_score, student_name))
            await db.commit()
            return cursor.rowcount > 0

    async def delete_by_student(self, student_name: str) -> int:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(f"DELETE FROM {TABLE_NAME} WHERE student = ?", (student_name,))
            await db.commit()
            return cursor.rowcount

    # Teacher methods
    async def insert_teacher(self, teacher: Teacher):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("""
                INSERT INTO teachers (teacher_id, name, subject_handled)
                VALUES (?, ?, ?)
            """, (teacher.teacher_id, teacher.name, teacher.subject_handled))
            await db.commit()

    async def list_all_teachers(self) -> List[Teacher]:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("SELECT teacher_id, name, subject_handled FROM teachers")
            rows = await cursor.fetchall()
            return [
                Teacher(
                    teacher_id=row[0],
                    name=row[1],
                    subject_handled=row[2]
                )
                for row in rows
            ]

    async def get_teacher(self, teacher_id: str) -> Optional[Teacher]:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("""
                SELECT teacher_id, name, subject_handled
                FROM teachers WHERE teacher_id = ?
            """, (teacher_id,))
            row = await cursor.fetchone()
            if row:
                return Teacher(
                    teacher_id=row[0],
                    name=row[1],
                    subject_handled=row[2]
                )
            return None

    async def get_teacher_by_subject(self, subject: str) -> Optional[Teacher]:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("""
                SELECT teacher_id, name, subject_handled
                FROM teachers WHERE subject_handled = ?
            """, (subject,))
            row = await cursor.fetchone()
            if row:
                return Teacher(
                    teacher_id=row[0],
                    name=row[1],
                    subject_handled=row[2]
                )
            return None
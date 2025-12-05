from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class Grade(BaseModel):
    model_config = ConfigDict(json_encoders={datetime: lambda dt: dt.isoformat()})

    id: str
    student: str
    maths: int
    science: int
    social: int
    sanskrit: int
    goal: Optional[int] = None

class Teacher(BaseModel):
    model_config = ConfigDict(json_encoders={datetime: lambda dt: dt.isoformat()})

    teacher_id: str
    name: str
    subject_handled: str

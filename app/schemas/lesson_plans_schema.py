from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class LessonPlansSchema(BaseModel):
    user_id: int = Field(..., description="ID pengguna")
    school_id: int = Field(..., description="ID sekolah")
    curriculum_id: int = Field(..., description="ID sekolah")
    subject_id: int = Field(..., description="ID sekolah")
    grade_level_id: int = Field(..., description="ID sekolah")
    lesson_fase_id: int = Field(..., description="ID sekolah")
    lesson_approach_id: int = Field(..., description="ID sekolah")
    lesson_model_h_id: int = Field(..., description="ID sekolah")
    facility_infrastructure_h_id: int = Field(..., description="ID sekolah")
    assesment_h_id: int = Field(..., description="ID sekolah")
    student_activity_h_id: int = Field(..., description="ID sekolah")

    lesson_title: str
    meet_count: int
    time_allocation_minutes: int
    time_allocation_meet: int
    total_students: int
    tools_and_materials: str
    source_lessons: str
    students_target: str
    keywords: str
    status: str

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

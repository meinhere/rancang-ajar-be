from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class StudentActivityDSchema(BaseModel):
    student_activity_h_id: int = Field(..., description="ID aktivitas siswa header")
    student_setting_id: int = Field(..., description="ID pengaturan siswa")
    lesson_method_id: int = Field(..., description="ID metode pelajaran")

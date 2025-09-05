from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class LessonStepsSchema(BaseModel):
    lesson_section_id: int = Field(..., description="ID pengguna")
    name: str

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

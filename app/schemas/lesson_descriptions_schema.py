from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class LessonDescriptionsSchema(BaseModel):
    lesson_step_id: int = Field(..., description="ID pengguna")
    is_teacher: bool
    description: str
    time_allocation_minutes: int

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

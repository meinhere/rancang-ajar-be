from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class LessonPreparationsSchema(BaseModel):
    lesson_plan_id: int = Field(..., description="ID rencana pembelajaran")
    detail: str

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

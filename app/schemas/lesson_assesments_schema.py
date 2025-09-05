from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class LessonAssesmentsSchema(BaseModel):
    meet_lesson_scenario_id: int = Field(..., description="ID skenario pelajaran")
    detail: str

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

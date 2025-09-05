from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class MeetLessonScenarioSchema(BaseModel):
    activity_description_id: int = Field(..., description="ID deskripsi aktivitas")
    lesson_step_id: int = Field(..., description="ID tahap pembelajaran")
    meet_no: int

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

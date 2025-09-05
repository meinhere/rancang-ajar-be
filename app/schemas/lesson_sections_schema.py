from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class LessonSectionsSchema(BaseModel):
    name: str
    lesson_order: int

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

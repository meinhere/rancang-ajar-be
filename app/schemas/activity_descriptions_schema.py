from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class ActivityDescriptionsSchema(BaseModel):
    lesson_section_id: int = Field(..., description="ID bagian pembelajaran")
    detail: str
    lesson_objective: str
    
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

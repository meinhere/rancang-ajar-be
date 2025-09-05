from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class QuestionsSchema(BaseModel):
    activity_description_id: int = Field(..., description="ID pengguna")
    question: str

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

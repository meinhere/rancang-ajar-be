from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class LessonModelsSchema(BaseModel):
    name: str
    description: str = Field(..., description="Deskripsi model pelajaran")

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

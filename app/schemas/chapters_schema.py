from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class ChaptersSchema(BaseModel):
    subject_id: int = Field(..., description="ID mata pelajaran")
    name: str
    code: str

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

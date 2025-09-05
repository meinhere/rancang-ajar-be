from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class SubChaptersSchema(BaseModel):
    chapter_id: int = Field(..., description="ID Bab")
    name: str
    code: str

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

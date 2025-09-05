from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class LessonMethodsSchema(BaseModel):
    name: str

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

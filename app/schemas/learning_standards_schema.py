from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class LearningStandardsSchema(BaseModel):
    curriculum_id: int = Field(..., description="ID kurikulum")
    subject_id: int = Field(..., description="ID mata pelajaran")
    grade_level_id: int = Field(..., description="ID tingkat kelas")
    parent_id: int | None = Field(None, description="ID standar pembelajaran induk")
    name: str
    code: str
    description: str
    standard_type: str

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

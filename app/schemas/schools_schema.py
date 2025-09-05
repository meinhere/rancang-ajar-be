from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class SchoolsSchema(BaseModel):
    npsn: str = Field(..., max_length=20)
    school_name: str
    address: str
    level: str = Field(None, max_length=50)

    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

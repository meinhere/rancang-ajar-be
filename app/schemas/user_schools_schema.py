from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class UserSchoolsSchema(BaseModel):
    user_id: int = Field(..., description="ID pengguna")
    school_id: int = Field(..., description="ID sekolah")

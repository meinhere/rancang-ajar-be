from datetime import datetime
from pydantic import BaseModel, Field

class UsersSchema(BaseModel):
    full_name: str
    email: str
    password: str
    nip: str = Field(None, max_length=50)

    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

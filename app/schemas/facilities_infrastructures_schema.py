from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class FacilitiesInfrastructuresSchema(BaseModel):
    name: str

    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

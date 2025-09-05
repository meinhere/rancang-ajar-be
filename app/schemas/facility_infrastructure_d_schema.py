from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class FacilityInfrastructureDSchema(BaseModel):
    facility_infrastructure_h_id: int = Field(..., description="ID sarana dan prasarana header")
    facility_infrastructure_id: int = Field(..., description="ID sarana dan prasarana")

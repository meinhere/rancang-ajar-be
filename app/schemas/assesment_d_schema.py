from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class AssesmentDSchema(BaseModel):
    assesment_h_id: int = Field(..., description="ID asesmen header")
    evaluation_id: int = Field(..., description="ID evaluasi")
    evaluation_type_id: int = Field(..., description="ID tipe evaluasi")

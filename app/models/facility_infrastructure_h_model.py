from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from ..db.database import Base

class FacilityInfrastructureH(Base):
    __tablename__ = "facility_infrastructure_h"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # Relationships
    facility_infrastructure_d_items = relationship("FacilityInfrastructureD", back_populates="facility_infrastructure_h")

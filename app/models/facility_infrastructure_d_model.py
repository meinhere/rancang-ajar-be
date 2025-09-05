from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from ..db.database import Base

class FacilityInfrastructureD(Base):
    __tablename__ = "facility_infrastructure_d"

    id = Column(Integer, primary_key=True, index=True)
    facility_infrastructure_h_id = Column(Integer, ForeignKey("facility_infrastructure_h.id"), nullable=False)
    facility_infrastructure_id = Column(Integer, ForeignKey("facilities_infrastructures.id"), nullable=False)

    # Relationships
    facility_infrastructure_h = relationship("FacilityInfrastructureH", back_populates="facility_infrastructure_d_items")
    facility_infrastructure = relationship("FacilitiesInfrastructures")

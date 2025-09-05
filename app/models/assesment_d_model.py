from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from ..db.database import Base

class AssesmentD(Base):
    __tablename__ = "assesment_d"

    id = Column(Integer, primary_key=True, index=True)
    assesment_h_id = Column(Integer, ForeignKey("assesment_h.id"), nullable=False)
    evaluation_id = Column(Integer, ForeignKey("evaluations.id"), nullable=False)
    evaluation_type_id = Column(Integer, ForeignKey("evaluation_types.id"), nullable=False)

    # Relationships
    assesment_h = relationship("AssesmentH", back_populates="assesment_d_items")
    evaluation = relationship("Evaluations")
    evaluation_type = relationship("EvaluationTypes")

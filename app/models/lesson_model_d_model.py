from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from ..db.database import Base

class LessonModelD(Base):
    __tablename__ = "lesson_model_d"

    id = Column(Integer, primary_key=True, index=True)
    lesson_model_h_id = Column(Integer, ForeignKey("lesson_model_h.id"), nullable=False)
    lesson_model_id = Column(Integer, ForeignKey("lesson_models.id"), nullable=False)

    # Relationships
    lesson_model_h = relationship("LessonModelH", back_populates="lesson_model_d_items")
    lesson_model = relationship("LessonModels")

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from ..db.database import Base

class LessonDescriptions(Base):
    __tablename__ = "lesson_descriptions"

    id = Column(Integer, primary_key=True, index=True)
    lesson_step_id = Column(Integer, ForeignKey("lesson_steps.id"), nullable=False)
    is_teacher = Column(Boolean, nullable=False)
    description = Column(Text, nullable=False)
    time_allocation_minutes = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # Relationships
    lesson_step = relationship("LessonSteps")

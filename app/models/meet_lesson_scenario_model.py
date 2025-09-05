from sqlalchemy import Column, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from ..db.database import Base

class MeetLessonScenario(Base):
    __tablename__ = "meet_lesson_scenario"

    id = Column(Integer, primary_key=True, index=True)
    activity_description_id = Column(Integer, ForeignKey("activity_descriptions.id"), nullable=False)
    lesson_step_id = Column(Integer, ForeignKey("lesson_steps.id"), nullable=False)
    meet_no = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # Relationships
    activity_description = relationship("ActivityDescriptions")
    lesson_step = relationship("LessonSteps")

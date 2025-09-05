from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from ..db.database import Base

class LessonAssesments(Base):
    __tablename__ = "lesson_assesments"

    id = Column(Integer, primary_key=True, index=True)
    meet_lesson_scenario_id = Column(Integer, ForeignKey("meet_lesson_scenario.id"), nullable=False)
    detail = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # Relationships
    meet_lesson_scenario = relationship("MeetLessonScenario")

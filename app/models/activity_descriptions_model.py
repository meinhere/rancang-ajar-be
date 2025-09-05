from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from ..db.database import Base

class ActivityDescriptions(Base):
    __tablename__ = "activity_descriptions"

    id = Column(Integer, primary_key=True, index=True)
    lesson_section_id = Column(Integer, ForeignKey("lesson_sections.id"), nullable=False)
    detail = Column(Text, nullable=False)
    lesson_objective = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # Relationships
    lesson_section = relationship("LessonSections", back_populates="activity_descriptions")

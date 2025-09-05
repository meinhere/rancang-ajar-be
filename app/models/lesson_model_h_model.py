from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from ..db.database import Base

class LessonModelH(Base):
    __tablename__ = "lesson_model_h"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # Relationships
    lesson_model_d_items = relationship("LessonModelD", back_populates="lesson_model_h")

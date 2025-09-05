from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from ..db.database import Base

class LearningStandards(Base):
    __tablename__ = "learning_standards"

    id = Column(Integer, primary_key=True, index=True)
    curriculum_id = Column(Integer, ForeignKey("curriculums.id"), nullable=False)
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=False)
    grade_level_id = Column(Integer, ForeignKey("grade_levels.id"), nullable=False)
    parent_id = Column(Integer, ForeignKey("learning_standards.id"), nullable=True)
    name = Column(String(255), nullable=False)
    code = Column(String(50), nullable=False)
    description = Column(Text, nullable=False)
    standard_type = Column(String(100), nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # Relationships
    curriculum = relationship("Curriculums", back_populates="learning_standards")
    subject = relationship("Subjects", back_populates="learning_standards")
    grade_level = relationship("GradeLevels", back_populates="learning_standards")
    parent = relationship("LearningStandards", remote_side=[id])
    children = relationship("LearningStandards", back_populates="parent")

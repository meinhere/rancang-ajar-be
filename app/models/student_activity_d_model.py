from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from ..db.database import Base

class StudentActivityD(Base):
    __tablename__ = "student_activity_d"

    id = Column(Integer, primary_key=True, index=True)
    student_activity_h_id = Column(Integer, ForeignKey("student_activity_h.id"), nullable=False)
    student_setting_id = Column(Integer, ForeignKey("student_settings.id"), nullable=False)
    lesson_method_id = Column(Integer, ForeignKey("lesson_methods.id"), nullable=False)

    # Relationships
    student_activity_h = relationship("StudentActivityH", back_populates="student_activity_d_items")
    student_setting = relationship("StudentSettings")
    lesson_method = relationship("LessonMethods")

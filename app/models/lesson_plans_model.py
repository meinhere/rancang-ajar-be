from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from ..db.database import Base

class LessonPlans(Base):
    __tablename__ = "lesson_plans"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    school_id = Column(Integer, ForeignKey("schools.id"), nullable=False)
    curriculum_id = Column(Integer, ForeignKey("curriculums.id"), nullable=False)
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=False)
    grade_level_id = Column(Integer, ForeignKey("grade_levels.id"), nullable=False)
    lesson_fase_id = Column(Integer, ForeignKey("lesson_fases.id"), nullable=False)
    lesson_approach_id = Column(Integer, ForeignKey("lesson_approachs.id"), nullable=False)
    lesson_model_h_id = Column(Integer, ForeignKey("lesson_model_h.id"), nullable=False)
    facility_infrastructure_h_id = Column(Integer, ForeignKey("facility_infrastructure_h.id"), nullable=False)
    assesment_h_id = Column(Integer, ForeignKey("assesment_h.id"), nullable=False)
    student_activity_h_id = Column(Integer, ForeignKey("student_activity_h.id"), nullable=False)

    lesson_title = Column(String(255), nullable=False)
    meet_count = Column(Integer, nullable=False)
    time_allocation_minutes = Column(Integer, nullable=False)
    time_allocation_meet = Column(Integer, nullable=False)
    total_students = Column(Integer, nullable=False)
    tools_and_materials = Column(Text, nullable=False)
    source_lessons = Column(Text, nullable=False)
    students_target = Column(Text, nullable=False)
    keywords = Column(Text, nullable=False)
    status = Column(String(50), nullable=False)

    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # Relationships
    user = relationship("Users")
    school = relationship("Schools")
    curriculum = relationship("Curriculums")
    subject = relationship("Subjects")
    grade_level = relationship("GradeLevels")
    lesson_fase = relationship("LessonFases")
    lesson_approach = relationship("LessonApproachs")
    lesson_model_h = relationship("LessonModelH")
    facility_infrastructure_h = relationship("FacilityInfrastructureH")
    assesment_h = relationship("AssesmentH")
    student_activity_h = relationship("StudentActivityH")
    lesson_preparations = relationship("LessonPreparations", back_populates="lesson_plan")

from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from ..db.database import Base

class Schools(Base):
    __tablename__ = "schools"

    id = Column(Integer, primary_key=True, index=True)
    npsn = Column(String(20), nullable=False, unique=True)
    school_name = Column(String(255), nullable=False)
    address = Column(Text, nullable=False)
    level = Column(String(50), nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # Relationships
    user_schools = relationship("UserSchools", back_populates="school")

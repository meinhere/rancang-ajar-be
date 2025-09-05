from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from ..db.database import Base

class UserSchools(Base):
    __tablename__ = "user_schools"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    school_id = Column(Integer, ForeignKey("schools.id"), nullable=False)

    # Relationships
    user = relationship("Users", back_populates="user_schools")
    school = relationship("Schools", back_populates="user_schools")

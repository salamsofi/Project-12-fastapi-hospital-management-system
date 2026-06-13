from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base

class Patient(Base):
    __tablename__ = "patients"

    id = Column(
        Integer,
        primary_key= True,
        index= True
    )

    name = Column(String)
    
    age = Column(Integer)
    
    city = Column(String)

    doctor_id = Column(
        Integer,
        ForeignKey("doctors.id")
    )

    doctor = relationship(
        "Doctor",
        back_populates= "patients"
    )

    appointments = relationship(
        "Appointment",
        back_populates= "patient",
        cascade= "all, delete"
    )
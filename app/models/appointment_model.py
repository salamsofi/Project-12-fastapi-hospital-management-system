from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base

class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(
        Integer,
        primary_key= True,
        index= True
    )

    appointment_date = Column(String)

    reason = Column(String)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id")
    )

    patient = relationship(
        "Patient",
        back_populates= "appointments"
    )
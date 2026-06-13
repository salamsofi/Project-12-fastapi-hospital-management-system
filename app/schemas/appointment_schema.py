from pydantic import BaseModel
from app.schemas.patient_schema import PatientBaseResponse
from datetime import date

class AppointmentCreate(BaseModel):

    appointment_date: date
    reason: str
    patient_id: int


class AppointmentResponse(BaseModel):

    id: int
    appointment_date: str
    reason: str

    patient: PatientBaseResponse

    class Config:
        from_attributes = True
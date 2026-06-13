from pydantic import BaseModel
from app.schemas.doctor_schema import DoctorResponse, DoctorBaseResponse

class PatientCreate(BaseModel):
    name: str
    age: int
    city: str
    doctor_id: int


class PatientResponse(BaseModel):
    id: int
    name: str
    age: int
    city: str

    doctor: DoctorResponse

    class Config:
        from_attributes = True


class PatientBaseResponse(BaseModel):
    id: int
    name: str
    age: int
    city: str

    doctor: DoctorBaseResponse

    class Config:
        from_attributes = True
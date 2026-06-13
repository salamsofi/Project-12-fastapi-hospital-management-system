from fastapi import FastAPI

from app.database import engine, Base
from app.models.patient_model import Patient
from app.models.doctor_model import Doctor
from app.models.appointment_model import Appointment
from app.routers.patient_router import router as patient_router

from app.routers.doctor_router import router as doctor_router
from app.routers.appointment_router import router as appointment_router

app = FastAPI()

Base.metadata.create_all(bind= engine)

app.include_router(patient_router)
app.include_router(doctor_router)
app.include_router(appointment_router)


@app.get("/")
def home():
    return {"message": "Hospital Management API"}
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.db import get_db

from app.schemas.appointment_schema import (
    AppointmentCreate,
    AppointmentResponse
)

from app.services.appointment_service import (
    create_appointment,
    get_all_appointment,
    get_appointment_by_id,
    update_appointment,
    delete_appointment
)

router = APIRouter(
    prefix = "/appointments",
    tags= ["Appointments"]
)

# POST
@router.post("", response_model= AppointmentResponse)
def create_new_appointment(
    appointment: AppointmentCreate, 
    db: Session = Depends(get_db)
):
    
    return create_appointment(db, appointment)


# GET ALL APPOINTMENTS
@router.get("", response_model= list[AppointmentResponse])
def get_appointments(
    db: Session = Depends(get_db)
):
    
    return get_all_appointment(db)


# GET ONE APPOINTMENT
@router.get("/{appointment_id}", response_model= AppointmentResponse)
def get_appointment(
    appointment_id: int,
    db: Session = Depends(get_db)
):
    
    return get_appointment_by_id(db, appointment_id)


# UPDATE EXISTING APPOINTMENT
@router.put("/{appointment_id}", response_model= AppointmentResponse)
def update_existing_appointment(
    appointment_id: int,
    appointment_data: AppointmentCreate,
    db: Session = Depends(get_db)
):
    
    return update_appointment(db, appointment_id, appointment_data)


# DELETE EXISTING APPOINTMENT
@router.delete("/{appointment_id}")
def delete_existing_appointment(
    appointment_id: int,
    db: Session = Depends(get_db)
):
    
    return delete_appointment(db, appointment_id)
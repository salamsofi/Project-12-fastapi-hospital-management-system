from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.appointment_model import Appointment
from app.schemas.appointment_schema import AppointmentCreate

# CREATE ONE APPOINTMENT
def create_appointment(db: Session, appointment_data: AppointmentCreate):

    new_appointment = Appointment(
        appointment_date = appointment_data.appointment_date,
        reason = appointment_data.reason,
        patient_id = appointment_data.patient_id
    )

    db.add(new_appointment)
    db.commit()
    db.refresh(new_appointment)

    return new_appointment


# GET ALL APPOINTMENT
def get_all_appointment(db: Session):

    appointments = db.query(Appointment).all()

    return appointments


# GET APPOINTMENT BY ID
def get_appointment_by_id(db: Session, appointment_id: int):

    appointment = db.query(Appointment).filter(
        Appointment.id == appointment_id
    ).first()

    if appointment is None:
        raise HTTPException(
            status_code= 404,
            detail= "Appointment not found"
        )
    
    return appointment


# UPDATE APPOINTMENT
def update_appointment(
    db: Session,
    appointment_id: int, 
    appointment_data: AppointmentCreate
):

    appointment = db.query(Appointment).filter(
        Appointment.id == appointment_id
    ).first()

    if appointment is None:
        raise HTTPException(
            status_code= 404,
            detail= "Appointment not found"
        )

    appointment.appointment_date = appointment_data.appointment_date
    appointment.reason = appointment_data.reason
    appointment.patient_id = appointment_data.patient_id

    db.commit()
    db.refresh(appointment)

    return appointment


# DELETE ONE APPOINTMENT
def delete_appointment(db: Session, appointment_id: int):

    appointment = db.query(Appointment).filter(
        Appointment.id == appointment_id
    ).first()

    if appointment is None:
        raise HTTPException(
            status_code= 404,
            detail= "Appointment not found"
        )

    db.delete(appointment)
    db.commit()

    return {
        "message": "Appointment deleted successfully"
    }
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.doctor_model import Doctor
from app.schemas.doctor_schema import DoctorCreate

# CREATE New Doctor
def create_doctor(db: Session, doctor_data: DoctorCreate):

    new_doctor = Doctor(
        name = doctor_data.name,
        specialization = doctor_data.specialization
    )

    db.add(new_doctor)
    db.commit()
    db.refresh(new_doctor)

    return new_doctor


# GET ALL Doctors
def get_all_doctors(db: Session):

    doctors = db.query(Doctor).all()

    return doctors


# GET Doctor by ID
def get_doctor_by_id(db: Session, doctor_id: int):

    doctor = db.query(Doctor).filter(
        Doctor.id == doctor_id
    ).first()

    if doctor is None:
        raise HTTPException(
            status_code= 404,
            detail= "Doctor not found"
        )

    return doctor


# UPDATE Doctor
def update_doctor(
        db: Session, 
        doctor_id: int, 
        doctor_data: DoctorCreate
):
    
    doctor = db.query(Doctor).filter(
        Doctor.id == doctor_id
    ).first()

    if doctor is None:
        raise HTTPException(
            status_code= 404,
            detail= "Doctor not found"
        )

    doctor.name = doctor_data.name
    doctor.specialization = doctor_data.specialization

    db.commit()
    db.refresh(doctor)

    return doctor


# DELETE ONE Doctor
def delete_doctor(
        db: Session,
        doctor_id: int
):
    doctor = db.query(Doctor).filter(
        Doctor.id == doctor_id
    ).first()

    if doctor is None:
        raise HTTPException(
            status_code= 404,
            detail= "Doctor not found"
        )
    
    db.delete(doctor)
    db.commit()

    return {
        "message": "Doctor deleted successfully"
    }
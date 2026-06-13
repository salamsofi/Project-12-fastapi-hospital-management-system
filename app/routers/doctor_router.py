from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.db import get_db
from app.schemas.doctor_schema import DoctorCreate, DoctorResponse

from app.services.doctor_service import (
    create_doctor,
    get_all_doctors,
    get_doctor_by_id,
    update_doctor,
    delete_doctor
)

router = APIRouter(
    prefix = "/doctors",
    tags = ["Doctors"]
)


# POST
@router.post("", response_model= DoctorResponse)
def create_new_doctor(
    doctor: DoctorCreate,
    db: Session = Depends(get_db)
):
    return create_doctor(db, doctor)


# GET ALL
@router.get("", response_model= list[DoctorResponse])
def get_doctors(db: Session = Depends(get_db)):

    return get_all_doctors(db)


# GET ONE Doctor
@router.get("/{doctor_id}", response_model= DoctorResponse)
def get_doctor(
    doctor_id: int,
    db: Session = Depends(get_db)
):
    
    return get_doctor_by_id(db, doctor_id)


# UPDATE ONE Doctor
@router.put("/{doctor_id}", response_model= DoctorResponse)
def update_existing_doctor(
    doctor_id: int,
    doctor_data: DoctorCreate,
    db: Session = Depends(get_db)
):
    
    return update_doctor(db, doctor_id, doctor_data)


# DELETE ONE Doctor
@router.delete("/{doctor_id}")
def delete_existing_doctor(
    doctor_id: int,
    db: Session = Depends(get_db)
):
    
    return delete_doctor(db, doctor_id)
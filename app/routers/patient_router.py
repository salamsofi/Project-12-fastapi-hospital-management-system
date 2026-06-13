from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.db import get_db
from app.schemas.patient_schema import (
    PatientCreate,
    PatientResponse
)

from app.services.patient_service import (
    create_patient,
    get_all_patients,
    get_patient_by_id,
    update_patient,
    delete_patient
)

router = APIRouter(
    prefix= "/patients",
    tags= ["Patients"]
)


# POST
@router.post(
    "",
    response_model= PatientResponse
)
def create_new_patient(
    patient: PatientCreate,
    db: Session = Depends(get_db)    
):
    return create_patient(db, patient)


# GET ALL
@router.get("", response_model= list[PatientResponse])
def get_patients(
    city: str | None = None,
    name: str | None = None,
    sort_by: str = "id",
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    return get_all_patients(
        db,
        city,
        name,
        sort_by,
        skip,
        limit
    )


# GET ONE
@router.get(
    "/{patient_id}",
    response_model= PatientResponse
)
def get_patient(
    patient_id: int,
    db: Session = Depends(get_db)
):
    return get_patient_by_id(db, patient_id)


# UPDATE
@router.put(
    "/{patient_id}",
    response_model= PatientResponse
)
def update_existing_patient(
    patient_id: int,
    patient_data: PatientCreate,
    db: Session = Depends(get_db)
):
    return update_patient(db, patient_id, patient_data)


# DELETE
@router.delete("/{patient_id}")
def delete_existing_patient(
    patient_id: int,
    db: Session = Depends(get_db)
):
    return delete_patient(db, patient_id)
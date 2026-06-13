from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.patient_model import Patient
from app.schemas.patient_schema import PatientCreate


def create_patient(db: Session, patient_data: PatientCreate):

    new_patient = Patient(
        name = patient_data.name,
        age = patient_data.age,
        city = patient_data.city,
        doctor_id = patient_data.doctor_id
    )

    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)

    return new_patient

# GET All Patients
def get_all_patients(
        db: Session,
        city: str | None = None,
        name: str | None = None,
        sort_by: str = "id",
        skip: int = 0,
        limit: int = 10
    ):

    query = db.query(Patient)

    if city:
        query  = query.filter(
            Patient.city == city
        )

    if name:
        query = query.filter(
            Patient.name.contains(name)
        )

    allowed_sort_fields = {
        "id": Patient.id,
        "name": Patient.name,
        "age": Patient.age,
        "city": Patient.city
    }

    if sort_by not in allowed_sort_fields:
        raise HTTPException(
            status_code= 400,
            detail= f"Invalid sort field: {sort_by}"
        )
    
    query = query.order_by(
        allowed_sort_fields[sort_by]
    )

    patients = query.offset(skip).limit(limit).all()

    return patients

# GET One Patient
def get_patient_by_id(db: Session, patient_id: int):

    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if patient is None:
        raise HTTPException(
            status_code= 404,
            detail= "Patient Not Found"
        )

    return patient

# UPDATE Patient
def update_patient(
    db: Session,
    patient_id: int,
    patient_data: PatientCreate
):
    
    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if patient is None:
        raise HTTPException(
            status_code= 404,
            detail= "Patient not found"
        )

    patient.name = patient_data.name
    patient.age = patient_data.age
    patient.city = patient_data.city
    patient.doctor_id = patient_data.doctor_id

    db.commit()
    db.refresh(patient)

    return patient

# Delete One Patient
def delete_patient(
        db: Session,
        patient_id: int
):

    patient = db.query(Patient).filter(
        Patient.id == patient_id
    ).first()

    if patient is None:
        raise HTTPException(
            status_code= 404,
            detail= "Patient not found"
        )

    db.delete(patient)
    db.commit()

    return {
        "message": "Patient deleted successfully"
    }
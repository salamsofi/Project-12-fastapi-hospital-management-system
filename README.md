# 🏥 Hospital Management API

A RESTful API built with **FastAPI**, **SQLAlchemy**, and **SQLite** for managing doctors, patients, and appointments.

This project was built as a learning project to understand FastAPI fundamentals, database relationships, and backend architecture.

---

## 🚀 Features

### Patients

* Create a patient
* Get all patients
* Get patient by ID
* Update patient
* Delete patient
* Search patients by name
* Filter patients by city
* Sort patients by id, name, age, and city
* Pagination support

### Doctors

* Create a doctor
* Get all doctors
* Get doctor by ID
* Update doctor
* Delete doctor

### Appointments

* Create an appointment
* Get all appointments
* Get appointment by ID
* Update appointment
* Delete appointment

---

## 🛠 Technologies Used

* Python
* FastAPI
* SQLAlchemy ORM
* SQLite
* Pydantic
* Uvicorn

---

## 📂 Project Structure

```text
app
│
├── dependencies
│   ├── __init__.py
│   └── db.py
│
├── models
│   ├── __init__.py
│   ├── appointment_model.py
│   ├── doctor_model.py
│   └── patient_model.py
│
├── routers
│   ├── __init__.py
│   ├── appointment_router.py
│   ├── doctor_router.py
│   └── patient_router.py
│
├── schemas
│   ├── __init__.py
│   ├── appointment_schema.py
│   ├── doctor_schema.py
│   └── patient_schema.py
│
├── services
│   ├── __init__.py
│   ├── appointment_service.py
│   ├── doctor_service.py
│   └── patient_service.py
│
├── database.py
└── main.py
```

---

## 🗄 Database Relationships

```text
Doctor
   │
   ├── Patients
   │       │
   │       └── Appointments
```

* One Doctor → Many Patients
* One Patient → One Doctor
* One Patient → Many Appointments
* One Appointment → One Patient

---

## 📌 Concepts Implemented

### Phase 1

* FastAPI
* SQLAlchemy
* Pydantic
* SQLite
* CRUD Operations
* APIRouter
* Dependency Injection
* Service Layer
* Error Handling

### Phase 2

* Filtering
* Searching
* Sorting
* Pagination

### Phase 3

* Foreign Keys
* One-to-Many Relationships
* `relationship()`
* `back_populates()`
* Nested Schemas

---

## ⚙ Installation

### Clone the repository

```bash
git clone <https://github.com/salamsofi/Project-12-fastapi-hospital-management-system>
cd Hospital-Management-API
```

### Create virtual environment

```bash
python -m venv venv
```

### Activate virtual environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
uvicorn app.main:app --reload
```

---

## 📖 API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

---

## 🔮 Future Improvements

* JWT Authentication
* PostgreSQL
* Alembic Migrations
* Docker
* Redis
* Background Tasks
* Unit Testing
* Logging
* Middleware
* CI/CD

---

## 📜 License

This project is for learning purposes and personal use.

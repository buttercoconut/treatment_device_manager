"""CRUD operations for treatment sessions and related entities."""

from sqlalchemy.orm import Session
from datetime import datetime
from typing import List

from .models import Patient, TreatmentSession, ParameterSet, DeviceLog, User
from .schemas import (
    PatientCreate,
    TreatmentSessionCreate,
    ParameterSetCreate,
    DeviceLogCreate,
)

# ---------- Patient ----------

def get_patient(db: Session, patient_id: int) -> Patient | None:
    return db.query(Patient).filter(Patient.id == patient_id).first()


def create_patient(db: Session, patient: PatientCreate) -> Patient:
    db_patient = Patient(**patient.dict())
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient

# ---------- Treatment Session ----------

def get_session(db: Session, session_id: int) -> TreatmentSession | None:
    return db.query(TreatmentSession).filter(TreatmentSession.id == session_id).first()


def create_session(db: Session, session: TreatmentSessionCreate) -> TreatmentSession:
    db_session = TreatmentSession(**session.dict())
    db.add(db_session)
    db.commit()
    db.refresh(db_session)
    return db_session


def update_session_status(db: Session, session_id: int, status: str) -> TreatmentSession | None:
    db_session = get_session(db, session_id)
    if not db_session:
        return None
    db_session.status = status
    if status == "completed":
        db_session.end_time = datetime.utcnow()
    db.commit()
    db.refresh(db_session)
    return db_session

# ---------- Parameter Set ----------

def create_parameter_set(db: Session, param: ParameterSetCreate) -> ParameterSet:
    db_param = ParameterSet(**param.dict())
    db.add(db_param)
    db.commit()
    db.refresh(db_param)
    return db_param

# ---------- Device Log ----------

def create_device_log(db: Session, log: DeviceLogCreate) -> DeviceLog:
    db_log = DeviceLog(**log.dict())
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    return db_log

# ---------- List sessions for a patient ----------

def list_sessions_for_patient(db: Session, patient_id: int) -> List[TreatmentSession]:
    return db.query(TreatmentSession).filter(TreatmentSession.patient_id == patient_id).all()

# ---------- Additional helper functions can be added as needed ----------

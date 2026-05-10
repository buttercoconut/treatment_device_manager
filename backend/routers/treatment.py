"""Router for treatment session endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import SessionLocal
from .. import crud, schemas

router = APIRouter()

# Dependency to get DB session

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------- Create a new treatment session ----------
@router.post("/sessions", response_model=schemas.TreatmentSession, status_code=status.HTTP_201_CREATED)
async def create_session(session_in: schemas.TreatmentSessionCreate, db: Session = Depends(get_db)):
    # Validate patient exists
    patient = crud.get_patient(db, session_in.patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return crud.create_session(db, session_in)

# ---------- Get a specific session ----------
@router.get("/sessions/{session_id}", response_model=schemas.TreatmentSession)
async def read_session(session_id: int, db: Session = Depends(get_db)):
    session = crud.get_session(db, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session

# ---------- Update session status ----------
@router.patch("/sessions/{session_id}/status", response_model=schemas.TreatmentSession)
async def update_status(session_id: int, status_in: schemas.StatusUpdate, db: Session = Depends(get_db)):
    session = crud.update_session_status(db, session_id, status_in.status)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session

# ---------- List sessions for a patient ----------
@router.get("/patients/{patient_id}/sessions", response_model=list[schemas.TreatmentSession])
async def list_sessions(patient_id: int, db: Session = Depends(get_db)):
    return crud.list_sessions_for_patient(db, patient_id)

# ---------- Add parameter set to a session ----------
@router.post("/sessions/{session_id}/parameters", response_model=schemas.ParameterSet)
async def add_parameters(session_id: int, param_in: schemas.ParameterSetCreate, db: Session = Depends(get_db)):
    session = crud.get_session(db, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return crud.create_parameter_set(db, param_in)

# ---------- Add device log to a session ----------
@router.post("/sessions/{session_id}/logs", response_model=schemas.DeviceLog)
async def add_log(session_id: int, log_in: schemas.DeviceLogCreate, db: Session = Depends(get_db)):
    session = crud.get_session(db, session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return crud.create_device_log(db, log_in)

# ---------- Additional endpoints (e.g., cancel, reschedule) can be added ----------

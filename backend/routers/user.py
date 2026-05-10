"""Router for user authentication and management."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from passlib.context import CryptContext

from ..database import SessionLocal
from .. import crud, schemas

router = APIRouter()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Dependency to get DB session

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------- Create a new user ----------
@router.post("/users", response_model=schemas.User, status_code=status.HTTP_201_CREATED)
async def create_user(user_in: schemas.UserCreate, db: Session = Depends(get_db)):
    # Check if username already exists
    existing = db.query(crud.User).filter(crud.User.username == user_in.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username already registered")
    hashed_password = pwd_context.hash(user_in.password)
    db_user = crud.User(username=user_in.username, hashed_password=hashed_password, role=user_in.role, is_active=user_in.is_active)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# ---------- Simple login endpoint (returns a dummy token) ----------
@router.post("/login")
async def login(user_in: schemas.UserCreate, db: Session = Depends(get_db)):
    user = db.query(crud.User).filter(crud.User.username == user_in.username).first()
    if not user or not pwd_context.verify(user_in.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    # In production, return JWT or similar
    return {"access_token": f"dummy-token-for-{user.username}", "token_type": "bearer"}

# ---------- Get current user (placeholder) ----------
@router.get("/me", response_model=schemas.User)
async def get_me(db: Session = Depends(get_db)):
    # For demo, return first user
    user = db.query(crud.User).first()
    if not user:
        raise HTTPException(status_code=404, detail="No users found")
    return user

# ---------- Additional user management endpoints can be added ----------

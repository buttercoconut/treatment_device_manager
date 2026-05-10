"""Main entry point for the backend FastAPI app."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import treatment, user

app = FastAPI(title="Treatment Device Manager API")

# Allow CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(treatment.router, prefix="/api", tags=["treatment"])
app.include_router(user.router, prefix="/api", tags=["user"])

# Root endpoint
@app.get("/")
async def read_root():
    return {"message": "Welcome to the Treatment Device Manager API"}

"""Parameter set model."""

from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from . import Base

class ParameterSet(Base):
    __tablename__ = "parameter_sets"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("treatment_sessions.id"), nullable=False)
    device_id = Column(String, nullable=False)
    parameters = Column(String)  # JSON string for simplicity

    session = relationship("TreatmentSession", backref="parameter_sets")

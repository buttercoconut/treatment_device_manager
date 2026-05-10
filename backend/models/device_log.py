"""Device log model."""

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from . import Base

class DeviceLog(Base):
    __tablename__ = "device_logs"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("treatment_sessions.id"), nullable=False)
    device_id = Column(String, nullable=False)
    log_time = Column(DateTime, nullable=False)
    log_message = Column(String)

    session = relationship("TreatmentSession", backref="device_logs")

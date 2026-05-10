"""Schema for status update."""

from pydantic import BaseModel

class StatusUpdate(BaseModel):
    status: str

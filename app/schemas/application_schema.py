from pydantic import BaseModel
from typing import Optional

class ApplicationStatusUpdateSchema(BaseModel):
    status: str  # Applied / Shortlisted / Rejected

class ApplicationResponseSchema(BaseModel):
    id: int
    job_id: int
    candidate_id: int
    status: str

    class Config:
        from_attributes = True


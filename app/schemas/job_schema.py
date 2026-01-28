from pydantic import BaseModel
from typing import Optional

class JobCreateSchema(BaseModel):
    title: str
    company: str
    location: str
    salary: Optional[int] = None
    description: Optional[str] = None

class JobResponseSchema(JobCreateSchema):
    id: int
    created_by: int

    class Config:
        from_attributes = True

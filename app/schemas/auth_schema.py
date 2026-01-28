from pydantic import BaseModel, EmailStr, Field

class RegisterSchema(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(...,min_length=6,max_length=100)
    role_id: int   # 1=admin 2=recruiter 3=candidate


class LoginSchema(BaseModel):
    email: EmailStr
    password: str
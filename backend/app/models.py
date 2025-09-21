from pydantic import BaseModel
from typing import Optional

class UserBase(BaseModel):
    email: str
    role: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    class Config:
        orm_mode = True

class Job(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None
    required_skills: Optional[str] = None
    recruiter_id: Optional[int] = None

class Candidate(BaseModel):
    id: Optional[int] = None
    name: str
    email: str
    phone_number: str
    current_status: str
    resume_link: Optional[str] = None

class Application(BaseModel):
    id: Optional[int] = None
    candidate_id: int
    job_id: int
    status: Optional[str] = "Applied"

from pydantic import BaseModel, EmailStr
from typing import Optional


class ResumeBase(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    summary: Optional[str] = None
    skills: Optional[str] = None
    experience: Optional[str] = None
    education: Optional[str] = None


class ResumeCreate(ResumeBase):
    pass


class ResumeUpdate(BaseModel):
    phone: Optional[str] = None
    summary: Optional[str] = None
    skills: Optional[str] = None
    experience: Optional[str] = None
    education: Optional[str] = None


class ResumeInDBBase(ResumeBase):
    id: int

    class Config:
        orm_mode = True


class Resume(ResumeInDBBase):
    pass


class ResumeAnalysis(BaseModel):
    strengths: Optional[str] = None
    improvements: Optional[str] = None
    recommended_roles: Optional[str] = None


class AnalyzeResult(BaseModel):
    skills: list[str]
    score: int
    message: str
    suggestions: list[str]


from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class AnalysisResultBase(BaseModel):
    filename: str
    extracted_skills: List[str]
    score: int


class AnalysisResultCreate(AnalysisResultBase):
    pass


class AnalysisResultInDBBase(AnalysisResultBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True


class AnalysisResultResponse(AnalysisResultInDBBase):
    pass

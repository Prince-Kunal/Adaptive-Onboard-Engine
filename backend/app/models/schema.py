import os
from pydantic import BaseModel

class SkillExtractionRequest(BaseModel):
    resume_text: str
    job_description: str

class SkillExtractionResponse(BaseModel):
    extracted_skills: list[str]
    required_skills: list[str]
    missing_skills: list[str]
    roadmap: dict

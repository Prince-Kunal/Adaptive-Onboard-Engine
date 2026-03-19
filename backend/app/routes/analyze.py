from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from fastapi.responses import JSONResponse
from ..services.parser import extract_text_from_pdf
from ..services.skill_extractor import extract_skills

router = APIRouter()

@router.post("/analyze")
async def analyze(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):
    """Accept a PDF resume and a job description string, return extracted skills.
    """
    # Validate PDF file
    if resume.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Resume must be a PDF file")
        
    # Extract text from PDF
    resume_text = await extract_text_from_pdf(resume)
    
    # Extract structured skills
    user_skills = extract_skills(resume_text)
    required_skills = extract_skills(job_description)
    
    response = {
        "user_skills": user_skills,
        "required_skills": required_skills,
        "resume_text": resume_text,
        "job_description": job_description
    }
    return JSONResponse(content=response)

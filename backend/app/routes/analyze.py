from fastapi import APIRouter
from fastapi.responses import JSONResponse

router = APIRouter()

@router.post("/analyze")
async def analyze():
    fake_response = {
        "user_skills": ["Python"],
        "required_skills": ["Python", "React"],
        "missing_skills": ["React"],
        "roadmap": [
            {
                "title": "React Basics",
                "description": "Learn fundamentals of React",
                "level": "Beginner"
            }
        ]
    }
    return JSONResponse(content=fake_response)

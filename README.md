# AI-Adaptive Onboarding Engine

## Overview
A hackathon project that extracts skills from a resume and a job description, identifies skill gaps, and generates a personalized learning roadmap.

## Tech Stack
- **Frontend**: React with Vite
- **Backend**: FastAPI (Python)
- **AI**: OpenAI/Gemini LLM (gpt-4o-mini)
- **Parsing**: pdfplumber (placeholder)

## Setup Instructions
### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
The API will be available at `http://localhost:8000`.

### Frontend
```bash
cd frontend
npm install
npm run dev
```
The frontend will be available at `http://localhost:5173` and will proxy requests to the backend.

## Project Structure
```
ai-onboarding-engine/
├── backend/
│   └── ... (FastAPI app)
├── frontend/
│   └── ... (Vite React app)
├── .gitignore
└── README.md
```

## Next Steps
- Implement parsing and skill extraction logic.
- Connect frontend to backend API.
- Add UI components for file upload and displaying results.

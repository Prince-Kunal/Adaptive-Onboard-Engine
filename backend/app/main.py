from fastapi import FastAPI
from fastapi.responses import JSONResponse
from .routes.analyze import router as analyze_router

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "API is running"}

@app.get("/health")
async def health():
    return {"status": "ok"}

app.include_router(analyze_router, prefix="/api")

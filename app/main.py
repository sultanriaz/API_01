from fastapi import FastAPI
from app.models import Resume_Analyse_request, Resume_Analyse_response, create_resume_response, create_error_response, analyze_resume_basic, validate_resume_request
from app.services import analyze_resume_basic
app = FastAPI(
    title="Resume Analyzer API",
    description="An API for analyzing resumes and providing feedback based on the target role and experience level.",
    version="1.0.0",
    
)
@app.get("/")
def home():
    return {
        "success": True,
        "message": "Welcome to the Resume Analyzer API. Use the /analyze endpoint to analyze resumes.",
        "docs": "/docs",
        
    
    }
@app.post("/analyze-resume")
def analyze_resume(data:dict):
    is_valid, message = validate_resume_request(data)
    if is_valid == False:
        return create_error_response(message)
    resume_text = data["resume_text"]
    target_role = data["target_role"]
    experience_level = data["experience_level"]
    result = analyze_resume_basic(
        resume_text,
        target_role, 
        experience_level)
    return {
        "success": True,
        "data": result
    }
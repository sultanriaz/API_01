from app.models import Resume_Analyse_request , Resume_Analyse_response , create_resume_response , create_error_response , analyze_resume_basic , validate_resume_request
def check_resume_length(resume_text):
    if len(resume_text) < 100:
        return "Resume text is too short."
    elif len(resume_text) < 500:
        return "Resume length is acceptable but could be more detailed."
    else:
        return "Resume length is good."
def check_projects(resume_text):
    if "priject" in resume_text.lower() or "projects" in resume_text.lower():
        return True
    else:
        return False
def check_python_skills(resume_text):
    if "python" in resume_text.lower() or "Python" in resume_text.lower():
        return True 
    else:
        return False
def check_api_skills(resume_text):
    if "api" in resume_text.lower() or "API" in resume_text.lower() or "rest" in resume_text.lower() or "REST" in resume_text.lower() or "restful" in resume_text.lower() or "RESTful" in resume_text.lower() or "Fast" in resume_text.lower() or "fast" in resume_text.lower():
        return True
    else:
        return False
def check_database_skills(resume_text):
    if "database" in resume_text.lower() or "Database" in resume_text.lower() or "sql" in resume_text.lower() or "SQL" in resume_text.lower() or "nosql" in resume_text.lower() or "NoSQL" in resume_text.lower() or "mongodb" in resume_text.lower() or "MongoDB" in resume_text.lower() or "postgresql" in resume_text.lower() or "PostgreSQL" in resume_text.lower() or "mysql" in resume_text.lower() or "MySQL" in resume_text.lower():
        return True
    else:
        return False
def github_skills(resume_text):
    if "github" in resume_text.lower() or "GitHub" in resume_text.lower() or "git" in resume_text.lower() or "Git" in resume_text.lower():
        return True
    else:
        return False
def calculate_score(strengths, weaknesses, missing_keywords):
    score = 50

    score = score + (len(strengths) * 10)
    score = score - (len(weaknesses) * 5)
    score = score - (len(missing_keywords) * 3)

    if score > 100:
        score = 100

    if score < 0:
        score = 0

    return score
def analyze_resume_basic(resume_text, target_role, experience_level):
    strengths = []
    weaknesses = []
    missing_keywords = []

    length_feedback = check_resume_length(resume_text)

    if check_projects(resume_text):
        strengths.append("Resume includes project experience.")
    else:
        weaknesses.append("Projects section is missing or weak.")

    if check_python_skills(resume_text):
        strengths.append("Python skill is mentioned.")
    else:
        missing_keywords.append("Python")

    if check_api_skills(resume_text):
        strengths.append("API/backend experience is mentioned.")
    else:
        missing_keywords.append("REST API")

    if check_database_skills(resume_text):
        strengths.append("Database knowledge is mentioned.")
    else:
        missing_keywords.append("Database / SQL")

    if github_skills(resume_text):
        strengths.append("Git/GitHub is mentioned.")
    else:
        missing_keywords.append("GitHub")

    score = calculate_score(strengths, weaknesses, missing_keywords)

    summary = "This is a basic resume analysis for the role of " + target_role + "."

    improvement_suggestions = [
        "Add measurable achievements.",
        "Mention deployed project links.",
        "Add technologies used in each project.",
        "Customize the resume according to the target role.",
        "Add GitHub, portfolio, or LinkedIn links if missing."
    ]

    ats_feedback = "Basic ATS check completed. AI-based feedback will be added in the next phase."

    response = create_resume_response(
        score,
        summary,
        experience_level,
        length_feedback,
        strengths,
        weaknesses,
        missing_keywords,
        improvement_suggestions,
        ats_feedback
    )

    return response
def validate_resume_request(data):
    required_fields = ["resume_text", "target_role", "experience_level"]

    for field in required_fields:
        if field not in data:
            return False, field + " is required."

    if len(data["resume_text"]) < 100:
        return False, "resume_text must be at least 100 characters long."

    if len(data["target_role"]) < 2:
        return False, "target_role must be at least 2 characters long."

    if len(data["experience_level"]) < 2:
        return False, "experience_level must be at least 2 characters long."

    return True, "Valid request."


def create_resume_response(
    overall_score,
    summary,
    experience_level,
    length_feedback,
    strengths,
    weaknesses,
    missing_keywords,
    improvement_suggestions,
    ats_feedback
):
    return {
        "overall_score": overall_score,
        "summary": summary,
        "experience_level": experience_level,
        "length_feedback": length_feedback,
        "strengths": strengths,
        "weaknesses": weaknesses,
        "missing_keywords": missing_keywords,
        "improvement_suggestions": improvement_suggestions,
        "ats_feedback": ats_feedback
    }


def create_error_response(message):
    return {
        "success": False,
        "error": message
    }
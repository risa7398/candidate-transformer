import uuid


def create_empty_candidate():
    return {
        "candidate_id": str(uuid.uuid4()),
        "full_name": None,
        "emails": [],
        "phones": [],
        "location": {
            "city": None,
            "region": None,
            "country": None
        },
        "links": {
            "linkedin": None,
            "github": None,
            "portfolio": None,
            "other": []
        },
        "headline": None,
        "years_experience": None,
        "skills": [],
        "experience": [],
        "education": [],
        "provenance": [],
        "overall_confidence": 0.0
    }
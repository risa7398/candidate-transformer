from src.normalizer import normalize_email, normalize_phone, normalize_skills
from src.confidence import calculate_overall_confidence


def merge_sources(candidate, csv_data, resume_data):
    """
    Merge recruiter CSV and extracted resume data into one canonical profile.
    """

    # Recruiter CSV gets higher priority
    candidate["full_name"] = csv_data.get("name")
    candidate["headline"] = csv_data.get("title")

    # Emails
    email = normalize_email(csv_data.get("email")) or normalize_email(resume_data.get("email"))
    if email:
        candidate["emails"] = [email]
        candidate["provenance"].append({
            "field": "emails",
            "source": "Recruiter CSV" if csv_data.get("email") else "Resume",
            "method": "direct"
        })

    # Phones
    phone = normalize_phone(csv_data.get("phone")) or normalize_phone(resume_data.get("phone"))
    if phone:
        candidate["phones"] = [phone]
        candidate["provenance"].append({
            "field": "phones",
            "source": "Recruiter CSV" if csv_data.get("phone") else "Resume",
            "method": "normalized"
        })

    # Skills
    candidate["skills"] = normalize_skills(resume_data.get("skills", []))
    if candidate["skills"]:
        candidate["provenance"].append({
            "field": "skills",
            "source": "Resume",
            "method": "keyword extraction"
        })

    # Experience
    candidate["experience"] = resume_data.get("experience", [])

    if candidate["experience"]:
        candidate["provenance"].append({
            "field": "experience",
            "source": "Resume",
            "method": "pattern extraction"
        })

    # Education
    candidate["education"] = resume_data.get("education", [])

    if candidate["education"]:
        candidate["provenance"].append({
            "field": "education",
            "source": "Resume",
            "method": "pattern extraction"
        })

    # Calculate overall confidence
    candidate["overall_confidence"] = calculate_overall_confidence(
        candidate["provenance"]
    )

    return candidate
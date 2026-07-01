import re


def extract_resume_data(text):
    """
    Extract structured information from resume text.
    """

    data = {
        "email": None,
        "phone": None,
        "skills": [],
        "experience": [],
        "education": []
    }

    # Email
    email = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    if email:
        data["email"] = email.group()

    # Phone
    phone = re.search(r'(\+91[\s-]?)?[6-9]\d{9}', text)
    if phone:
        data["phone"] = phone.group()

    # Skills
    skill_list = [
        "Python",
        "Java",
        "SQL",
        "Machine Learning",
        "Flask",
        "Git",
        "Docker"
    ]

    for skill in skill_list:
        if skill.lower() in text.lower():
            data["skills"].append(skill)

    # Experience
    exp_pattern = r'(.+?)\sat\s(.+?)\n(.*?)\n'
    matches = re.findall(exp_pattern, text, re.MULTILINE)

    for title, company, duration in matches:
        data["experience"].append({
            "title": title.strip(),
            "company": company.strip(),
            "duration": duration.strip()
        })

    # Education
    if "B.E." in text:
        data["education"].append({
            "degree": "B.E.",
            "field": "Artificial Intelligence and Machine Learning"
        })

    return data
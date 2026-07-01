# Normalizer module
import re
import phonenumbers
from dateutil import parser as date_parser


def normalize_email(email):
    if not email:
        return None
    return email.strip().lower()


def normalize_phone(phone):
    if not phone:
        return None

    try:
        parsed = phonenumbers.parse(str(phone), "IN")
        if phonenumbers.is_valid_number(parsed):
            return phonenumbers.format_number(
                parsed,
                phonenumbers.PhoneNumberFormat.E164
            )
    except:
        pass

    return None


def normalize_skills(skills):
    canonical = {
        "python": "Python",
        "java": "Java",
        "sql": "SQL",
        "machine learning": "Machine Learning",
        "ml": "Machine Learning",
        "flask": "Flask",
        "git": "Git",
        "docker": "Docker"
    }

    normalized = []

    for skill in skills:
        s = skill.strip().lower()
        normalized.append(canonical.get(s, skill.strip()))

    return list(dict.fromkeys(normalized))


def normalize_date(date_text):
    if not date_text:
        return None

    try:
        return date_parser.parse(date_text).strftime("%Y-%m")
    except:
        return None


def clean_text(text):
    return re.sub(r"\s+", " ", text).strip()
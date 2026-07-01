# Validator module
def validate(candidate):
    required = [
        "candidate_id",
        "full_name",
        "emails",
        "phones",
        "skills"
    ]

    missing = []

    for field in required:
        if field not in candidate:
            missing.append(field)

    return {
        "valid": len(missing) == 0,
        "missing_fields": missing
    }
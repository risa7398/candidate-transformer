FIELD_CONFIDENCE = {
    "Recruiter CSV": 0.95,
    "Resume": 0.80
}


def calculate_overall_confidence(provenance):
    if not provenance:
        return 0.0

    scores = []

    for item in provenance:
        source = item.get("source")
        scores.append(FIELD_CONFIDENCE.get(source, 0.5))

    return round(sum(scores) / len(scores), 2)
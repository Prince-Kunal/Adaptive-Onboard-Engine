# Matcher service placeholder

def match_skills(extracted: list[str], required: list[str]) -> list[str]:
    """Return list of missing skills (required not in extracted)."""
    return [skill for skill in required if skill not in extracted]

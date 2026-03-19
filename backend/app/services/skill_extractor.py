import re
from rapidfuzz import fuzz

SKILLS = [
    "Python", "JavaScript", "React", "Node.js",
    "MongoDB", "SQL", "C++", "Java",
    "HTML", "CSS", "TypeScript", "Express"
]

def clean_text(text: str) -> str:
    """Convert formatting to lowercase, remove special characters, keep alphanumeric + spaces."""
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def extract_skills(text: str) -> list[str]:
    """Convert raw text into structured skills using exact boundaries and fuzzy fallback."""
    if not text:
        return []
        
    text_lower = text.lower()
    cleaned_full_text = clean_text(text)
    
    extracted = set()
    
    for skill in SKILLS:
        skill_lower = skill.lower()
        
        # 1. Exact word match (regex with boundaries)
        # handle special characters safely 
        if skill_lower == "c++":
            pattern = r'(?<![a-z0-9])c\+\+(?![a-z0-9])'
        elif skill_lower == "node.js":
            pattern = r'\bnode\.js\b'
        else:
            pattern = r'\b' + re.escape(skill_lower) + r'\b'
            
        if re.search(pattern, text_lower):
            extracted.add(skill)
            continue
            
        # 2. Fuzzy match (only if exact match fails)
        # Compare against FULL text, not just tokens
        skill_clean = clean_text(skill)
        
        score = fuzz.token_set_ratio(skill_clean, cleaned_full_text)
        
        if score >= 90:
            extracted.add(skill)
            continue
            
        # Optional: Handle spaced variations like "mongo db" vs "mongodb"
        # We process space-removed partial_ratio, but only for longer words
        # to strictly prevent 'java' matching inside 'javascript'
        if len(skill_clean) > 4:
            no_space_score = fuzz.partial_ratio(
                skill_clean.replace(" ", ""), 
                cleaned_full_text.replace(" ", "")
            )
            if no_space_score >= 90:
                extracted.add(skill)
                
    return sorted(list(extracted))

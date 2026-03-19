# Roadmap service placeholder

def generate_roadmap(missing_skills: list[str]) -> dict:
    """Generate a simple learning roadmap for each missing skill.
    Returns a dict mapping skill to a list of steps (level, concept, mini_project).
    Currently returns a static placeholder structure.
    """
    roadmap = {}
    for skill in missing_skills:
        roadmap[skill] = [
            {
                "level": "Beginner",
                "concept": f"Introduction to {skill}",
                "mini_project_idea": f"Build a tiny project using {skill} basics."
            },
            {
                "level": "Intermediate",
                "concept": f"Advanced {skill} concepts",
                "mini_project_idea": f"Extend the previous project with {skill} features."
            }
        ]
    return roadmap

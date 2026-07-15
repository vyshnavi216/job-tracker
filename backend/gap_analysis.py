"""
Skill gap analysis logic: normalization, set comparison, match scoring.
"""

import re
from typing import Dict, List

# Common synonyms → canonical form
SYNONYMS: Dict[str, str] = {
    "js": "javascript",
    "ts": "typescript",
    "py": "python",
    "react.js": "react",
    "reactjs": "react",
    "react js": "react",
    "node.js": "nodejs",
    "node": "nodejs",
    "node js": "nodejs",
    "vue.js": "vue",
    "vuejs": "vue",
    "angular.js": "angular",
    "angularjs": "angular",
    "next.js": "nextjs",
    "next js": "nextjs",
    "express.js": "express",
    "expressjs": "express",
    "postgres": "postgresql",
    "mongo": "mongodb",
    "k8s": "kubernetes",
    "tf": "tensorflow",
    "ml": "machine learning",
    "dl": "deep learning",
    "nlp": "natural language processing",
    "cv": "computer vision",
    "oop": "object oriented programming",
    "dsa": "data structures and algorithms",
    "ds": "data structures",
    "os": "operating systems",
    "dbms": "database management systems",
    "aws": "amazon web services",
    "gcp": "google cloud platform",
    "ci/cd": "ci cd",
    "ci cd pipelines": "ci cd",
    "rest": "rest apis",
    "restful": "rest apis",
    "restful apis": "rest apis",
    "graphql api": "graphql",
    "sql": "sql",
    "nosql": "nosql",
    "gen ai": "generative ai",
    "llm": "large language models",
    "llms": "large language models",
}


def normalize(skill: str) -> str:
    """Lowercase, strip punctuation/extra whitespace, apply synonym map."""
    skill = skill.lower().strip()
    # remove special chars except spaces and alphanumeric
    skill = re.sub(r"[^\w\s/]", "", skill)
    skill = re.sub(r"\s+", " ", skill).strip()
    return SYNONYMS.get(skill, skill)


def _flatten(skills_dict: dict) -> set:
    all_skills = (
        skills_dict.get("hard_skills", [])
        + skills_dict.get("concepts", [])
    )
    return {normalize(s) for s in all_skills if s.strip()}


def compute_gap(jd_skills: dict, resume_skills: dict) -> dict:
    """
    Compare JD skills vs resume skills.
    Returns matched, missing, bonus lists + match percentage.
    """
    jd_set = _flatten(jd_skills)
    resume_set = _flatten(resume_skills)

    matched = sorted(jd_set & resume_set)
    missing = sorted(jd_set - resume_set)
    bonus = sorted(resume_set - jd_set)

    match_pct = round(len(matched) / len(jd_set) * 100) if jd_set else 0

    return {
        "matched": matched,
        "missing": missing,
        "bonus": bonus,
        "match_percentage": match_pct,
        "jd_skill_count": len(jd_set),
        "resume_skill_count": len(resume_set),
    }

"""
All LLM calls via Groq (Llama 3.3 70B): skill extraction, question generation, answer evaluation,
and company-specific problem selection (LLM picks FROM our verified list — no hallucination).
"""

import json
import os
import re

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

_client = Groq(api_key=os.environ["GROQ_API_KEY"])
MODEL = "llama-3.3-70b-versatile"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _clean_json(raw: str) -> str:
    """Strip markdown code fences the model sometimes wraps JSON in."""
    raw = raw.strip()
    raw = re.sub(r"^```(?:json)?\s*", "", raw)
    raw = re.sub(r"\s*```$", "", raw)
    return raw.strip()


def _call(system: str, user: str) -> str:
    response = _client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user",   "content": user},
        ],
        temperature=0.2,
        response_format={"type": "json_object"},
    )
    return response.choices[0].message.content


# ---------------------------------------------------------------------------
# 1. Skill Extraction
# ---------------------------------------------------------------------------

_EXTRACTION_SYSTEM = """You are a precise technical skill extractor. Return ONLY valid JSON with this exact structure:
{
  "hard_skills": ["list of specific tools, languages, frameworks, libraries, platforms, databases"],
  "concepts": ["list of broader knowledge areas like System Design, OOP, REST APIs, Agile, Data Structures"]
}"""

_EXTRACTION_USER = """Extract every technical skill from the following text. Only include skills explicitly present or clearly implied. Normalize names consistently (e.g. "Node.js" not "NodeJS"). No duplicates.

Text:
{text}"""

def extract_skills(text: str) -> dict:
    raw = _call(_EXTRACTION_SYSTEM, _EXTRACTION_USER.format(text=text[:8000]))
    return json.loads(_clean_json(raw))


# ---------------------------------------------------------------------------
# 2. Interview Question Generation
# ---------------------------------------------------------------------------

_QUESTION_SYSTEM = """You are a senior technical interviewer. Return ONLY valid JSON with this exact structure:
{
  "questions": [
    {
      "question": "the interview question text",
      "gap_skill": "which missing skill this tests",
      "type": "conceptual or practical or experience",
      "why_asked": "one sentence explaining why this reveals the gap"
    }
  ]
}"""

_QUESTION_USER = """A candidate is missing these skills: {missing_skills}

Job context:
{jd_context}

Generate exactly {count} targeted interview questions that probe these specific gaps — not generic questions."""

def generate_questions(missing_skills: list, jd_context: str, count: int = 8) -> list:
    raw = _call(
        _QUESTION_SYSTEM,
        _QUESTION_USER.format(
            missing_skills=", ".join(missing_skills[:20]),
            jd_context=jd_context[:1500],
            count=count,
        ),
    )
    data = json.loads(_clean_json(raw))
    return data.get("questions", data) if isinstance(data, dict) else data


# ---------------------------------------------------------------------------
# 3. Company-specific Problem Selection (LLM picks from our verified list)
# ---------------------------------------------------------------------------

_COMPANY_PICK_SYSTEM = """You are a placement prep expert who knows which algorithmic topics and problem types each company focuses on in coding interviews.

You will be given a list of LeetCode problems (with their numbers). Your job is to select the most relevant ones for a specific company's interview style.

CRITICAL RULES:
- You MUST only return LC numbers from the provided list. Do NOT invent new numbers.
- Return ONLY valid JSON: {"selected": ["1", "42", "200", ...]}
- Select 12-18 problems that best match this company's known interview patterns."""

_COMPANY_PICK_USER = """Company: {company}
Role: {role}
Job context: {jd_context}

Available problems (LC number — name — difficulty):
{problem_catalog}

Select 12-18 LC numbers from the list above that are most likely to appear in a {company} interview for this role.
Consider the company's known interview style, industry, and the role requirements.
Return JSON: {{"selected": ["lc_number1", "lc_number2", ...]}}"""


def select_problems_for_company(company: str, role: str, jd_context: str, all_problems: list) -> list:
    """
    Ask the LLM to pick the most relevant problems for this company from our verified list.
    Returns a subset of all_problems — no hallucination possible since LLM only picks by index.
    """
    # Build a compact catalog string: "1 — Two Sum — Easy"
    catalog_lines = [f"{p['lc_number']} — {p['name']} — {p['difficulty']}" for p in all_problems]
    catalog_str   = "\n".join(catalog_lines)

    # Build a lookup by lc_number for fast retrieval
    by_number = {p["lc_number"]: p for p in all_problems}

    try:
        raw = _call(
            _COMPANY_PICK_SYSTEM,
            _COMPANY_PICK_USER.format(
                company=company,
                role=role or "software engineer",
                jd_context=jd_context[:800],
                problem_catalog=catalog_str,
            ),
        )
        data = json.loads(_clean_json(raw))
        selected_nums = data.get("selected", [])
        # Only return problems whose lc_number was in our list
        result = [by_number[n] for n in selected_nums if n in by_number]
        return result if result else []
    except Exception:
        return []


# ---------------------------------------------------------------------------
# 4. Answer Evaluation
# ---------------------------------------------------------------------------

_EVALUATION_SYSTEM = """You are a strict but fair technical interviewer evaluating a candidate's answer. Return ONLY valid JSON with this exact structure:
{
  "overall_score": 7.5,
  "scores": {
    "correctness": 8,
    "depth": 7,
    "clarity": 8,
    "relevance": 7
  },
  "verdict": "adequate",
  "strengths": ["specific things done well"],
  "improvements": ["specific gaps or mistakes to fix"],
  "ideal_answer_hints": ["key point 1", "key point 2", "key point 3"],
  "model_answer": "A complete, well-structured 3-5 sentence ideal answer that a strong candidate would give. Be specific, use correct terminology, and cover the key concepts a senior engineer would mention."
}
verdict must be one of: strong, adequate, needs_work, poor"""

_EVALUATION_USER = """Evaluate this candidate answer.

Question: {question}
Skill being tested: {gap_skill}
Candidate's answer: {answer}

Score each dimension 0-10: correctness (technically accurate?), depth (beyond surface level?), clarity (well structured?), relevance (actually answers the question?).
Also write a complete model_answer that demonstrates what an excellent response looks like."""

def evaluate_answer(question: str, answer: str, gap_skill: str) -> dict:
    raw = _call(
        _EVALUATION_SYSTEM,
        _EVALUATION_USER.format(question=question, answer=answer[:3000], gap_skill=gap_skill),
    )
    return json.loads(_clean_json(raw))

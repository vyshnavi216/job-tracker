"""
FastAPI backend for AI Placement Prep Copilot.

Routes:
  POST /api/analyze          — JD + resume text → skill extraction + gap analysis
  POST /api/analyze/pdf      — JD text + resume PDF upload → same output
  POST /api/questions        — missing skills → targeted interview questions
  POST /api/evaluate         — question + answer → score + feedback
  GET  /api/history          — all stored analyses
  GET  /api/history/patterns — recurring gaps across all analyses
  DELETE /api/history/{id}   — delete a stored entry
"""

import io
import os

import pypdf
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from database import delete_analysis, get_history, get_recurring_gaps, init_db, save_analysis
from gap_analysis import compute_gap
from llm import evaluate_answer, extract_skills, generate_questions, select_problems_for_company
from problems import get_all_topics, get_all_problems_flat, get_company_problems, get_problems_for_skills

# ---------------------------------------------------------------------------
app = FastAPI(title="AI Placement Prep Copilot", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

init_db()

# In-memory cache: company_key -> list of problems (so we don't call LLM repeatedly)
_company_problem_cache: dict = {}

# ---------------------------------------------------------------------------
# Request / Response models
# ---------------------------------------------------------------------------

class AnalyzeRequest(BaseModel):
    jd_text: str
    resume_text: str
    company: str = "Unknown"
    role: str = "Unknown"


class QuestionsRequest(BaseModel):
    missing_skills: list[str]
    jd_context: str
    count: int = 8


class EvaluateRequest(BaseModel):
    question: str
    answer: str
    gap_skill: str


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.post("/api/analyze")
async def analyze(req: AnalyzeRequest):
    """Extract skills from pasted JD + resume text and compute gap."""
    if not req.jd_text.strip() or not req.resume_text.strip():
        raise HTTPException(status_code=400, detail="jd_text and resume_text are required.")

    jd_skills     = extract_skills(req.jd_text)
    resume_skills = extract_skills(req.resume_text)
    gap           = compute_gap(jd_skills, resume_skills)
    entry_id      = save_analysis(req.company, req.role, req.jd_text, gap)

    return {
        "id":             entry_id,
        "company":        req.company,
        "role":           req.role,
        "jd_skills":      jd_skills,
        "resume_skills":  resume_skills,
        "gap":            gap,
    }


@app.post("/api/analyze/pdf")
async def analyze_pdf(
    jd_text:     str        = Form(...),
    company:     str        = Form("Unknown"),
    role:        str        = Form("Unknown"),
    resume_pdf:  UploadFile = File(...),
):
    """Extract skills from pasted JD text + uploaded resume PDF and compute gap."""
    if not jd_text.strip():
        raise HTTPException(status_code=400, detail="jd_text is required.")

    contents    = await resume_pdf.read()
    reader      = pypdf.PdfReader(io.BytesIO(contents))
    resume_text = "\n".join(page.extract_text() or "" for page in reader.pages)

    if not resume_text.strip():
        raise HTTPException(status_code=400, detail="Could not extract text from the PDF.")

    jd_skills     = extract_skills(jd_text)
    resume_skills = extract_skills(resume_text)
    gap           = compute_gap(jd_skills, resume_skills)
    entry_id      = save_analysis(company, role, jd_text, gap)

    return {
        "id":             entry_id,
        "company":        company,
        "role":           role,
        "jd_skills":      jd_skills,
        "resume_skills":  resume_skills,
        "gap":            gap,
    }


@app.post("/api/questions")
async def questions(req: QuestionsRequest):
    """Generate targeted interview questions for the given skill gaps."""
    if not req.missing_skills:
        raise HTTPException(status_code=400, detail="missing_skills list is empty.")

    count = max(1, min(req.count, 15))  # cap at 15
    qs = generate_questions(req.missing_skills, req.jd_context, count)
    return {"questions": qs}


@app.post("/api/evaluate")
async def evaluate(req: EvaluateRequest):
    """Evaluate a candidate's answer and return score + feedback."""
    if not req.answer.strip():
        raise HTTPException(status_code=400, detail="answer is required.")

    result = evaluate_answer(req.question, req.answer, req.gap_skill)
    return result


@app.get("/api/history")
async def history():
    """Return all stored job analyses, newest first."""
    return {"entries": get_history()}


@app.get("/api/history/patterns")
async def patterns():
    """Return the most frequently missing skills across all analyses."""
    return {"recurring_gaps": get_recurring_gaps()}


@app.get("/api/problems")
async def get_problems(
    skills:  str = "",
    company: str = "",
    role:    str = "",
    jd:      str = "",
):
    """
    Return gap-based problems by topic + company-specific problems.
    Company lookup order:
      1. Static curated list (instant, no LLM)
      2. In-memory cache from a previous LLM call for this company
      3. LLM selects from our verified problem list (no hallucination)
    """
    skill_list = [s.strip() for s in skills.split(",") if s.strip()] if skills else []
    grouped    = get_problems_for_skills(skill_list)

    company_probs = []
    canonical     = None
    ai_suggested  = False

    if company.strip():
        # Step 1: static list
        canonical, company_probs = get_company_problems(company)

        if not company_probs:
            # Step 2: check cache
            cache_key = company.lower().strip()
            if cache_key in _company_problem_cache:
                company_probs = _company_problem_cache[cache_key]
                canonical     = company.strip().title()
                ai_suggested  = True
            else:
                # Step 3: LLM picks from our verified flat list
                all_probs     = get_all_problems_flat()
                company_probs = select_problems_for_company(
                    company=company, role=role, jd_context=jd, all_problems=all_probs
                )
                if company_probs:
                    _company_problem_cache[cache_key] = company_probs
                    canonical    = company.strip().title()
                    ai_suggested = True

    return {
        "problems_by_topic": grouped,
        "company_problems":  company_probs,
        "company_matched":   canonical,
        "ai_suggested":      ai_suggested,   # tells frontend to show "AI-suggested" label
    }


@app.get("/api/problems/topics")
async def get_topics():
    """Return all available DSA topics."""
    return {"topics": get_all_topics()}


@app.delete("/api/history/{entry_id}")
async def delete_entry(entry_id: int):
    ok = delete_analysis(entry_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Entry not found.")
    return {"deleted": True}


# ---------------------------------------------------------------------------
# Serve frontend
# ---------------------------------------------------------------------------
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "..", "frontend")

@app.get("/")
async def serve_frontend():
    return FileResponse(os.path.join(FRONTEND_DIR, "index.html"))

app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


# ---------------------------------------------------------------------------
# Dev entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=False)

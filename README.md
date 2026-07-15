# AI Placement Prep Copilot

Paste a job description + your resume → get a skill gap analysis, targeted interview questions, answer evaluation, and longitudinal tracking of your gaps across companies.

**Completely free** — uses Gemini 1.5 Flash (1M tokens/day free tier).

---

## Setup (5 minutes)

### 1. Get a free Gemini API key

1. Go to [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
2. Click **Create API Key**
3. Copy the key

### 2. Set up the backend

```bash
cd backend

# Create a .env file with your key
echo "GEMINI_API_KEY=your_key_here" > .env

# Install dependencies
pip install -r requirements.txt

# Start the server
python main.py
```

The backend runs at `http://localhost:8000`.

### 3. Open the frontend

Just open `frontend/index.html` in your browser (Chrome recommended for speech-to-text).

No build step. No install. Just open the file.

---

## Features

| Feature | How to use |
|---------|-----------|
| **Skill gap analysis** | Paste JD + resume text (or upload PDF) → see matched / missing / bonus skills |
| **Match score** | Percentage of JD skills found on your resume |
| **Interview questions** | Auto-generated for your specific gaps, not generic questions |
| **Answer evaluation** | Type or speak your answer → get a score + feedback + ideal answer hints |
| **Speech-to-text** | Click 🎤 in Interview Prep (Chrome/Edge only, uses Web Speech API — free) |
| **History tracking** | Every analysis is saved locally in `backend/tracker.db` |
| **Recurring gaps** | See which skills are missing most across all companies you've applied to |

---

## Project structure

```
├── backend/
│   ├── main.py          # FastAPI app (all routes)
│   ├── llm.py           # Gemini API calls
│   ├── gap_analysis.py  # Skill normalization + set comparison
│   ├── database.py      # SQLite storage
│   └── requirements.txt
├── frontend/
│   └── index.html       # React app (no build needed — CDN)
├── .env.example
└── README.md
```

---

## API endpoints (if you want to extend it)

| Method | Path | Description |
|--------|------|-------------|
| POST | `/api/analyze` | JD + resume text → gap analysis |
| POST | `/api/analyze/pdf` | JD text + resume PDF upload → gap analysis |
| POST | `/api/questions` | Missing skills → interview questions |
| POST | `/api/evaluate` | Question + answer → score + feedback |
| GET  | `/api/history` | All stored analyses |
| GET  | `/api/history/patterns` | Recurring gaps across all analyses |
| DELETE | `/api/history/{id}` | Delete a stored entry |

Interactive docs at `http://localhost:8000/docs` once the server is running.

---

## Deployment (free)

- **Backend**: [Render](https://render.com) — free tier, connect your repo, set `GEMINI_API_KEY` in environment variables
- **Frontend**: [Vercel](https://vercel.com) or [Netlify](https://netlify.com) — drag and drop `frontend/index.html`
- Update `API` constant in `frontend/index.html` to your Render URL before deploying frontend

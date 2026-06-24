# Mental Coach AI

A full-stack LLM application that pairs a **FastAPI** backend (Python) with a **Next.js** frontend (TypeScript + Tailwind CSS). The AI acts as a supportive mental coach — helping users reflect, set goals, and build better habits — powered by Anthropic's Claude API (with OpenAI as a supported alternative).

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Tech Stack](#tech-stack)
3. [Project Structure](#project-structure)
4. [Prerequisites](#prerequisites)
5. [Backend Setup](#backend-setup)
6. [Frontend Setup](#frontend-setup)
7. [Local Development](#local-development)
8. [Environment Variables](#environment-variables)
9. [Deployment (Vercel)](#deployment-vercel)
10. [Switching to OpenAI](#switching-to-openai)
11. [Git Commit Convention](#git-commit-convention)

---

## Project Overview

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Backend | FastAPI + Anthropic SDK | Exposes `POST /api/chat`, calls Claude with a mental coach system prompt |
| Frontend | Next.js 14 + Tailwind CSS | Chat UI with streaming-style UX, suggestion chips, and a built-in mock mode |
| Deployment | Vercel | Hosts both the Next.js frontend and the Python backend as serverless functions |

The frontend includes a **mock API route** (`frontend/src/app/api/chat/route.ts`) so the UI can be tested locally with no backend or API key.

---

## Tech Stack

- **Runtime**: Python 3.12 (managed by `uv`), Node.js 18+
- **Backend**: FastAPI, Uvicorn, Pydantic, `anthropic` SDK, `python-dotenv`
- **Frontend**: Next.js 14, React 18, Tailwind CSS, TypeScript
- **Package management**: `uv` (Python), `npm` (Node)
- **Deployment**: Vercel (via `vercel.json`)

---

## Project Structure

```
.
├── api/
│   ├── index.py          # FastAPI app — POST /api/chat endpoint
│   └── README.md         # Backend-specific setup notes
├── frontend/
│   ├── src/
│   │   └── app/
│   │       ├── api/chat/
│   │       │   └── route.ts   # Mock chat route (no API key needed)
│   │       ├── page.tsx        # Main chat UI
│   │       ├── layout.tsx      # Root layout + metadata
│   │       └── globals.css     # Tailwind base styles
│   ├── .env.local              # Local env vars (git-ignored)
│   ├── .env.production         # Production env vars
│   ├── package.json
│   └── README.md               # Frontend-specific run instructions
├── docs/
│   └── GIT_SETUP.md
├── INSTRUCTIONS.md             # Step-by-step challenge walkthrough
├── vercel.json                 # Vercel build config for dual frontend+backend
├── pyproject.toml
└── requirements.txt
```

---

## Prerequisites

| Tool | Install |
|------|---------|
| Python 3.12 | Managed automatically by `uv` |
| `uv` | `pip install uv` |
| Node.js 18+ | [nvm](https://github.com/nvm-sh/nvm): `nvm install 22 && nvm use 22` |
| Anthropic API key | [console.anthropic.com](https://console.anthropic.com) — only needed for the real backend |

---

## Backend Setup

```bash
# From the repo root
uv sync                              # Creates .venv/ and installs Python dependencies
export ANTHROPIC_API_KEY=sk-ant-...  # Set your Anthropic key in the shell
uv run uvicorn api.index:app --reload
```

The API is now running at `http://localhost:8000`.

**Endpoints:**

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/` | Health check — returns `{"status": "ok"}` |
| `POST` | `/api/chat` | Send `{"message": "..."}`, receive `{"reply": "..."}` |

Interactive docs: `http://localhost:8000/docs`

---

## Frontend Setup

```bash
cd frontend
npm install
npm run dev        # Starts at http://localhost:3000
```

### Mock mode (no API key needed)

By default, `frontend/.env.local` sets `NEXT_PUBLIC_API_URL=` (empty), so the frontend calls the built-in Next.js mock route and returns canned responses. No backend or API key required.

To use the real backend, edit `frontend/.env.local`:

```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

## Local Development

Run both servers in parallel:

```bash
# Terminal 1 — backend
export ANTHROPIC_API_KEY=sk-ant-...
uv run uvicorn api.index:app --reload

# Terminal 2 — frontend
cd frontend && npm run dev
```

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API docs | http://localhost:8000/docs |

---

## Environment Variables

### Backend

| Variable | Required | Description |
|----------|----------|-------------|
| `ANTHROPIC_API_KEY` | Yes (Claude — default) | Your Anthropic secret key (`sk-ant-...`) from [console.anthropic.com](https://console.anthropic.com) |
| `OPENAI_API_KEY` | Yes (if using OpenAI) | Your OpenAI secret key — only needed when switching the backend to the OpenAI provider (see [Switching to OpenAI](#switching-to-openai)) |

### Frontend (`frontend/.env.local`)

| Variable | Default | Description |
|----------|---------|-------------|
| `NEXT_PUBLIC_API_URL` | _(empty)_ | Base URL of the backend. Empty = use mock route. Set to `http://localhost:8000` for real backend. |

---

## Deployment (Vercel)

`vercel.json` at the repo root configures both builds together:

```json
{
  "builds": [
    { "src": "frontend/package.json", "use": "@vercel/next" },
    { "src": "api/index.py",          "use": "@vercel/python" }
  ],
  "routes": [
    { "src": "/api/(.*)", "dest": "/api/index.py" },
    { "src": "/(.*)",     "dest": "frontend/$1" }
  ]
}
```

**Steps:**

```bash
npm install -g vercel
vercel
```

Follow the prompts, then add `ANTHROPIC_API_KEY` in your Vercel project's **Settings → Environment Variables**.

---

## Switching to OpenAI

The backend ships with the **Anthropic SDK** and `claude-sonnet-4-6` as the default model. To switch to OpenAI:

1. **Install the OpenAI package** (already listed as an optional dependency in `pyproject.toml`, or add it with `uv add openai`).

2. **Edit `api/index.py`** — swap the Anthropic client block for:

   ```python
   from openai import OpenAI

   client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
   ```

3. **Update the `chat` endpoint** to call the OpenAI chat completions API:

   ```python
   response = client.chat.completions.create(
       model="gpt-4o",
       messages=[
           {"role": "system", "content": "You are a supportive mental coach."},
           {"role": "user", "content": request.message},
       ],
   )
   return {"reply": response.choices[0].message.content}
   ```

4. **Set the environment variable** before starting the server:

   ```bash
   export OPENAI_API_KEY=sk-...
   uv run uvicorn api.index:app --reload
   ```

5. In production, add `OPENAI_API_KEY` (instead of `ANTHROPIC_API_KEY`) to your Vercel **Settings → Environment Variables**.

---

## Git Commit Convention

This project follows the **Conventional Commits** specification.

```
<type>(<scope>): <short summary>

[optional body]

[optional footer]
```

### Types

| Type | When to use |
|------|-------------|
| `feat` | A new feature |
| `fix` | A bug fix |
| `docs` | Documentation changes only |
| `style` | Formatting, missing semicolons, etc. — no logic change |
| `refactor` | Code change that is neither a fix nor a feature |
| `test` | Adding or updating tests |
| `chore` | Build process, dependency updates, tooling |

### Scope (optional)

Use the area of the codebase affected, e.g. `api`, `frontend`, `docs`, `config`.

### Rules

- Use the **imperative mood** in the summary: *"add feature"* not *"added feature"*
- Keep the summary line under **72 characters**
- Do **not** end the summary with a period
- Reference issues or PRs in the footer: `Closes #42`

### Examples

```
feat(frontend): add suggestion chips to welcome screen

fix(api): return 400 when message body is empty

docs(readme): add commit message convention section

chore(frontend): bump next.js to 14.2.35
```

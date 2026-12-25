# AI Blog

> **Live demo:** [ai-blog-kt65.onrender.com](https://ai-blog-kt65.onrender.com) · **Repository:** [OlehDatsyk/ai-blog](https://github.com/OlehDatsyk/ai-blog)
>
> Hosted on Render's free plan, so the first visit after a quiet spell can take up to a minute while the service wakes up.

An AI-powered blogging platform built with **FastAPI**, **SQLite**, **Markdown**, and the **OpenAI Responses API**.

Write, edit, and publish blog posts with AI assistance for drafting articles, improving writing, fixing grammar, generating SEO metadata, titles, summaries, and tags - all from a clean, responsive, dark-mode-capable dashboard.

> New to Python, VS Code, Git, or Claude Code? Read **[INSTRUCTION.md](INSTRUCTION.md)** instead - it's a zero-assumptions, step-by-step guide for absolute beginners.

---

## Table of Contents

- [Features](#features)
- [AI Features](#ai-features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Quick Start](#quick-start)
- [Configuration](#configuration)
- [Running the App](#running-the-app)
- [Running Tests](#running-tests)
- [API Overview](#api-overview)
- [Architecture](#architecture)
- [Developing with Claude Code](#developing-with-claude-code)
- [License](#license)

---

## Features

| Feature | Description |
|---|---|
| **Blog Dashboard** | View, search, filter, publish/unpublish, and delete every post in one table. |
| **Post Editor** | Split-view Markdown editor with live preview, categories, tags, excerpt, and SEO fields. |
| **Markdown Support** | Posts are authored in Markdown and rendered to sanitized HTML on the public site. |
| **Categories** | Organize posts into single categories with auto-generated slugs. |
| **Tags** | Attach multiple free-form tags to posts; new tags are created automatically. |
| **Search** | Full-text search across post titles, excerpts, and content. |
| **SEO** | Per-post SEO title, meta description, and Open Graph tags; AI-assisted optimization. |
| **Dark Mode** | System-aware, user-toggleable dark theme persisted in `localStorage`. |
| **Responsive Design** | Mobile-first layout that adapts down to small phone screens. |

## AI Features

All AI features are powered by the **OpenAI Responses API** (`client.responses.create`), wrapped in [`app/ai/client.py`](app/ai/client.py) and [`app/ai/service.py`](app/ai/service.py).

| Feature | Endpoint | What it does |
|---|---|---|
| Generate articles | `POST /api/ai/generate-article` | Drafts a full title + Markdown article from a topic, tone, length, and keywords. |
| Improve writing | `POST /api/ai/improve-writing` | Rewrites existing content for clarity, flow, and engagement. |
| SEO optimization | `POST /api/ai/seo-optimize` | Generates an SEO title, meta description, and keyword suggestions. |
| Grammar correction | `POST /api/ai/grammar-correction` | Fixes spelling, grammar, and punctuation while preserving meaning. |
| Generate titles | `POST /api/ai/generate-titles` | Suggests several candidate titles for existing content. |
| Generate summaries | `POST /api/ai/generate-summary` | Produces a short excerpt/summary for existing content. |
| Generate tags | `POST /api/ai/generate-tags` | Suggests relevant tags based on the post's content. |

All of these are available directly from the **AI Tools** toolbar in the post editor.

## Technology Stack

- **Python 3.11+**
- **FastAPI** - web framework and JSON API
- **SQLite** (via **SQLAlchemy 2.0**) - embedded database, zero setup
- **Jinja2** - server-rendered HTML templates
- **Markdown** - post authoring format, rendered with `python-markdown` + `bleach` sanitization
- **Vanilla HTML / CSS / JavaScript** - no frontend build step required
- **OpenAI Responses API** - AI-assisted writing features

## Project Structure

```
ai-blog/
├── app/
│   ├── main.py # FastAPI app factory & entry point
│   ├── config.py # Settings (env vars / .env)
│   ├── database.py # SQLAlchemy engine & session
│   ├── models.py # ORM models: Post, Category, Tag
│   ├── schemas.py # Pydantic request/response schemas
│   ├── crud.py # Database access layer
│   ├── ai/
│   │   ├── client.py # OpenAI Responses API wrapper
│   │   ├── prompts.py # Prompt templates
│   │   └── service.py # AI feature implementations
│   ├── routers/
│   │   ├── posts.py # Post JSON API
│   │   ├── categories.py # Category JSON API
│   │   ├── tags.py # Tag JSON API
│   │   ├── ai.py # AI feature JSON API
│   │   └── pages.py # Server-rendered HTML pages
│   ├── utils/
│   │   ├── slugify.py # URL slug generation
│   │   ├── markdown_utils.py # Markdown rendering & excerpts
│   │   └── seo.py # Default SEO helpers
│   ├── templates/ # Jinja2 HTML templates
│   └── static/
│       ├── css/ # Stylesheets (incl. dark mode)
│       └── js/ # Vanilla JS (no build step)
├── tests/ # Pytest test suite
├── data/ # SQLite database file lives here
├── requirements.txt
├── pyproject.toml
├── .env.example
├── run.py # `python run.py` to start the server
├── Start App.bat # Windows one-click launcher
├── Start App (Mac).command # macOS one-click launcher
├── README.md
└── INSTRUCTION.md # Beginner's setup guide
```

## Quick Start

If you already have Python 3.11+, Git, and a terminal you're comfortable with:

```bash
git clone <your-fork-url> ai-blog
cd ai-blog
python -m venv .venv
source .venv/bin/activate # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env # then edit .env and add your OPENAI_API_KEY
python run.py
```

Visit **http://127.0.0.1:8000**.

If any of that felt unfamiliar, use **[INSTRUCTION.md](INSTRUCTION.md)** instead - or double-click `Start App.bat` (Windows) / `Start App (Mac).command` (macOS) after configuring your `.env` file once.

## Configuration

All configuration lives in environment variables, loaded from a `.env` file at the project root (see [`app/config.py`](app/config.py)). Copy `.env.example` to `.env` and adjust as needed:

| Variable | Default | Description |
|---|---|---|
| `APP_NAME` | `AI Blog` | Display name used in page titles and the footer. |
| `APP_ENV` | `development` | Environment label (informational). |
| `DEBUG` | `true` | Enables Uvicorn auto-reload. |
| `HOST` | `127.0.0.1` | Interface the server binds to. |
| `PORT` | `8000` | Port the server listens on. |
| `DATABASE_URL` | `sqlite:///data/blog.db` | SQLAlchemy database URL. |
| `OPENAI_API_KEY` | *(empty)* | Required for AI features. Get one at platform.openai.com. |
| `OPENAI_MODEL` | `gpt-4o-mini` | Model used for all AI requests. |
| `SECRET_KEY` | *(placeholder)* | Reserved for future session/auth use; change it if deploying. |
| `POSTS_PER_PAGE` | `9` | Posts per page on the public homepage. |

The app runs and the blog fully functions **without** an OpenAI API key - only the AI Tools buttons in the editor will show a friendly error until one is configured.

## Running the App

```bash
python run.py
```

or directly with Uvicorn:

```bash
uvicorn app.main:app --reload
```

The database schema is created automatically on first run (see the `lifespan` handler in `app/main.py`) - there is no separate migration step to run.

## Running Tests

```bash
pytest
```

Tests use a temporary, isolated SQLite database per test session and mock all OpenAI API calls - no network access or API key is required to run the suite.
GitHub Actions runs the suite on every push to `main` and every pull request.

## API Overview

Interactive API documentation is available once the server is running:

- Swagger UI: **http://127.0.0.1:8000/docs**
- ReDoc: **http://127.0.0.1:8000/redoc**

| Resource | Base path |
|---|---|
| Posts | `/api/posts` |
| Categories | `/api/categories` |
| Tags | `/api/tags` |
| AI features | `/api/ai` |
| Health check | `/health` |

## Architecture

- **Layered backend**: routers (`app/routers/`) handle HTTP concerns only; `app/crud.py` owns all database queries; `app/models.py`/`app/schemas.py` separate the ORM layer from the API contract.
- **AI isolation**: every OpenAI call goes through `app/ai/client.py`, so the rest of the app never talks to the OpenAI SDK directly. Prompts live in `app/ai/prompts.py` for easy tuning.
- **No frontend build step**: templates are server-rendered Jinja2, and all interactivity is vanilla JavaScript that calls the JSON API - nothing to compile or bundle.
- **SQLite**: a single-file database is ideal for a personal or small-team blog and requires no separate server process.

## Developing with Claude Code

This project is designed to be developed and maintained using [Claude Code](https://docs.claude.com/en/docs/claude-code) from within VS Code's integrated terminal. See **[INSTRUCTION.md](INSTRUCTION.md)** for a full walkthrough of generating features, refactoring, debugging, documenting, and optimizing this codebase with Claude Code.

## License

MIT - see [LICENSE](LICENSE).

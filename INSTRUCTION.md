# AI Blog - Complete Beginner's Guide

Welcome! This guide assumes you have **never** used Python, Git, Visual Studio Code, a terminal, virtual environments, FastAPI, or any API before. Every step is spelled out - nothing is assumed. Just follow along in order.

If you get stuck at any point, jump to the [Troubleshooting](#troubleshooting) or [FAQ](#faq) section - most first-time problems are already answered there.

---

## Table of Contents

- [AI Blog - Complete Beginner's Guide](#ai-blog---complete-beginners-guide)
  - [Table of Contents](#table-of-contents)
  - [1. What This Project Is](#1-what-this-project-is)
  - [2. Installing Python](#2-installing-python)
    - [Windows](#windows)
    - [macOS](#macos)
  - [3. Installing Git](#3-installing-git)
    - [Windows](#windows-1)
    - [macOS](#macos-1)
  - [4. Installing Visual Studio Code](#4-installing-visual-studio-code)
  - [5. Recommended VS Code Extensions](#5-recommended-vs-code-extensions)
  - [6. Opening the Project](#6-opening-the-project)
  - [7. What Is a Virtual Environment (and Why You Need One)](#7-what-is-a-virtual-environment-and-why-you-need-one)
  - [8. Creating the Virtual Environment](#8-creating-the-virtual-environment)
  - [9. Activating the Virtual Environment](#9-activating-the-virtual-environment)
  - [10. Installing Dependencies](#10-installing-dependencies)
  - [11. Creating Your `.env` File](#11-creating-your-env-file)
  - [12. Getting an OpenAI API Key](#12-getting-an-openai-api-key)
  - [13. Running the Application](#13-running-the-application)
  - [14. Using the One-Click Startup Scripts](#14-using-the-one-click-startup-scripts)
  - [15. Testing the Application](#15-testing-the-application)
  - [16. Using Every Feature](#16-using-every-feature)
    - [Browsing the public blog](#browsing-the-public-blog)
    - [The Dashboard (managing posts)](#the-dashboard-managing-posts)
    - [The Editor (writing posts)](#the-editor-writing-posts)
    - [AI-assisted writing features](#ai-assisted-writing-features)
    - [Categories and Tags](#categories-and-tags)
  - [Troubleshooting](#troubleshooting)
  - [FAQ](#faq)
  - [Common Mistakes](#common-mistakes)
  - [Security Recommendations](#security-recommendations)
  - [Next Learning Steps](#next-learning-steps)

---

## 1. What This Project Is

AI Blog is a self-hosted blogging platform. You write posts in Markdown, organize them with categories and tags, and can use OpenAI's API to help generate articles, fix grammar, write SEO descriptions, and more. It runs on your own computer using a small local web server - nothing needs to be "deployed" for you to use it.

It is built with:
- **Python** - the programming language the whole backend is written in.
- **FastAPI** - a Python framework for building web applications and APIs.
- **SQLite** - a simple, file-based database (no separate database server needed).

You do not need to understand any of these deeply to run the project - just follow the steps below.

---

## 2. Installing Python

The project requires **Python 3.11 or newer**.

### Windows
1. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/).
2. Click the yellow **Download Python** button (it auto-detects Windows).
3. Run the downloaded installer.
4. **Very important:** on the first installer screen, check the box **"Add python.exe to PATH"** at the bottom before clicking anything else.
5. Click **Install Now** and wait for it to finish.
6. Open a terminal (see [Section 6](#6-opening-the-project) if you're not sure how) and type:
   ```
   python --version
   ```
   You should see something like `Python 3.12.1`. If you see an error instead, see [Troubleshooting](#troubleshooting).

### macOS
1. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/).
2. Download the macOS installer and run it, clicking through the default options.
3. Open the **Terminal** app (press `Cmd + Space`, type "Terminal", press Enter).
4. Type:
   ```
   python3 --version
   ```
   You should see something like `Python 3.12.1`.

> **Note for macOS:** on Mac, the command is always `python3`, not `python`. Keep this in mind throughout this guide - wherever you see `python`, macOS users should type `python3` unless you're already inside an activated virtual environment (Section 9 explains why that changes things).

---

## 3. Installing Git

Git lets you download ("clone") and version-control code. You may not strictly need it if you already have the project files, but it's worth having installed.

### Windows
1. Go to [https://git-scm.com/download/win](https://git-scm.com/download/win).
2. Download and run the installer, accepting the default options throughout (they're fine for beginners).
3. Open a terminal and type `git --version` to confirm it installed.

### macOS
1. Open **Terminal** and type:
   ```
   git --version
   ```
2. If Git isn't installed, macOS will prompt you to install the "Command Line Developer Tools" - click **Install** and wait for it to finish.

---

## 4. Installing Visual Studio Code

Visual Studio Code (VS Code) is a free code editor.

1. Go to [https://code.visualstudio.com/](https://code.visualstudio.com/).
2. Download the version for your operating system.
3. Run the installer, accepting the default options.
4. Open VS Code once to confirm it launches.

---

## 5. Recommended VS Code Extensions

Once VS Code is open, click the **Extensions** icon in the left sidebar (it looks like four squares) and install these:

| Extension | Publisher | Why you need it |
|---|---|---|
| Python | Microsoft | Syntax highlighting, autocomplete, and lets VS Code find your virtual environment |
| Pylance | Microsoft | Better code intelligence for Python (usually installs automatically with the Python extension) |
| Jinja | wholroyd (or similar) | Syntax highlighting for the `.html` template files in `app/templates/` |

To install any of these: type the name in the Extensions search box, click the entry, click **Install**.

---

## 6. Opening the Project

1. Open VS Code.
2. Go to **File -> Open Folder...**
3. Select the `ai-blog` project folder (the one containing `run.py`, `README.md`, `app/`, etc.) and click **Select Folder**.
4. Open a terminal **inside VS Code**: go to **Terminal -> New Terminal** (or press `` Ctrl+` `` on Windows, `` Cmd+` `` on Mac). This opens a terminal already pointed at your project folder - you won't need to navigate anywhere.

All commands in the rest of this guide are typed into that terminal panel.

---

## 7. What Is a Virtual Environment (and Why You Need One)

A **virtual environment** ("venv") is an isolated, private copy of Python just for this project. Without one, every Python package you install goes into one shared, global location on your computer - which causes version conflicts between different projects over time.

A virtual environment solves this by giving each project its own private set of installed packages, completely separate from your system Python and from other projects. This project is set up to use one, and it's standard practice for all Python projects.

---

## 8. Creating the Virtual Environment

In the VS Code terminal, from inside the project folder, run:

**Windows:**
```
python -m venv .venv
```

**macOS:**
```
python3 -m venv .venv
```

This creates a new folder named `.venv` inside your project. That folder contains a private copy of Python and will hold every package you install in the next steps. You only need to do this once - if `.venv` already exists, skip this step.

---

## 9. Activating the Virtual Environment

"Activating" tells your terminal to use the private Python inside `.venv` instead of your system Python.

**Windows (Command Prompt or PowerShell):**
```
.venv\Scripts\activate
```

**macOS / Linux (bash or zsh):**
```
source .venv/bin/activate
```

You'll know it worked because your terminal prompt will now start with `(.venv)`, for example:
```
(.venv) C:\Users\you\ai-blog>
```

You need to activate the virtual environment **every time you open a new terminal** to work on this project. (The startup scripts in [Section 14](#14-using-the-one-click-startup-scripts) do this for you automatically.)

---

## 10. Installing Dependencies

With the virtual environment activated (you should see `(.venv)` in your prompt), install all the packages the project needs:

```
pip install -r requirements.txt
```

This reads the `requirements.txt` file and installs everything listed there (FastAPI, Uvicorn, SQLAlchemy, the OpenAI SDK, and more), all inside your `.venv` folder. This may take a minute or two the first time.

---

## 11. Creating Your `.env` File

The application reads its configuration (like your OpenAI API key) from a file named `.env` in the project's root folder. This file is intentionally **not** shared or committed to version control, because it can contain secret keys - you create your own copy locally.

1. In the project root folder, create a new file named exactly `.env` (VS Code: right-click the file explorer -> **New File** -> type `.env`).
2. Paste in the following, then fill in your own values where noted:

```env
# --- General ----------------------------------------------------
APP_NAME=AI Blog
APP_ENV=development
DEBUG=true
HOST=127.0.0.1
PORT=8000

# --- Database -----------------------------------------------------
# Leave as-is unless you know you need something else.
DATABASE_URL=sqlite:///data/blog.db

# --- OpenAI (required for AI features) -----------------------------
# Get your key from https://platform.openai.com/api-keys
OPENAI_API_KEY=
OPENAI_MODEL=gpt-4o-mini

# --- Security -------------------------------------------------------
# Change this to a long, random string if you ever share this app with others.
SECRET_KEY=change-this-secret-key-in-production

# --- Pagination -------------------------------------------------------
POSTS_PER_PAGE=9
```

3. Save the file.

> The app will still run without an `OPENAI_API_KEY` - you just won't be able to use the AI-assisted writing features until you add one (see next section).

---

## 12. Getting an OpenAI API Key

The AI writing features (article generation, grammar correction, SEO suggestions, etc.) call OpenAI's API, which requires an API key tied to an OpenAI account with billing set up.

1. Go to [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys).
2. Sign up or log in.
3. Click **Create new secret key**, give it a name, and copy the key immediately (OpenAI only shows it once).
4. Paste it into your `.env` file as the value of `OPENAI_API_KEY`, with no quotes and no spaces:
   ```
   OPENAI_API_KEY=sk-abc123...yourrealkey
   ```
5. Save the file.

Using this API costs money based on usage (OpenAI bills per request based on the model and length of content). Check [OpenAI's pricing page](https://openai.com/api/pricing/) before heavy use, and see [Security Recommendations](#security-recommendations) below for keeping your key safe.

---

## 13. Running the Application

With your virtual environment activated and dependencies installed, run:

```
python run.py
```

*(macOS: use `python run.py` too - once the virtual environment is activated, `python` correctly points at the venv's Python, even on Mac.)*

You should see output like:
```
Starting AI Blog at http://127.0.0.1:8000
Press CTRL+C to stop the server.
```

Open your web browser and go to: **[http://127.0.0.1:8000](http://127.0.0.1:8000)**

You should see the AI Blog homepage. To stop the server at any time, click back into the terminal and press `Ctrl+C`.

---

## 14. Using the One-Click Startup Scripts

Once you've done the setup above at least once, you can use the included startup scripts to launch the app without typing any commands:

- **Windows:** double-click `Start App.bat`
- **macOS:** double-click `Start App (Mac).command`
  - The first time you run it, macOS may block it as being from an "unidentified developer." If so: right-click the file -> **Open** -> click **Open** again in the confirmation dialog. You only need to do this once.

Both scripts automatically:
1. Check that Python is installed.
2. Create the virtual environment if it doesn't exist yet.
3. Activate it.
4. Install any missing dependencies.
5. Check whether a `.env` file exists (and warn you if it doesn't).
6. Start the application and tell you the URL to open.

If something goes wrong, the terminal window stays open so you can read the error message instead of it flashing shut.

---

## 15. Testing the Application

The project includes an automated test suite that checks the API works correctly, without touching your real data or calling the real OpenAI API.

With your virtual environment activated, run:

```
pytest
```

You should see output ending in something like:
```
==================== XX passed in X.XXs ====================
```

If any tests fail, it usually means a dependency didn't install correctly - try re-running `pip install -r requirements.txt` and testing again.

---

## 16. Using Every Feature

### Browsing the public blog
- Go to `http://127.0.0.1:8000/` to see all **published** posts.
- Click a post to read it, filter by category or tag using the sidebar, or use the search bar.

### The Dashboard (managing posts)
- Go to `http://127.0.0.1:8000/dashboard`.
- This shows every post (published and drafts), with counts and quick actions: **Edit**, **View**, **Publish/Unpublish**, and **Delete**.
- Use the search box and status filter at the top to narrow the list.

> ⚠️ There is currently no login required to reach the dashboard or make changes - see [Security Recommendations](#security-recommendations) before using this anywhere other than your own computer.

### The Editor (writing posts)
- Go to `http://127.0.0.1:8000/editor` to start a new post, or click **Edit** on any post from the dashboard.
- Write in Markdown on the left; a live preview renders on the right.
- Fill in a category, tags, excerpt, cover image URL, and SEO fields as needed.
- Toggle **Published** to make it visible on the public site, or leave it off to save as a draft.
- Click **Save**.

### AI-assisted writing features
Inside the editor, look for the AI actions toolbar (requires `OPENAI_API_KEY` to be set in `.env`):
- **Generate Article** - writes a full draft (title + body) from a topic you describe.
- **Improve Writing** - rewrites your current draft for clarity and flow.
- **Fix Grammar** - corrects spelling/grammar/punctuation while preserving your meaning.
- **Optimize SEO** - generates an SEO title, meta description, and suggested keywords.
- **Generate Titles** - suggests several alternative titles based on your content.
- **Generate Summary** - writes a short excerpt/summary.
- **Generate Tags** - suggests relevant tags based on your content.

If you see an error saying the AI service isn't configured, double check `OPENAI_API_KEY` is set correctly in `.env` and that you've restarted the app after editing it (environment variables are only read when the app starts).

### Categories and Tags
Categories and tags are created inline as you write posts in the editor - you don't need to pre-create them anywhere else.

---

## Troubleshooting

**"python is not recognized as an internal or external command" (Windows)**
Python wasn't added to your PATH during installation. Re-run the Python installer, and make sure you check **"Add python.exe to PATH"** this time. Restart your terminal afterward.

**"command not found: python" (macOS)**
Use `python3` instead of `python` outside of an activated virtual environment.

**`pip install -r requirements.txt` fails or hangs**
- Check your internet connection.
- Make sure your virtual environment is activated (you should see `(.venv)` in your prompt) before running `pip install`.
- Try again - package registries occasionally have brief outages.

**The app starts but AI features return an error**
- Confirm `OPENAI_API_KEY` is set in `.env` with no quotes and no extra spaces.
- Confirm the key is still valid and your OpenAI account has billing enabled.
- Restart the app after editing `.env` - settings are only loaded on startup.

**"Address already in use" / port 8000 already taken**
Another program (possibly a previous, still-running copy of this app) is using port 8000. Either stop that process, or change `PORT=8000` to a different number (e.g. `8001`) in your `.env` file and restart.

**Double-clicking `Start App (Mac).command` does nothing, or shows a security warning**
Right-click the file -> **Open** -> confirm **Open** in the dialog that appears. macOS only asks this once per file.

**The database seems to have "lost" my posts**
Check that `DATABASE_URL` in `.env` still points at the same file (`sqlite:///data/blog.db` by default). If you changed it, delete or point it back to your original file. The database lives at `data/blog.db` and is created automatically the first time you run the app.

**Tests fail with import errors**
Make sure you're running `pytest` from the project's root folder (the one containing `pyproject.toml`), with the virtual environment activated.

---

## FAQ

**Do I need to know Python to use this app day-to-day?**
No. Once it's set up, you interact with it entirely through your web browser. You'd only need Python knowledge to customize the code itself.

**Do I need an OpenAI account?**
Only for the AI-assisted writing features. The blog itself (writing, publishing, browsing, searching posts) works without one.

**Is my data private?**
Your posts are stored locally in a SQLite file (`data/blog.db`) on your own computer - nothing is sent anywhere except the specific content you submit to OpenAI when you use an AI feature.

**Can other people on my network see my blog?**
By default, `HOST=127.0.0.1` restricts access to your own computer only. Changing this (see Security Recommendations) would expose it to your network or the internet - don't do this without adding authentication first.

**How do I stop the server?**
Click into the terminal window running it and press `Ctrl+C`. Closing the terminal window also stops it.

**Can I run this on Linux?**
Yes - follow the macOS instructions; the commands (`python3`, `source .venv/bin/activate`) are identical on Linux.

---

## Common Mistakes

- **Forgetting to activate the virtual environment** before running `pip install` or `python run.py` - you'll either get "module not found" errors or install packages to the wrong place. Look for `(.venv)` in your prompt.
- **Editing `.env` while the app is running and expecting it to update instantly** - you must restart the app for `.env` changes to take effect.
- **Committing `.env` to Git** - it's git-ignored by default for a reason; never remove it from `.gitignore`.
- **Using `python` instead of `python3` on macOS outside a virtual environment** - leads to "command not found" or the wrong Python version being used.
- **Running commands from the wrong folder** - always work from the project root (the folder containing `run.py`), which VS Code's integrated terminal does automatically if you opened the project folder correctly.
- **Pasting an API key with extra quotes or spaces** - write it as `OPENAI_API_KEY=sk-...` with no quotation marks.

---

## Security Recommendations

- **Never commit your `.env` file or your OpenAI API key** to Git, a public repository, or anywhere else. Treat it like a password.
- **This app currently has no login/authentication** on the dashboard, editor, or the API endpoints that create/edit/delete content. It's built for local, personal use. Do not expose it to the public internet or an untrusted network (e.g. by changing `HOST` to `0.0.0.0` or deploying it to a public server) without adding an authentication layer first.
- **Rotate your OpenAI API key** if you ever suspect it was exposed (e.g. accidentally committed to Git) - you can revoke and regenerate it from the OpenAI dashboard.
- **Change `SECRET_KEY`** to a long, random value before any shared or production use, even though it isn't currently used for sessions - it's good hygiene to not leave defaults in place.
- **Set a spending limit on your OpenAI account** if you're experimenting with the AI features, to avoid unexpected charges.

---

## Next Learning Steps

Once you're comfortable running the app, here's a suggested path if you want to go deeper:

1. **Python basics** - if code in `app/` looks unfamiliar, free resources like [Python's official tutorial](https://docs.python.org/3/tutorial/) or [Automate the Boring Stuff](https://automatetheboringstuff.com/) are good starting points.
2. **FastAPI fundamentals** - the [official FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) closely matches the patterns used throughout `app/routers/`.
3. **SQLAlchemy (the database layer)** - read through `app/models.py` and `app/crud.py` alongside the [SQLAlchemy ORM tutorial](https://docs.sqlalchemy.org/en/20/orm/quickstart.html).
4. **Git and GitHub** - learn to commit and push your own changes with [GitHub's Git handbook](https://docs.github.com/en/get-started/using-git/about-git).
5. **Try customizing the app** - small first projects: add an "About" page, add a dark-mode toggle to a page that doesn't have one yet, or add a new AI-assisted feature by following the pattern in `app/ai/prompts.py` and `app/ai/service.py`.

Good luck, and enjoy building with your new blog!

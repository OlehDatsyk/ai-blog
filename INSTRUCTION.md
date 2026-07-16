# INSTRUCTION.md - Running AI Blog From Scratch (For Absolute Beginners)

Welcome! This guide assumes you have **never used Python, Visual Studio Code, Git, or Claude Code before**. Every step is spelled out - you cannot skip ahead by accident. Follow the sections in order.

Estimated total time: **45-75 minutes** the first time.

---

## Table of Contents

1. [Installing Python](#1-installing-python)
2. [Installing Visual Studio Code](#2-installing-visual-studio-code)
3. [Installing Git](#3-installing-git)
4. [Installing Claude Code](#4-installing-claude-code)
5. [Signing in to Claude Code](#5-signing-in-to-claude-code)
6. [Required VS Code Extensions](#6-required-vs-code-extensions)
7. [Opening the Project](#7-opening-the-project)
8. [Using the Integrated Terminal](#8-using-the-integrated-terminal)
9. [Creating a Virtual Environment](#9-creating-a-virtual-environment)
10. [Activating the Virtual Environment](#10-activating-the-virtual-environment)
11. [Installing Dependencies](#11-installing-dependencies)
12. [Configuring the .env File](#12-configuring-the-env-file)
13. [Obtaining API Keys](#13-obtaining-api-keys)
14. [Running the Application](#14-running-the-application)
15. [Running Tests](#15-running-tests)
16. [Using Claude Code to Edit Files](#16-using-claude-code-to-edit-files)
17. [Using Claude Code to Generate Code](#17-using-claude-code-to-generate-code)
18. [Using Claude Code to Debug](#18-using-claude-code-to-debug)
19. [Using Claude Code to Refactor](#19-using-claude-code-to-refactor)
20. [Creating Git Commits](#20-creating-git-commits)
21. [Updating Dependencies](#21-updating-dependencies)
22. [Common Errors](#22-common-errors)
23. [Troubleshooting](#23-troubleshooting)
24. [Project Architecture](#24-project-architecture)
25. [Frequently Asked Questions](#25-frequently-asked-questions)
26. [Recommended Next Steps](#26-recommended-next-steps)

---

## 1. Installing Python

Python is the programming language this project is written in. We need version **3.11 or newer**.

### Windows

1. Go to **https://www.python.org/downloads/** in your web browser.
2. Click the big yellow **"Download Python 3.x.x"** button.
3. Open the downloaded file (usually in your `Downloads` folder).
4. **Important**: On the first installer screen, check the box that says **"Add python.exe to PATH"** at the bottom before clicking anything else.

   `[SCREENSHOT PLACEHOLDER: Python installer first screen with "Add python.exe to PATH" checkbox highlighted]`

5. Click **"Install Now"** and wait for it to finish.
6. Click **"Close"**.

### macOS

1. Go to **https://www.python.org/downloads/** in your web browser.
2. Click **"Download Python 3.x.x"** (it will detect macOS automatically).
3. Open the downloaded `.pkg` file.
4. Click through the installer (**Continue -> Continue -> Agree -> Install**), entering your Mac password if prompted.
5. Click **"Close"** when finished.

### Verify the Installation

Open a terminal (see [Section 8](#8-using-the-integrated-terminal) if you're not sure how) and type:

```bash
python3 --version
```

On Windows you can also try:

```bash
python --version
```

**Expected output:**

```
Python 3.11.7
```

(Any version `3.11.x` or higher is fine.) If you see a version number, Python is installed correctly.

---

## 2. Installing Visual Studio Code

Visual Studio Code (VS Code) is the code editor we'll use to open and work on this project.

1. Go to **https://code.visualstudio.com/**.
2. Click the **Download** button for your operating system (Windows or Mac).
3. Open the downloaded installer.
   - **Windows**: Run the `.exe` file, accept the license agreement, and click **Next** through the defaults, then **Install**.
   - **macOS**: Open the downloaded `.zip`, drag `Visual Studio Code.app` into your **Applications** folder.
4. Launch Visual Studio Code.

   `[SCREENSHOT PLACEHOLDER: VS Code welcome screen on first launch]`

---

## 3. Installing Git

Git tracks changes to your code over time. Even if you never plan to collaborate with anyone, it's good practice to use it.

### Windows

1. Go to **https://git-scm.com/download/win**. The download should start automatically.
2. Run the installer. It's safe to click **Next** through every screen using the default options.
3. Click **Install**, then **Finish**.

### macOS

1. Open the **Terminal** app (press `Cmd + Space`, type "Terminal", press Enter).
2. Type:

   ```bash
   git --version
   ```

3. If Git isn't installed, macOS will prompt you to install the **Command Line Developer Tools**. Click **Install** and wait for it to finish.

### Verify the Installation

In a terminal, type:

```bash
git --version
```

**Expected output:**

```
git version 2.43.0
```

(Any recent version is fine.)

---

## 4. Installing Claude Code

Claude Code is a command-line tool that lets you work with Claude directly from your terminal (including the one built into VS Code) to write, explain, debug, and refactor code.

1. Make sure **Node.js 18 or newer** is installed. Check with:

   ```bash
   node --version
   ```

   If you don't have Node.js, download it from **https://nodejs.org/** (choose the "LTS" version) and install it like any other application.

2. Install Claude Code using npm (which comes with Node.js). Open a terminal and run:

   ```bash
   npm install -g @anthropic-ai/claude-code
   ```

3. Verify it installed correctly:

   ```bash
   claude --version
   ```

   **Expected output:** something like `1.x.x`.

> Claude Code's installation steps can change over time. If the command above doesn't work, search for "Claude Code installation" or check `https://docs.claude.com` for the current instructions.

---

## 5. Signing in to Claude Code

1. In your terminal, navigate to any folder and type:

   ```bash
   claude
   ```

2. The first time you run it, Claude Code will open a browser window (or print a URL to click) asking you to **log in with your Anthropic / Claude account**.

   `[SCREENSHOT PLACEHOLDER: Claude Code browser login screen]`

3. Log in with your existing Claude account, or create a new one if you don't have one yet.
4. Once you see a confirmation in the browser, return to your terminal - Claude Code should now show a prompt like:

   ```
   >
   ```

   This means you're signed in and ready to chat with Claude directly from the terminal. Type `exit` or press `Ctrl+C` to leave for now - we'll use it properly once the project is open.

---

## 6. Required VS Code Extensions

Extensions add extra functionality to VS Code. Install these four:

| Extension | Publisher | Purpose |
|---|---|---|
| **Python** | Microsoft | Python language support, debugging, IntelliSense |
| **Pylance** | Microsoft | Fast, smart Python code completion |
| **Ruff** | Astral Software | Fast Python linting/formatting (used by this project) |
| **Claude Code** | Anthropic | Run Claude Code inside VS Code's terminal/sidebar |

### How to install an extension

1. Open VS Code.
2. Click the **Extensions** icon in the left sidebar (it looks like four squares, one detached).

   `[SCREENSHOT PLACEHOLDER: VS Code left sidebar with Extensions icon highlighted]`

3. Type the extension name (e.g. "Python") into the search box at the top.
4. Click **Install** on the correct result (check the publisher name matches the table above).
5. Repeat for all four extensions.

This project also includes a `.vscode/extensions.json` file - once you open the project folder (next section), VS Code may show a notification offering to install all recommended extensions for you automatically. Click **Install All** if you see it.

---

## 7. Opening the Project

1. Extract/copy the `ai-blog` project folder somewhere easy to find, such as your Desktop or Documents folder.
2. Open VS Code.
3. Go to **File -> Open Folder...** (macOS: **File -> Open...**).
4. Select the `ai-blog` folder and click **Open** (or **Select Folder**).

   `[SCREENSHOT PLACEHOLDER: VS Code File > Open Folder menu]`

5. You should now see the project's files and folders in the left-hand **Explorer** panel - `app/`, `tests/`, `README.md`, and so on.

---

## 8. Using the Integrated Terminal

Almost everything from here on happens in VS Code's **integrated terminal** - a terminal window built right into the editor.

1. Open it with the menu: **Terminal -> New Terminal**.
   - Or use the keyboard shortcut: `` Ctrl + ` `` (Windows/Linux) or `` Cmd + ` `` (macOS).

   `[SCREENSHOT PLACEHOLDER: VS Code integrated terminal panel open at the bottom]`

2. A panel opens at the bottom of the screen with a command prompt. This terminal automatically starts in your project's root folder (`ai-blog/`).
3. Every command in the rest of this guide should be typed into this terminal, followed by pressing **Enter**.

---

## 9. Creating a Virtual Environment

A **virtual environment** is an isolated space for this project's Python packages, so they don't interfere with other Python projects on your computer.

In the integrated terminal, run:

**Windows:**
```bash
python -m venv .venv
```

**macOS:**
```bash
python3 -m venv .venv
```

This creates a new folder named `.venv` inside your project. You'll only need to run this command **once** per project.

**Expected output:** No output at all if it succeeds - you'll just see your prompt again. A new `.venv` folder will appear in the Explorer sidebar (you may need to click the refresh icon, or it may be hidden - that's expected, see [.gitignore](.gitignore)).

---

## 10. Activating the Virtual Environment

"Activating" tells your terminal to use the isolated Python environment you just created.

**Windows (Command Prompt or PowerShell):**
```bash
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

**Expected output:** Your terminal prompt will change to show `(.venv)` at the beginning, like this:

```
(.venv) yourname@computer ai-blog %
```

You must activate the virtual environment **every time** you open a new terminal window to work on this project. If you ever see `ModuleNotFoundError` when running the app, the most likely cause is a forgotten activation step - see [Section 22](#22-common-errors).

> **Windows PowerShell users**: if you see an error about "running scripts is disabled on this system", run this once: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` and choose "Y" when prompted, then try activating again.

---

## 11. Installing Dependencies

With your virtual environment **activated** (you should see `(.venv)` in your prompt), install all the Python packages this project needs:

```bash
pip install -r requirements.txt
```

This reads the `requirements.txt` file and downloads every package listed (FastAPI, Uvicorn, SQLAlchemy, the OpenAI SDK, and more).

**Expected output:** A long list of lines ending in something like:

```
Successfully installed fastapi-0.115.6 uvicorn-0.34.0 sqlalchemy-2.0.36 ... openai-1.59.6
```

This step needs an internet connection and may take one to three minutes.

---

## 12. Configuring the .env File

The `.env` file holds your personal settings and secret keys - it is never uploaded to GitHub (it's listed in `.gitignore`).

1. In the integrated terminal, copy the example file:

   **Windows:**
   ```bash
   copy .env.example .env
   ```

   **macOS:**
   ```bash
   cp .env.example .env
   ```

2. Open the new `.env` file in VS Code by clicking it in the Explorer sidebar, or run:

   ```bash
   code .env
   ```

3. Find the line that says:

   ```
   OPENAI_API_KEY=sk-your-openai-api-key-here
   ```

4. Replace `sk-your-openai-api-key-here` with your real OpenAI API key (see the next section for how to get one).
5. Save the file (`Ctrl+S` / `Cmd+S`).

**You can run the app without an OpenAI key** - every blogging feature works fine. Only the AI Tools buttons in the editor will show an error until a key is added.

---

## 13. Obtaining API Keys

This project uses the **OpenAI API** for its AI writing features.

1. Go to **https://platform.openai.com/signup** and create an account (or log in if you already have one).
2. Once logged in, go to **https://platform.openai.com/api-keys**.
3. Click **"Create new secret key"**.

   `[SCREENSHOT PLACEHOLDER: OpenAI dashboard "Create new secret key" button]`

4. Give it a name (e.g. "ai-blog-local") and click **Create secret key**.
5. **Copy the key immediately** - OpenAI only shows it to you once. It will look like `sk-proj-...`.
6. Paste it into your `.env` file as described in [Section 12](#12-configuring-the-env-file).
7. OpenAI requires a small amount of **billing credit** on your account for API usage (separate from any ChatGPT subscription). Add a payment method at **https://platform.openai.com/settings/organization/billing** if you haven't already. Article generation and other AI features typically cost a fraction of a cent per request with the default `gpt-4o-mini` model.

> **Never commit your `.env` file or share your API key.** Treat it like a password.

---

## 14. Running the Application

You have two ways to start the app.

### Option A: One-click startup scripts (easiest)

- **Windows**: Double-click `Start App.bat` in the project folder (in File Explorer, not VS Code).
- **macOS**: Double-click `Start App (Mac).command` in the project folder (in Finder, not VS Code). The first time, macOS may warn that the file is from an "unidentified developer" - right-click it and choose **Open**, then confirm.

These scripts automatically create the virtual environment, install dependencies, check your `.env` file, and start the server for you.

### Option B: Manual, from the terminal

With your virtual environment activated ([Section 10](#10-activating-the-virtual-environment)):

```bash
python run.py
```

**Expected output:**

```
Starting AI Blog at http://127.0.0.1:8000
Press CTRL+C to stop the server.

INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Application startup complete.
```

### Viewing the site

Open your web browser and go to:

```
http://127.0.0.1:8000
```

You should see the AI Blog homepage. Try:

- **http://127.0.0.1:8000/dashboard** - manage posts
- **http://127.0.0.1:8000/editor** - write a new post
- **http://127.0.0.1:8000/docs** - interactive API documentation

To stop the server, click back into the terminal and press `Ctrl+C`.

---

## 15. Running Tests

This project includes an automated test suite that checks the API works correctly, without needing a real OpenAI key or internet connection.

With your virtual environment activated:

```bash
pytest
```

**Expected output:**

```
======================== test session starts =========================
collected 40 items

tests/test_ai.py ..........                                      [ 25%]
tests/test_categories.py .....                                   [ 37%]
tests/test_posts.py ..........                                   [ 62%]
tests/test_search.py ........                                    [ 82%]
tests/test_tags.py .....                                         [100%]

========================= 40 passed in 2.10s ==========================
```

If everything passes, your setup is working correctly. Run this command any time after making changes to confirm you haven't broken anything.

---

## 16. Using Claude Code to Edit Files

Claude Code can read and modify files in your project directly from the terminal.

1. Open the integrated terminal in VS Code ([Section 8](#8-using-the-integrated-terminal)).
2. Make sure you're in the project root (`ai-blog/`), then start Claude Code:

   ```bash
   claude
   ```

3. Ask it to make a change in plain English, for example:

   ```
   Open app/templates/base.html and change the footer text to include a link to my GitHub profile.
   ```

4. Claude Code will show you a **diff** (the exact lines it wants to add/remove) before changing anything.

   `[SCREENSHOT PLACEHOLDER: Claude Code terminal showing a proposed diff]`

5. Review the change, then approve it (usually by typing `y` or pressing Enter, depending on the prompt shown).

---

## 17. Using Claude Code to Generate Code

You can ask Claude Code to add entirely new features. Example prompts to try on this project:

```
Add a "reading list" feature: a new API endpoint that lets a user bookmark
posts to read later, stored in a new SQLite table.
```

```
Add an RSS feed endpoint at /rss.xml that lists the 20 most recent published posts.
```

Claude Code will:
1. Explore the relevant files (e.g. `app/models.py`, `app/routers/`) to understand the existing patterns.
2. Propose new/changed files.
3. Let you review and approve each change before writing it to disk.

**Tip:** The more specific your request, the better the result. Mention exact file names or existing patterns you want followed (e.g. "follow the same style as `app/routers/posts.py`").

---

## 18. Using Claude Code to Debug

If you hit an error, copy the **full error message** (including the traceback) and paste it into Claude Code:

```
I got this error when running `pytest`. Can you find and fix the problem?

[paste the full traceback here]
```

Claude Code can read your source files, locate the bug, explain what went wrong, and propose a fix - again, always showing you a diff before changing anything.

You can also ask it to add debugging output temporarily:

```
Add a print statement in app/crud.py's create_post function so I can see
what slug is being generated, then remove it once I confirm the fix works.
```

---

## 19. Using Claude Code to Refactor

"Refactoring" means improving the structure of existing code without changing its behavior. Example prompts:

```
Refactor app/crud.py's list_posts function to reduce duplication between
the category and tag filtering logic.
```

```
The generate_article function in app/ai/service.py makes two separate API
calls (one for the title, one for the content). Refactor it to combine
them into a single call if that would be more efficient, and explain the
trade-offs.
```

After any refactor, always run the test suite ([Section 15](#15-running-tests)) to confirm nothing broke.

---

## 20. Creating Git Commits

Git commits save a snapshot of your project at a point in time.

1. Initialize Git in the project (only needed once):

   ```bash
   git init
   ```

2. Check what's changed:

   ```bash
   git status
   ```

3. Stage all changed files:

   ```bash
   git add .
   ```

4. Commit with a descriptive message:

   ```bash
   git commit -m "Add reading list feature"
   ```

**Expected output:**

```
[main a1b2c3d] Add reading list feature
 3 files changed, 45 insertions(+), 2 deletions(-)
```

You can ask Claude Code to write your commit message too: `claude` then `"Write a concise commit message summarizing my current uncommitted changes."`

To connect this to GitHub (optional): create a new empty repository on **https://github.com/new**, then run the two commands GitHub shows you under "...or push an existing repository from the command line".

---

## 21. Updating Dependencies

To check which packages have newer versions available:

```bash
pip list --outdated
```

To update a single package (with your virtual environment activated):

```bash
pip install --upgrade fastapi
```

After upgrading, update the version number in `requirements.txt` and `pyproject.toml` to match, then re-run the test suite to make sure everything still works:

```bash
pytest
```

You can also ask Claude Code to do this for you: `"Check requirements.txt for outdated packages and update them, then run the tests to confirm nothing broke."`

---

## 22. Common Errors

| Error message | Likely cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'fastapi'` | Virtual environment not activated, or dependencies not installed | Run the activation command from [Section 10](#10-activating-the-virtual-environment), then `pip install -r requirements.txt` |
| `command not found: python` (macOS) | macOS uses `python3`, not `python` | Use `python3` instead of `python` |
| `'python' is not recognized as an internal or external command` (Windows) | Python wasn't added to PATH during install | Reinstall Python and check "Add python.exe to PATH" ([Section 1](#1-installing-python)) |
| `Address already in use` / port 8000 busy | Another program (or a previous run of this app) is using port 8000 | Stop the other process, or change `PORT=8000` to `PORT=8001` in `.env` |
| AI buttons show "OPENAI_API_KEY is not configured" | No API key set in `.env` | Follow [Section 13](#13-obtaining-api-keys) |
| AI buttons show a 502 error | OpenAI API request failed (bad key, no billing credit, network issue) | Check your key and billing status at platform.openai.com |
| `git: command not found` | Git isn't installed | Follow [Section 3](#3-installing-git) |
| Terminal shows `(.venv)` is missing after reopening VS Code | Virtual environments don't stay activated between terminal sessions | Re-run the activation command each time you open a new terminal |
| `sqlite3.OperationalError: unable to open database file` | The `data/` folder is missing or not writable | Make sure a `data/` folder exists at the project root; it's created automatically on first run |

---

## 23. Troubleshooting

**The page loads but looks unstyled (no colors, plain text).**
Your browser may be caching an old version. Hard-refresh with `Ctrl+Shift+R` (Windows) or `Cmd+Shift+R` (macOS), and confirm the server terminal shows no errors about `/static/` files.

**Changes to templates or Python code don't appear.**
The server auto-reloads when `DEBUG=true` in `.env` (the default). If you changed `.env` itself, you must restart the server (`Ctrl+C`, then run it again) for the new settings to take effect.

**I get a `422 Unprocessable Entity` error saving a post.**
This usually means a required field (like the title) is empty. Check the browser's developer console (`F12` -> **Console** tab) for the exact validation error returned by the API.

**Nothing happens when I click an AI Tools button.**
Open your browser's developer console (`F12`) and check the **Console** and **Network** tabs for errors. Common causes: missing/invalid API key, or no internet connection.

**`pytest` fails with database-related errors.**
Make sure you're running `pytest` from the project root (`ai-blog/`), not from inside `tests/` or `app/`.

**Still stuck?** Paste the exact error message into Claude Code and ask it to help you diagnose the issue - see [Section 18](#18-using-claude-code-to-debug).

---

## 24. Project Architecture

```
Browser (HTML / CSS / JS)
        │
        │  HTTP requests
        ▼
FastAPI app (app/main.py)
        │
        ├── Page routes (app/routers/pages.py) ──► Jinja2 templates (app/templates/)
        │
        ├── JSON API routes:
        │     ├── app/routers/posts.py
        │     ├── app/routers/categories.py
        │     ├── app/routers/tags.py
        │     └── app/routers/ai.py ──► app/ai/service.py ──► app/ai/client.py ──► OpenAI Responses API
        │
        ▼
app/crud.py  (all database queries)
        │
        ▼
app/models.py (SQLAlchemy ORM)  ◄──►  SQLite file (data/blog.db)
```

**Key design decisions:**

- **Server-rendered pages + a JSON API, side by side.** Public pages (`/`, `/post/<slug>`) are rendered on the server for fast loads and good SEO. The dashboard and editor are JavaScript-driven single pages that talk to the same JSON API (`/api/...`), which you can also use from `curl`, mobile apps, or other tools.
- **One place for database logic.** All queries live in `app/crud.py`. Routers never write raw SQLAlchemy queries themselves - this keeps the codebase easy for both humans and Claude Code to navigate.
- **One place for AI logic.** All OpenAI calls go through `app/ai/client.py`. If you ever want to switch models, add retries, or add caching, that's the only file that needs to change.
- **No frontend build step.** Plain HTML, CSS, and JavaScript are served directly - there's no `npm run build`, no bundler, and no compiled output to keep in sync.

---

## 25. Frequently Asked Questions

**Do I need to know Python to use this project?**
No - you can run it, use it, and even ask Claude Code to make changes for you without writing code yourself. Understanding Python will help you review Claude Code's suggestions more confidently, though.

**Is my blog data private?**
Yes. Everything is stored locally in `data/blog.db` on your own computer unless you deploy it to a server yourself. Only the text you explicitly send to an AI Tools button is sent to OpenAI.

**Can I use a different AI provider instead of OpenAI?**
Yes, but it requires code changes. Everything AI-related is isolated in `app/ai/client.py` and `app/ai/service.py` - ask Claude Code to help you adapt these files to a different provider's SDK.

**Can I deploy this somewhere other than my own computer?**
Yes. Any host that can run a Python/FastAPI application works (e.g. a VPS, Render, Railway, Fly.io). For production use, also change `SECRET_KEY` in `.env` to a long random value and consider switching `DATABASE_URL` to a more robust database if you expect heavy concurrent writes.

**Why SQLite instead of PostgreSQL/MySQL?**
SQLite requires no separate server process, no installation, and no configuration - ideal for a personal blog or for learning. The database logic is centralized in `app/crud.py` and `app/database.py`, so migrating to another database later is a contained change.

**What does "Responses API" mean, and why not "Chat Completions"?**
The Responses API is OpenAI's newer, unified API for generating model output (`client.responses.create`). This project uses it exclusively, per its technical requirements - see `app/ai/client.py`.

**How much does the AI API cost to use?**
It depends on usage and the model configured in `.env` (`OPENAI_MODEL`, default `gpt-4o-mini`). Check current pricing at **https://openai.com/api/pricing/**. You can monitor your spending at **https://platform.openai.com/usage**.

---

## 26. Recommended Next Steps

Once you're comfortable running the app, try these with Claude Code to deepen your understanding:

1. **Explain the codebase.** Ask: `"Explain how a request to POST /api/posts flows through this codebase, from the router to the database."`
2. **Add a small feature.** Try adding a "like" counter to posts, or a "related posts" section on the post view page.
3. **Write a new test.** Ask Claude Code to add a test for an edge case you're curious about, e.g. "What happens if I create a category with a duplicate name?"
4. **Explore the AI prompts.** Open `app/ai/prompts.py` and experiment with tweaking the tone or structure of the generated articles.
5. **Customize the design.** Edit `app/static/css/style.css` and `app/static/css/dark-mode.css` to change the color palette (see the `:root` custom properties at the top of `style.css`).
6. **Learn Git branching.** Ask Claude Code to explain `git branch` and `git checkout -b`, then practice making changes on a separate branch before merging them.
7. **Read the README.** [`README.md`](README.md) has a more concise technical reference once you're past the beginner stage.

Good luck, and enjoy building with Claude Code!

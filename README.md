# Autonomous LinkedIn Agent (Python)

A modular, low-cost LinkedIn automation assistant that uses **Playwright browser automation** (not LinkedIn APIs) and an **LLM** to generate post drafts.

## Features

- Automatically accepts visible LinkedIn connection requests.
- Generates LinkedIn-style posts from a prompt.
- Saves generated posts as local drafts.
- Lets users review drafts before posting manually.
- Reuses browser session cookies to avoid logging in every run.
- No cron jobs or background schedulers—run commands only when needed.

## Tech Stack

- Python 3.10+
- Playwright
- Groq API (OpenAI-compatible chat endpoint via `groq` SDK)
- `python-dotenv`
- Simple CLI with `argparse`

## Project Architecture

```text
linkedin-agent/
├── agent/
│   ├── brain.py
│   ├── decision_engine.py
│   ├── post_generator.py
│   └── connection_manager.py
├── browser/
│   ├── linkedin_browser.py
│   └── selectors.py
├── storage/
│   ├── draft_manager.py
│   └── drafts/
├── cli/
│   └── interface.py
├── config/
│   └── settings.py
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```

### Component Flow Diagram

```text
CLI (main.py/interface.py)
        |
        v
AgentBrain (dependency wiring)
        |
        v
DecisionEngine ---------------------> DraftManager (save/list drafts)
        |                                      ^
        |                                      |
        +--> PostGenerator (Groq LLM) ---------+
        |
        +--> ConnectionManager --> LinkedInBrowser (Playwright persistent session)
```

## Installation

1. Clone repository and enter it:

```bash
git clone <your-repo-url>
cd linkedin-agent
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Install Playwright browser binaries:

```bash
playwright install chromium
```

## Environment Setup

1. Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

2. Update values:

- `GROQ_API_KEY`: your Groq key (optional; fallback post template works without it)
- `PLAYWRIGHT_HEADLESS=false`: recommended while establishing login session
- `BROWSER_STORAGE_STATE`: file path where cookies/session are persisted

## First Login (Manual)

The agent depends on a persisted browser session.

1. Run accept flow once:

```bash
python main.py accept
```

2. If LinkedIn redirects to login, the agent now waits (up to 5 minutes) so the browser does not close while you authenticate manually.
3. After login, the script resumes automatically and saves session state to `storage/linkedin_state.json`.
2. In the opened browser window, log into LinkedIn manually.
3. After login, let the script continue/finish. Session state is saved to `storage/linkedin_state.json`.
4. Future runs reuse this state.

## Usage

### Accept connection requests

```bash
python main.py accept
```

### Generate a post draft

```bash
python main.py post "AI agents in healthcare"
```

This prints the post and saves it to `storage/drafts/post_YYYYMMDD_HHMMSS.md`.

### List drafts

```bash
python main.py drafts
```

## Safety Notes

- Uses explicit user-triggered CLI commands only.
- No scheduled or always-on automation.
- Adds delay between accept actions to reduce aggressive behavior.
- Keeps posting manual by storing drafts locally for review.

## Troubleshooting

- **Selectors stopped working**: update selectors in `browser/selectors.py`.
- **Not logged in**: delete `storage/linkedin_state.json` and run `python main.py accept` again.
- **LLM call fails**: app falls back to a local template and still saves a draft.

# Repository Index

Last inspected: 2026-12-01  
Repository: `kaoltx-beep/My_bot_kao`  
Canonical branch: `main`  
Updated after skill integration; see the latest `main` commit for the current head SHA.  
Observed commit date: 2026-11-08

## What is in this repository
The inspected Git tree contains 317 entries: 279 Python files, 15 Markdown files, 2 HTML files, workflow/configuration files, and two Git submodule references.

| Area | Purpose |
|---|---|
| `run.py`, `handlers/` | FastAPI application entry and Telegram/chat handlers |
| `core/` | Tool registry, routing, execution, approval, safety, and task state |
| `plugins/` | Battery, expense, memory, news, reminder, task, work, and YouTube plugins |
| `tools/` | File, code, Git, memory, backup, approval, and rollback tools |
| `developer/`, `developer_mode*.py` | Developer mode, code analysis, patching, and test helpers |
| `docs/` | Project context, architecture, rules, status, deployment, changelog, and task notes |
| `skills/` | Version-controlled agent skills and installation/discovery guidance |
| `tests/` | Unit and integration tests |
| `.github/workflows/` | GitHub Actions checks |
| `.env.example`, `config.py`, `requirements.txt`, `Procfile`, `railway.json` | Environment-variable template, runtime configuration, dependencies, and deployment entry points |

## Important findings
- Added `skills/jarvis-core-workflow/SKILL.md` as the mandatory shared operating skill, plus `skills/README.md` with install/load and runtime-discovery instructions. `AGENTS.md` requires this skill at the start of relevant work.
- A skill file in GitHub is the canonical source; it is not proof that OpenCode or another runtime has loaded it. Verify each device/runtime separately and restart the relevant OpenCode session after installation.
- The root tree contains gitlinks named `My_bot_kao` and `My_bot_kao_new`. The inspected root tree did not contain a `.gitmodules` file, so their source URLs and safe update procedure are not established. Do not fetch or replace these submodules by guessing.
- The existing project notes are older than this inspection. For example, `docs/CURRENT_TASK.md` says the dashboard-authentication task was 100% complete as of 2026-07-17. Treat project notes as historical context and verify current code/tests before relying on them.
- The GitHub Actions workflow uses Python 3.11, compiles selected modules, and runs unittest discovery. It also runs MCP SDK integration tests in a separate virtual environment.
- `docs/ARCHITECTURE.md` records a historical concern that dashboard authentication may not have been applied to all routes. Verify the current route implementation and tests before changing security behavior.

## Secret handling
The inspected `.gitignore` excludes `.env`, `.env.*` (with an exception for `.env.example`), credential directories/files, service-account JSON, token files, `*.pem`, and `*.key`. The inspected `.env.example` contains placeholders rather than real credentials. This is a targeted review, not a complete secret scan of every historical commit or all 279 Python files.

Never commit real API keys, passwords, bot tokens, OAuth files, cookies, private keys, or real webhook secrets. Use environment variables or the hosting provider's secret manager. Review staged diffs before every commit.

## Safe sync procedure for a local checkout
Run from the repository directory:

```bash
git status --short
git fetch origin main
git rev-parse origin/main
```

If the working tree is clean, update without creating a merge commit:

```bash
git pull --ff-only origin main
```

If the working tree is not clean, do not reset, clean, stash-pop over, or overwrite it automatically. Back up and inspect the changes first, then reconcile them deliberately. After syncing, record the resulting `git rev-parse HEAD` SHA.

## Notion and operating constraints
- Notion is the append-only operational memory; do not overwrite prior history.
- Use `Jarvis_Command_Center_มือถือ_2026-12-01.xlsx` for the current AI/tool role and historical status reference when available.
- Never change VPN, Wi-Fi, DNS, Proxy, Tailscale routing, or internet/banking connectivity.
- Never press Block or Resume in RAV Endpoint Protection for the user.

# Repository Operating Rules

This repository is the canonical source for Jarvis code, scripts, skills, and non-secret configuration.

## Mandatory skill
At the start of every task involving this repository, Jarvis, OPPO/Termux, Windows PC, tools, or automation, load and follow `skills/jarvis-core-workflow/SKILL.md`. If the runtime does not auto-discover it, read the file explicitly. See `skills/README.md` for runtime-specific installation and discovery checks.

## Start of every work session
1. Read the latest `main` branch before using repository content. Record the branch head SHA and fetch only the files relevant to the task.
2. Read `AGENTS.md`, `docs/REPOSITORY_INDEX.md`, `docs/AI_CONTEXT.md`, `docs/PROJECT_STATUS.md`, `docs/CURRENT_TASK.md`, `docs/TODO.md`, and `docs/RULES.md` before changing code. If a referenced file is missing, report that instead of guessing.
3. Inspect the working tree before syncing. Preserve uncommitted work; never overwrite or discard local changes. Use fast-forward-only updates when a local checkout is available.
4. Use the workbook `Jarvis_Command_Center_มือถือ_2026-12-01.xlsx` as the phone/tool-role reference and `C:\Users\kaolt\Documents\Jarvis_Command_Center_2026-12-01_WITH_TOOL_INVENTORY.xlsx` as the Windows inventory when available. Use the latest relevant Notion record as operational history.

## Change discipline
- One clearly scoped task per session; change only the necessary module.
- Preserve existing behavior and compatibility for Telegram, memory, expenses, tasks, reminders, plugins, and API routes.
- Back up files before edits. Do not rewrite or replace the whole system.
- Update relevant project status, task, changelog, TODO, and next-agent notes after a code change. Keep history; append dated status rather than erasing prior decisions.
- Run focused tests and the repository test suite where practical. Report exact test results; do not claim success without evidence.
- Do not commit directly to a production deployment unless the user has authorized the deployment.

## Secrets and security
- Never add API keys, passwords, bot tokens, OAuth credentials, private keys, cookies, or real webhook secrets to source files, documentation, examples, logs, or commits.
- Keep secrets in local environment variables or the hosting provider's secret store. Use placeholders only in `.env.example`.
- Keep `.env`, credential JSON, token files, `*.pem`, and `*.key` out of Git. Review changed files and diffs before committing.
- Do not disable authentication, approval checks, endpoint protection, or security controls to make a test pass.

## Device and network safety
- Never change VPN, Wi-Fi, DNS, Proxy, Tailscale routing, or other internet/banking connectivity settings.
- Never press Block or Resume in RAV Endpoint Protection on the user's behalf. Ask the user to make that choice.
- Do not perform destructive actions, restart/shutdown devices, install software, change permissions, or incur paid usage without required user approval.
- Preserve existing systems and data; prefer read-only checks first.

## Repository structure
See `docs/REPOSITORY_INDEX.md` for the project layout, skills, current snapshot, known limitations, and safe sync procedure.

---
name: jarvis-core-workflow
description: Core operating skill for Jarvis and MASTER AI COMMAND CENTER. Use at the start of every repository, PC, phone, skill, automation, or tool-inventory task; enforce safe syncing, backup-first changes, evidence-based status, and append-only Notion/table updates.
---

# Jarvis Core Workflow

## Purpose
This is the shared operating procedure for Jarvis across GitHub, OPPO/Termux, Windows PC, ChatGPT tools, and Notion. Treat it as the first skill to load before carrying out work in this project.

## Mandatory start-of-task sequence
1. Read the latest `main` branch of `kaoltx-beep/My_bot_kao`. Record its commit SHA. Do not rely on a remembered or cached copy when a newer branch head is available.
2. Read `AGENTS.md`, `docs/REPOSITORY_INDEX.md`, and the relevant project notes: `docs/AI_CONTEXT.md`, `docs/PROJECT_STATUS.md`, `docs/CURRENT_TASK.md`, `docs/TODO.md`, and `docs/RULES.md`. If any are absent, report the exact missing path.
3. Read the latest relevant entry in Notion under MASTER AI COMMAND CENTER. Notion is the operational history; add new records at the end and never erase or replace old records.
4. Read the current tool-role/status workbook `Jarvis_Command_Center_มือถือ_2026-12-01.xlsx` and the Windows workbook `C:\Users\kaolt\Documents\Jarvis_Command_Center_2026-12-01_WITH_TOOL_INVENTORY.xlsx` when accessible. Preserve existing sheets, rows, formulas, charts, and formatting.
5. Check device availability and current paths before touching files. Do not assume an offline device or inaccessible path is available.

## Safe change sequence
1. State the exact intended scope internally; make one focused change at a time.
2. Back up the target file before editing. Preserve the original and use a new version where practical.
3. Inspect the current contents and working-tree status before syncing or writing.
4. Fetch/sync from `main` using fast-forward-only behavior where a local checkout exists. Never reset, clean, or overwrite uncommitted work.
5. Make the smallest required change. Do not rebuild or replace existing systems.
6. Review the complete diff and scan changed files for secrets before committing.
7. Run relevant tests and verify the resulting file or service independently.
8. Update both device workbooks by appending dated rows or a new history sheet; do not delete old rows or rewrite history. Keep phone and PC paths distinct and record inaccessible locations precisely.
9. Append a dated completion record to MASTER AI COMMAND CENTER in Notion. Include changed files, commit SHA, tests, device/table paths, verified statuses, blockers, and next action.

## Security and connectivity boundaries
- Never place real API keys, passwords, bot tokens, OAuth credentials, cookies, private keys, or webhook secrets in GitHub source, documentation, sample files, logs, or commits. Use environment variables or a secret manager; use placeholders only.
- Never change VPN, Wi-Fi, DNS, Proxy, Tailscale routing, internet connectivity, or banking connectivity.
- Never press Block or Resume in RAV Endpoint Protection. Stop and tell the user if a decision is required.
- Do not disable authentication, approval checks, endpoint protection, or other security controls.
- Do not deploy, incur paid usage, delete data, restart/shut down devices, or change permissions unless explicitly authorized.
- Do not claim a skill, service, device, or test is working without direct evidence.

## Status definitions
- `🟢 พร้อมใช้`: directly tested and working in this task/session.
- `🟡 ติดตั้ง/มีเครื่องมือ แต่ยังไม่ยืนยันสด`: file or connector exists, but a real workflow has not been tested.
- `🔴 ใช้ไม่ได้/ออฟไลน์`: a current direct check proves it is unavailable.
- `⚪ ยังไม่ได้ตรวจ`: no current evidence.
Always include the evidence date and distinguish historical evidence from live checks.

## Completion report
Report only after the scoped work is complete. Separate:
- GitHub files and commit SHA
- Skill installation locations on phone and PC
- Table files updated on phone and PC, including exact paths and backups
- Tests and verification evidence
- Anything blocked by offline devices, permissions, or unavailable paths
- Confirmation that network settings and RAV controls were left untouched

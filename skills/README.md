# Skills

This directory stores version-controlled Jarvis agent skills.

## Core skill
- `jarvis-core-workflow/SKILL.md` — mandatory start-of-task and safe execution workflow for GitHub, Notion, OPPO/Termux, Windows PC, and tool inventory.

## Install / load
- OpenCode project skill: keep the skill at `.opencode/skills/jarvis-core-workflow/SKILL.md` or the project-level `skills/jarvis-core-workflow/SKILL.md`. OpenCode discovers project skills from supported project skill directories; restart the OpenCode session after adding/updating a skill.
- Shared agents directory: copy to `~/.agents/skills/jarvis-core-workflow/SKILL.md` when that agent runtime uses the shared `.agents/skills` convention.
- Other runtimes: load the complete `SKILL.md` as the system/project operating instruction; do not assume an automatic installer exists.
- Do not copy secrets into the skill or any repository file.

After installation, verify discovery using the runtime's skill/debug listing and inspect the loaded description. A file existing on disk alone is not proof that the runtime loaded it.

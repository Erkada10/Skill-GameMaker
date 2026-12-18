# Установка под конкретный агент

## Быстрый способ (все агенты)
```bash
python scripts/install_skills.py
```
Скрипт копирует скиллы в кросс-платформенный путь `.agents/skills/` и создаёт копии в каталогах агентов (симлинки на POSIX, копии на Windows).

## Ручные пути по агентам

| Агент | Файл правил | Скиллы (проект) | Скиллы (глобально) |
|---|---|---|---|
| Claude Code (2.1.277+) | AGENTS.md напрямую; CLAUDE.md с `@AGENTS.md` для правил, специфичных для Claude | `.claude/skills/<имя>/SKILL.md` | `~/.claude/skills/` |
| OpenAI Codex CLI | AGENTS.md (основной файл) | `.codex/skills/` | `~/.codex/skills/` |
| Cursor | AGENTS.md; детальные правила — `.cursor/rules/` | `.cursor/skills/` | `~/.cursor/skills/` |
| GitHub Copilot | AGENTS.md; альтернатива `.github/copilot-instructions.md` | `.github/skills/` | — |
| Gemini CLI | GEMINI.md — **по умолчанию AGENTS.md не читает**; включить через `.gemini/settings.json` (`context.fileName`) | `.gemini/skills/` | `~/.gemini/skills/` |
| OpenCode | AGENTS.md | `.agent/skills/` | `~/.opencode/skills/` |
| Windsurf/Devin, Zed, Warp, Aider, Junie | AGENTS.md | см. док-цию агента | — |

## Проверка установки
Скажите агенту: «перечисли доступные навыки». Должны быть: game-builder, spec-writer, token-saver, answer-quality, weak-model.

## Известные нюансы
- Установщик `npx skills add` создаёт симлинк в `.claude/skills/`, который иногда не создаётся — лечится флагом `--copy` или этим скриптом напрямую.
- Claude Code не читает `.agents/` — поэтому скрипт делает копии в каталог конкретного агента.
- Gemini CLI: без `context.fileName` ваш AGENTS.md молча игнорируется — файл `.gemini/settings.json` уже в репозитории.

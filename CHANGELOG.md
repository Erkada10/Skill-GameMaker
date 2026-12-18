# CHANGELOG

## 1.0 — 2026-12-18
- Первый релиз репозитория game-forge.
- Универсальный слой: AGENTS.md (указатель ~40 строк), CLAUDE.md с @AGENTS.md, .gemini/settings.json для Gemini CLI, .cursor/rules/main.mdc.
- Скиллы: game-builder (перенесён артефакт v1.6-portable без изменений), spec-writer 1.0, token-saver 1.0, answer-quality 1.0, weak-model 1.0.
- game-builder дополнен references/polish-lab.md: jim-сцены, слепое A/B, память вкуса, REPORT.md (заимствования из studioigor).
- Скрипты: install_skills.py (кросс-агентная установка), extract_skill_blocks.py, validate_repo.py (хеши, самотест, структура).
- eval/: набор 11 should / 9 should-not для game-builder.
- Долги (не скрыты): eval-петли четырёх авторских скиллов не прогнаны на живых агентах; живой playwright-прогон не выполнялся в среде пользователя.

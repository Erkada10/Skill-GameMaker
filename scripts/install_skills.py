#!/usr/bin/env python3
# Копирует скиллы репозитория в каталоги агентов.
# Запуск: python install_skills.py [--repo .] [--targets .agents,.claude,.codex,.cursor,.github,.gemini]
import os, sys, shutil

AGENT_DIRS = ['.agents/skills', '.claude/skills', '.codex/skills',
              '.cursor/skills', '.github/skills', '.gemini/skills']

def copy_skill(src, dst):
    try:
        if os.path.islink(dst): os.remove(dst)
        elif os.path.isdir(dst): shutil.rmtree(dst)
    except FileNotFoundError:
        pass
    if hasattr(os, 'symlink'):
        try:
            os.symlink(os.path.abspath(src), dst); return 'symlink'
        except OSError:
            pass
    shutil.copytree(src, dst, dirs_exist_ok=True); return 'copy'

def main():
    repo = sys.argv[sys.argv.index('--repo')+1] if '--repo' in sys.argv else '.'
    skills = sorted(d for d in os.listdir(os.path.join(repo, 'skills'))
                    if os.path.isfile(os.path.join(repo, 'skills', d, 'SKILL.md')))
    if not skills:
        print('net skillov v skills/'); sys.exit(2)
    for agent_dir in AGENT_DIRS:
        full = os.path.join(repo, agent_dir)
        os.makedirs(full, exist_ok=True)
        for s in skills:
            mode = copy_skill(os.path.join(repo, 'skills', s), os.path.join(full, s))
            print('%-14s %-15s %s' % (s, agent_dir, mode))
    print('ustanovleno: %d skillov v %d katalogov' % (len(skills), len(AGENT_DIRS)))

main()

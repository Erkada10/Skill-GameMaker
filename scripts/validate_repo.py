#!/usr/bin/env python3
# Проверка целостности репозитория game-forge.
# 1) sha256 встроенных блоков против таблицы в SKILL.md; 2) самотест game_sanity.py;
# 3) обязательные поля шапки скиллов; 4) наличие ключевых файлов.
import re, os, sys, hashlib, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FENCE = '`' * 4
EMBED_RE = re.compile(r'<!-- embed:([\w.-]+) -->\n' + re.escape(FENCE) + r'\w*\n(.*?)\n' + re.escape(FENCE), re.S)
HASH_ROW = re.compile(r'^\|\s*([\w.-]+)\s*\|[^|]*\|\s*([0-9a-f]{16})\s*\|', re.M)

def check_skill(skill):
    problems = []
    path = os.path.join(ROOT, 'skills', skill, 'SKILL.md')
    if not os.path.isfile(path):
        return [skill + ': SKILL.md otsutstvuet']
    text = open(path, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---', text, re.S)
    if not m: return [skill + ': net yaml-shapki']
    head = m.group(1)
    for field in ('name:', 'description:'):
        if field not in head: problems.append(skill + ': net polya ' + field)
    if 'name:' in head:
        nm = re.search(r'name:\s*([\w-]+)', head)
        if nm and not re.fullmatch(r'[a-z][a-z0-9-]*', nm.group(1)):
            problems.append(skill + ': name ne v formate [a-z-]')
    desc = re.search(r'description:\s*(.*)', head)
    if desc and len(desc.group(1)) > 1024:
        problems.append(skill + ': description dlinee 1024 simvolov')
    # хеш-таблица
    table = dict(HASH_ROW.findall(text))
    blocks = dict((m.group(1), m.group(2)) for m in EMBED_RE.finditer(text))
    for name, expected in table.items():
        if name not in blocks:
            problems.append(skill + ': blok ' + name + ' obozvachen v tablice, no otsutstvuet')
            continue
        actual = hashlib.sha256(blocks[name].encode('utf-8')).hexdigest()[:16]
        if actual != expected:
            problems.append('%s: hash %s = %s, ozhidalos %s' % (skill, name, actual, expected))
    extra = set(blocks) - set(table)
    if extra:
        problems.append(skill + ': bloki bez hesta v tablice: ' + ', '.join(sorted(extra)))
    # у game-builder: самотест
    if skill == 'game-builder' and 'game_sanity.py' in blocks:
        with tempfile.TemporaryDirectory() as td:
            p = os.path.join(td, 'game_sanity.py')
            open(p, 'w', encoding='utf-8').write(blocks['game_sanity.py'])
            r = subprocess.run([sys.executable, p, '--selftest'], capture_output=True, text=True, timeout=60)
            tail = r.stdout.strip().split('\n')[-1] if r.stdout.strip() else 'net vyvoda'
            if r.returncode != 0:
                problems.append('game-builder: samotest provalen (' + tail + ')')
            else:
                print('  samotest sanity: ' + tail)
    return problems

def main():
    fails = 0
    skills_dir = os.path.join(ROOT, 'skills')
    skills = sorted(d for d in os.listdir(skills_dir)
                    if os.path.isfile(os.path.join(skills_dir, d, 'SKILL.md')))
    for s in skills:
        probs = check_skill(s)
        print(('%-15s OK' % s) if not probs else ('%-15s FAIL' % s))
        for p in probs: print('  -', p); fails += 1
    for req in ['AGENTS.md', 'README.md', 'CHANGELOG.md', 'docs/token-economy.md',
                'docs/quality-loop.md', 'docs/install.md', 'scripts/install_skills.py',
                'scripts/extract_skill_blocks.py']:
        if not os.path.isfile(os.path.join(ROOT, req)):
            print('otsutstvuet:', req); fails += 1
    print('validate_repo: %d problem' % fails)
    sys.exit(0 if not fails else 1)

main()

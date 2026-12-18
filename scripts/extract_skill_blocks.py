#!/usr/bin/env python3
# Извлекает встроенные блоки из SKILL.md по маркеру embed и фенсам из четырёх бэктиков.
# Запуск: python extract_skill_blocks.py <SKILL.md> [--out DIR]
import re, os, sys

FENCE = '`' * 4
EMBED_RE = re.compile(r'<!-- embed:([\w.-]+) -->\n' + re.escape(FENCE) + r'\w*\n(.*?)\n' + re.escape(FENCE), re.S)

def main():
    if len(sys.argv) < 2:
        print('usage: extract_skill_blocks.py <SKILL.md> [--out DIR]'); sys.exit(2)
    text = open(sys.argv[1], encoding='utf-8').read()
    out = 'extracted' if '--out' not in sys.argv else sys.argv[sys.argv.index('--out')+1]
    os.makedirs(out, exist_ok=True)
    found = 0
    for m in EMBED_RE.finditer(text):
        name, content = m.group(1), m.group(2)
        open(os.path.join(out, name), 'w', encoding='utf-8').write(content + '\n')
        print(name, len(content.encode('utf-8')))
        found += 1
    print('extracted %d blocks -> %s' % (found, out))
    sys.exit(0 if found else 1)

main()

import json, shutil, os, html
from urunler import URUNLER
from metinler import METINLER

ROOT = __import__('os').path.dirname(__import__('os').path.abspath(__file__))
PUB = f'{ROOT}/../public'
os.makedirs(PUB, exist_ok=True)
for d in ('img', 'fonts'):
    shutil.copytree(f'{ROOT}/{d}', f'{PUB}/{d}', dirs_exist_ok=True)

pos = json.load(open(f'{ROOT}/hero_pos.json'))
isimler = '\n        '.join(
    f'<a class="isim stencil" href="#urun-{u["id"]}" style="left:{pos[u["id"]][0]}%;top:{pos[u["id"]][1] + 2}%">{html.escape(u["ad"])}<span>{html.escape(u["tur"])}</span></a>'
    for u in URUNLER)

t = open(f'{ROOT}/index.tpl.html', encoding='utf-8').read()
s_start = t.index('<script>')
t = t[:s_start] + t[s_start:].replace('\\\\', '\\')       # JS regex kacislari
t = (t.replace('{{SAHNE_ISIMLER}}', isimler)
      .replace('{{KESIM_SVG}}', open(f'{ROOT}/kesim.svg.txt').read())
      .replace('{{URUNLER_JSON}}', json.dumps(URUNLER, ensure_ascii=False))
      .replace('{{METINLER_JSON}}', json.dumps(METINLER, ensure_ascii=False)))
assert '{{' not in t
open(f'{PUB}/index.html', 'w', encoding='utf-8').write(t)

open(f'{PUB}/favicon.svg', 'w').write(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="8" fill="#1D2A44"/>'
    '<path d="M25 11h14l12 42H41l-2.4-9H25.4L23 53H13zm3 25h8l-4-16z" fill="#F1F2EE" fill-rule="evenodd"/>'
    '<rect x="12" y="28" width="40" height="3.5" fill="#1D2A44"/></svg>')
print('ok', len(t) // 1024, 'KB')

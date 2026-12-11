#!/usr/bin/env python3
"""Витягує текст слайдів із .pptx у .md для швидкого пошуку.

    python3 claude/tools/pptx_to_md.py "<лекція>.pptx" "<вихід>.md" ["<заголовок>"]

Потрібен лише стандартний Python — .pptx це zip з XML усередині.
Нотатки доповідача теж витягуються, якщо вони є.
"""
import zipfile, re, html, sys, datetime

def paras(xml):
    out=[]
    for para in re.findall(r'<a:p\s*/>|<a:p\b.*?</a:p>', xml, re.S):
        runs = re.findall(r'(<a:br\b)|<a:t(?:\s[^>]*)?>(.*?)</a:t>', para, re.S)
        line = ''.join(' ' if br else html.unescape(text) for br, text in runs)
        line = re.sub(r'\s+',' ', line).strip()
        if line: out.append(line)
    return out

def table(tbl):
    rows = [[' '.join(paras(tc)).replace('|', '\\|') for tc in re.findall(r'<a:tc\b.*?</a:tc>', tr, re.S)]
            for tr in re.findall(r'<a:tr\b.*?</a:tr>', tbl, re.S)]
    if not rows: return []
    width = max(map(len, rows))
    out = ['| ' + ' | '.join(r + [''] * (width - len(r))) + ' |' for r in rows]
    return out[:1] + ['|' + '---|' * width] + out[1:] + ['']

src, out = sys.argv[1], sys.argv[2]
source = src.split('/')[-1]
title = sys.argv[3] if len(sys.argv) > 3 else source
z = zipfile.ZipFile(src); names = z.namelist()
pres = z.read('ppt/presentation.xml').decode('utf-8')
rels = z.read('ppt/_rels/presentation.xml.rels').decode('utf-8')
rid2t = dict(re.findall(r'Id="([^"]+)"[^>]*Target="([^"]+)"', rels))
order = [rid2t[r].split('/')[-1] for r in re.findall(r'r:id="([^"]+)"', pres)
         if 'slides/' in rid2t.get(r,'')]

L = []
L.append(f"# {title} — сирий текст слайдів\n")
L.append(f"Автоматично витягнуто з `{source}` · {datetime.date.today().isoformat()}\n")
L.append("> Це **дослівний текст слайдів** для швидкого пошуку — не конспект. Формули й рисунки-картинки\n"
         "> сюди не потрапили, за точним записом — у сам файл.\n")
L.append("---\n")

for i, sname in enumerate(order, 1):
    path = 'ppt/slides/'+sname
    if path not in names: continue
    xml = z.read(path).decode('utf-8')
    tables = re.findall(r'<a:tbl\b.*?</a:tbl>', xml, re.S)
    lines = paras(re.sub(r'<a:tbl\b.*?</a:tbl>', '', xml, flags=re.S))
    if not lines and not tables: continue
    L.append(f"## Слайд {i} · {lines[0] if lines else 'таблиця'}\n")
    for line in lines[1:]:
        L.append(f"- {line}")
    L.append("")
    for tbl in tables:
        L.extend(table(tbl))
    rp = f'ppt/slides/_rels/{sname}.rels'
    if rp in names:
        nr = re.findall(r'Target="([^"]*notesSlide[^"]*)"', z.read(rp).decode('utf-8'))
        if nr:
            npath = 'ppt/notesSlides/'+nr[0].split('/')[-1]
            if npath in names:
                nt = [l for l in paras(z.read(npath).decode('utf-8')) if l.strip() != str(i)]
                if nt:
                    L.append("**Нотатки доповідача:**\n")
                    for l in nt: L.append(f"> {l}")
                    L.append("")

open(out,'w',encoding='utf-8').write("\n".join(L)+"\n")
print(f"слайдів: {len(order)}")

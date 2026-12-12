"""Mesa S07: troca o manifesto da Mesa no ar (index.html lido do artifact) pelo pack S07, mantendo os ADs e o template.
Gera mesa5/media (mídia leve) e mesa5/files.json (uploads + remoções). Uso: python3 mesa5.py <index.html no ar> <lista de arquivos no ar>"""
import json, re, subprocess, sys, importlib
from pathlib import Path
from PIL import Image
import common as C, guia
for m in ('quiddo', 'retrozap', 'sportdna'): importlib.import_module(m)
R = Path(__file__).parent; O = C.OUT; W = R / 'mesa7'; MD = W / 'media'; MD.mkdir(parents=True, exist_ok=True)
live = Path(sys.argv[1]).read_text(); RX = r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
m = re.search(RX, live, re.S); d = json.loads(m.group(2))
man = {}
for f in O.glob('manifest-*.json'):
    for p in json.loads(f.read_text())['pieces']: man[p['id']] = p
order = [p['id'] for p in C.PIECES]; SRC = {p['id']: p for p in C.PIECES}
def jpg(src, dst, w, crop=None, q=82):
    im = Image.open(src).convert('RGB')
    if crop: im = im.crop(crop)
    im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(dst, quality=q, optimize=True, progressive=True)
UP = []; P = []
GH = f'https://github.com/gtorniero/beyondtheworkproject/blob/social/packs/{C.PACK}'
SL = {'Quiddo': 'quiddo', 'Retrozap': 'retrozap', 'SPORT DNA': 'sportdna'}
for pid in order:
    p = dict(man[pid]); s = SRC[pid]; px = f'{C.PACK}-{pid}'
    for k in ('slot', 'title', 'notes', 'sticker', 'kind'): p[k] = s.get(k, p.get(k))
    p['editable'] = f"{GH}/{SL[p['brand']]}/editaveis/{pid}.html"
    if p['fmt'] == 'reel':
        dst = MD / f'{px}.mp4'
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(O / 'media' / p['media'][0]), '-vf', 'scale=720:-2', '-c:v', 'libx264', '-crf', '24', '-preset', 'medium',
                        '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', str(dst)], check=True)
        jpg(O / 'media' / f'{pid}-capa.png', MD / f'{px}-capa.jpg', 720); jpg(O / 'media' / f'{pid}-capa.png', MD / f'{px}-capa45.jpg', 600, crop=(0, 285, 1080, 1635))
        p['media'] = [f'{px}.mp4']; p['poster'] = f'{px}-capa.jpg'; p['cover'] = f'{px}-capa.jpg'; p['cover45'] = f'{px}-capa45.jpg'
        UP += [f'media/{px}.mp4', f'media/{px}-capa.jpg', f'media/{px}-capa45.jpg']
    else:
        prev = []
        for f in p['media']:
            n = f'{C.PACK}-' + f.replace('.png', '.jpg'); jpg(O / 'media' / f, MD / n, 720); prev.append(n); UP.append(f'media/{n}')
        p['previews'] = prev
    p['mudou'] = 'Peça nova do Pack S07 (22–29/12).'
    P.append(p)
d['arquivo'] = d.get('arquivo', []) + [dict(id=q['id'], title=q['title'], dia=q.get('dia'), version=q['version']) for q in d['pieces']]
d.update(pack=C.PACK, rodada=1, titulo=f'PACK SEMANAL {C.NUM} · {C.SEMANA}', days={str(k): f'Dia {k} · {v}' for k, v in C.DIAS.items()}, pieces=P, grade={}, final={},
         guiaHtml=__import__('markdown').markdown(guia.guia_md(P), extensions=['tables', 'fenced_code']), prompt=guia.PROMPT)
d['adsLote'] = ['11/12 · Pack S07 (22–29/12) na Mesa: 48 peças novas (12 reels, 12 carrosséis e 24 sequências de story de 3 quadros). Natal, entre festas e Réveillon. SPORT DNA troca o Dicionário DNA pela Enquete DNA e não reaproveita D-R24, D-R25 e D-S43. Retrozap volta a ter "Comece grátis" (oferta do lançamento de 09/12). Nenhuma candidata: o S06 terminou sem peça sem decisão. Aprove até domingo 21h.'] + d.get('adsLote', [])
js = json.dumps(d, ensure_ascii=False).replace('</', '<\\/'); html = live[:m.start(2)] + js + live[m.end(2):]
(W / 'index.html').write_text(html)
# remoções: tudo que o novo manifesto não cita
live_files = ['index.html'] + sorted({'media/' + x for x in re.findall(r'([A-Za-z0-9_.-]+\.(?:jpg|mp4|png))', live)})
DEL = [f for f in live_files if f != 'index.html' and f.split('/', 1)[-1] not in js]
F = {x: str(W / x) for x in UP}; F.update({x: None for x in DEL})
(W / 'files.json').write_text(json.dumps(F, indent=0)); print('pieces', len(P), 'up', len(UP), 'del', len(DEL), 'keep', len(live_files) - len(DEL) - 1)

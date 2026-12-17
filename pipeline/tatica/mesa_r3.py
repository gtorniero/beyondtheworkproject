"""Mesa, rodada 2 (17/12): stories sem a linha da DM (v2), D-C27 v2 (winner), novos D-S66, D-C28, D-R34; tira da Mesa os reprovados já substituídos."""
import json, re, hashlib, subprocess, importlib.util
from pathlib import Path
H = Path(__file__).resolve().parent; SC = H.parent; OUT = H / 'out'; MM = SC / 'mesa/media'
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
def h10(f): return hashlib.md5(open(f, 'rb').read()).hexdigest()[:10]
src = (H / 'sync.py').read_text(); CAPS = eval(re.search(r'CAPS = (\{.*?\})\nCAPS.update', src, re.S).group(1)); CAPS.update(eval(re.search(r'CAPS.update\((\{.*?\})\)\nNOTES', src, re.S).group(1))); CAP27 = eval(re.search(r'CAP27 = (\(.*?\))\nadd', src, re.S).group(1))
RX = r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
p = SC / 'mesa/index.html'; s = p.read_text(); D = json.loads(re.search(RX, s, re.S).group(2))
files = {}
files = {}
ED = 'https://github.com/gtorniero/beyondtheworkproject/blob/social/packs/S07/sportdna/editaveis/'
SC_ = '(story, sem legenda; postar os 3 quadros em sequência, no mesmo horário)'
NEW = [(0, 'sex 19/12', '12h30', 'D-C29', 'carrossel', 'Dica de corrida · Prova: largue mais devagar (guia salvável)', CAPS['D-C29'], 'Cobre o feed de sex 19/12, que estava vazio. RUN: largada de prova, ritmo por km desenhado, erro comum, o que fazer. Sem promessa de saúde.'),
       (0, 'seg 21/12', '19h45', 'D-R35', 'reel', 'Tática em 30 segundos · Ventou? Muda o jogo', CAPS['D-R35'], 'Cobre o feed de seg 21/12, que estava vazio. Vento a favor (mais spin), vento contra (mais fundo), dica de lob e curta. Mixkit sem voz, faixa diferente.')]
D['pieces'] = [x for x in D['pieces'] if x['id'] not in [n[3] for n in NEW]]
for day, dia, slot, pid, fmt, tit, cap, notes in NEW:
    x = dict(id=pid, brand='SPORT DNA', fmt=fmt, day=day, dia=dia, slot=slot, title=tit, kind='tática', caption=cap, notes=notes, version=f'S07-{pid}-v1', v=1,
             editable=ED + f'{pid}.html', sticker='', music='', frames=0, mudou='Peça nova (17/12).')
    if fmt == 'reel':
        ff('-i', OUT / f'{pid}.mp4', '-vf', 'scale=720:1280', '-c:v', 'libx264', '-crf', 23, '-preset', 'medium', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', MM / f'S07-{pid}.mp4')
        ff('-i', OUT / f'{pid}-capa.jpg', '-vf', 'scale=720:1280', '-q:v', 4, MM / f'S07-{pid}-capa.jpg'); ff('-i', OUT / f'{pid}-capa45.jpg', '-vf', 'scale=720:900', '-q:v', 4, MM / f'S07-{pid}-capa45.jpg')
        for k in ('.mp4', '-capa.jpg', '-capa45.jpg'): files[f'media/S07-{pid}{k}'] = f'mesa/media/S07-{pid}{k}'
        x.update(media=[f'S07-{pid}.mp4'], poster=f'S07-{pid}-capa.jpg', cover=f'S07-{pid}-capa.jpg', cover45=f'S07-{pid}-capa45.jpg', duration=18.4, music='Mixkit, sem voz', hash=h10(MM / f'S07-{pid}.mp4'))
    else:
        n = 3 if fmt == 'story' else 7; sz = 'scale=720:1280' if fmt == 'story' else 'scale=864:1080'
        for i in range(1, n + 1):
            ff('-i', OUT / f'{pid}-{i}.png', '-vf', sz, '-q:v', 4, MM / f'S07-{pid}-{i}.jpg'); files[f'media/S07-{pid}-{i}.jpg'] = f'mesa/media/S07-{pid}-{i}.jpg'
        x.update(media=[f'{pid}-{i}.png' for i in range(1, n + 1)], previews=[f'S07-{pid}-{i}.jpg' for i in range(1, n + 1)], duration=None, frames=3 if fmt == 'story' else 0,
                 sticker='Sem adesivo: a enquete está desenhada na arte.' if fmt == 'story' else '', hash=h10(MM / f'S07-{pid}-1.jpg'))
    D['pieces'].append(x)
s = re.sub(RX, lambda m: m.group(1) + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + m.group(3), s, flags=re.S)
p.write_text(s); json.dump(files, open(H / 'files_r3.json', 'w')); print(len(files), 'arquivos ·', len(D['pieces']), 'peças')

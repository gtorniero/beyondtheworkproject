"""Mesa, rodada 2 (17/12): stories sem a linha da DM (v2), D-C27 v2 (winner), novos D-S66, D-C28, D-R34; tira da Mesa os reprovados já substituídos."""
import json, re, hashlib, subprocess, importlib.util
from pathlib import Path
H = Path(__file__).resolve().parent; SC = H.parent; OUT = H / 'out'; MM = SC / 'mesa/media'
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
def h10(f): return hashlib.md5(open(f, 'rb').read()).hexdigest()[:10]
src = (H / 'sync.py').read_text(); CAPS = eval(re.search(r'CAPS = (\{.*?\})\nNOTES', src, re.S).group(1)); CAP27 = eval(re.search(r'CAP27 = (\(.*?\))\nadd', src, re.S).group(1))
RX = r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
p = SC / 'mesa/index.html'; s = p.read_text(); D = json.loads(re.search(RX, s, re.S).group(2))
files = {}
TIRA = ['D-C23', 'D-R28', 'D-R29', 'D-S44', 'D-S46', 'D-S48', 'D-S49', 'D-S50', 'D-S51', 'D-S42', 'Q-C20', 'Q-S42', 'R-C20']
D['pieces'] = [x for x in D['pieces'] if x['id'] not in TIRA]
DM = 'v2 (17/12): tirei a linha "Manda A ou B na DM", como você pediu ("acaba com todos esses de direct"). No lugar: "A resposta está no próximo story →". O resto é igual.'
for x in D['pieces']:
    pid = x['id']
    if pid in [f'D-S5{i}' for i in range(3, 10)] + [f'D-S6{i}' for i in range(0, 6)]:
        pk = 'S08' if pid < 'D-S60' else 'S07'
        for i in (1, 2, 3):
            ff('-i', OUT / f'{pid}-{i}.png', '-vf', 'scale=720:1280', '-q:v', 4, MM / f'{pk}-{pid}-{i}-v2.jpg'); files[f'media/{pk}-{pid}-{i}-v2.jpg'] = f'mesa/media/{pk}-{pid}-{i}-v2.jpg'
        x.update(version=f'{pk}-{pid}-v2', v=2, previews=[f'{pk}-{pid}-{i}-v2.jpg' for i in (1, 2, 3)], mudou=DM, hash=h10(MM / f'{pk}-{pid}-1-v2.jpg'))
    if pid == 'D-C27':
        for i in range(1, 8):
            ff('-i', OUT / f'{pid}-{i}.png', '-vf', 'scale=864:1080', '-q:v', 4, MM / f'S07-{pid}-{i}-v2.jpg'); files[f'media/S07-{pid}-{i}-v2.jpg'] = f'mesa/media/S07-{pid}-{i}-v2.jpg'
        x.update(version='S07-D-C27-v2', v=2, previews=[f'S07-{pid}-{i}-v2.jpg' for i in range(1, 8)], caption=CAP27,
                 mudou='v2 (17/12): "winner" no lugar de "vencedor", como você pediu (quadro 6 e legenda). O resto é igual.', hash=h10(MM / 'S07-D-C27-6-v2.jpg'))
ED = 'https://github.com/gtorniero/beyondtheworkproject/blob/social/packs/S07/sportdna/editaveis/'
SC_ = '(story, sem legenda; postar os 3 quadros em sequência, no mesmo horário)'
NEW = [(0, 'dom 20/12', '12h', 'D-S66', 'story', 'Enquete Tática: chegou na quadra, e o aquecimento? · sequência de 3', SC_, 'No lugar do D-S42 (reprovado). Bater bola 5 minutos antes de valer ponto: você acha o tempo da bola. Sem promessa de saúde.'),
       (6, 'dom 27/12', '12h30', 'D-C28', 'carrossel', 'Tática em 30 segundos · Duplas: onde ficar e quem pega a bola (guia salvável)', CAPS['D-C28'], 'No lugar do D-R28 (reprovado). Tática em carrossel, como você pediu. Um no fundo e um na rede no saque, andar juntos, bola do meio, falar "Minha!", erro comum (ficar no meio da quadra).'),
       (8, 'ter 29/12', '19h45', 'D-R34', 'reel', 'Tática em 30 segundos · Lob: defesa ou ataque?', CAPS['D-R34'], 'No lugar do D-R29 (reprovado). Lob de defesa (alto e fundo) e de ataque (por cima do backhand), erro comum (lob curto). Mixkit sem voz, faixa diferente dos outros reels.')]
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
D['rodada'] = 2
s = re.sub(RX, lambda m: m.group(1) + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + m.group(3), s, flags=re.S)
p.write_text(s); json.dump(files, open(H / 'files_r2.json', 'w')); print(len(files), 'arquivos ·', len(D['pieces']), 'peças')

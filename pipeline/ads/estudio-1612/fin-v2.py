"""Fecha o lote RACKET dor: pastas em ads/em-aprovacao/sportdna + LEIA-ME; mídia 720 p para a Mesa; manifesto da Mesa.
Uso: python3 fin.py <live.html>"""
import sys, json, re, hashlib, shutil, subprocess
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rk33 import ADS
from meta import texto, titulo
H = Path(__file__).resolve().parent; S = H.parent / 'social'; OUT = H / 'out'; M = H.parent / 'mesa' / 'media'; M.mkdir(parents=True, exist_ok=True)
RAW = 'https://raw.githubusercontent.com/gtorniero/beyondtheworkproject/social/'
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
def h(x): return hashlib.md5(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:10]
def url(v, term): return f'https://sportdna.com.br/racket/?utm_source=meta&utm_medium=paid_social&utm_campaign=racket_v2_1612&utm_term={term}&utm_content={v}'
CAMP = 'RACKET DNA | Compra | Escolher raquete'
BASE = 'Mesmo visual do lote de 16/12 (que você gostou), no molde do ADC-RK-20-A. v2: motes novos (Joga tênis? Descubra a raquete que mais combina com o seu jogo / Raquete custa R$ 2.000, errar custa caro) e tela do relatório sem manter ou trocar.'
NOTE = ('Tela real do relatório do site (sportdna.com.br/racket), com marcas, modelos e atletas borrados. Nenhum número é apresentado como se fosse da pessoa: '
        'o texto diz o que ela vai ver, não o resultado dela. Sem voz; música de banco Mixkit. Passou pelo filtro de duplo sentido.')
UP = []; ent = []
for a in ADS:
    term = a['dor'].replace(' ', '-').replace('º', '')
    for kind, vid in (('video', a['id']), ('static', a['es'])):
        v = vid + '-v2'; d = S / 'ads/em-aprovacao/sportdna' / v; d.mkdir(parents=True, exist_ok=True)
        if kind == 'video':
            shutil.copy(OUT / f'{v}_reels-stories-9x16.mp4', d); shutil.copy(OUT / f'{v}_capa-9x16.jpg', d)
            files = f'- `{v}_reels-stories-9x16.mp4`: Reels e Stories (13 s, música de banco, sem voz).\n- `{v}_capa-9x16.jpg`: capa.'
            fmt = 'Vídeo 9:16 · 13 s · música de banco Mixkit, sem voz.'
            ff('-i', d / f'{v}_reels-stories-9x16.mp4', '-vf', 'scale=720:-2', '-c:v', 'libx264', '-crf', '24', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', M / f'{v}.mp4')
            Image.open(OUT / f'{v}_capa-9x16.jpg').convert('RGB').resize((720, 1280)).save(M / f'{v}-capa.jpg', quality=86); UP += [f'{v}.mp4', f'{v}-capa.jpg']
            e = dict(fmt='reel', media=[f'{v}.mp4'], cover=f'{v}-capa.jpg', duration=13.0)
        else:
            for suf in ('feed-4x5', 'stories-reels-9x16'): shutil.copy(OUT / f'{v}_{suf}.png', d)
            files = f'- `{v}_feed-4x5.png`: Feed (4:5).\n- `{v}_stories-reels-9x16.png`: Stories e Reels (9:16).'
            fmt = 'Estático 4:5 (feed) e 9:16 (stories/reels).'
            for suf, s2 in (('feed-4x5', '4x5'), ('stories-reels-9x16', '9x16')):
                im = Image.open(OUT / f'{v}_{suf}.png').convert('RGB'); im.resize((720, int(im.height * 720 / im.width))).save(M / f'{v}-{s2}.jpg', quality=86); UP.append(f'{v}-{s2}.jpg')
            e = dict(fmt='adaptacao', media=[f'{v}-4x5.jpg'], cover=f'{v}-4x5.jpg', previews=[f'{v}-4x5.jpg', f'{v}-9x16.jpg'], duration=None,
                     imgs=[{'src': f'{v}-4x5.jpg', 'label': 'Feed 4:5', 'w': '100%'}, {'src': f'{v}-9x16.jpg', 'label': 'Stories/Reels 9:16', 'w': '100%'}])
        hook = ' '.join(a['hook']).replace('*', '').replace('\u00a0', ' ')
        (d / 'LEIA-ME.md').write_text(f'''# {v} · RACKET · {hook}

Versão: {v} · SPORT DNA · aguardando aprovação na Mesa (lote racket-v2-1612; v2 pedida pelo Gui em 16/12: motes de performance e de custo, tela sem "manter ou trocar")

- **Campanha sugerida:** {CAMP}
- **Base:** {BASE}
- **Formato:** {fmt}
- **Título:** {titulo(a['dor'])}
- **CTA na arte:** "{a['cta']} →" · Botão do anúncio: Saiba mais.
- **URL final:** {url(v, term)}

## Texto principal (4 linhas)

{texto(a['dor'])}

## Notas

{NOTE}

## Arquivos

{files}

Nada foi enviado à conta de anúncios.
''')
        x = dict(id=vid, brand='SPORT DNA', lote='racket-v2-1612', title=f"RACKET · {'vídeo' if kind == 'video' else 'estático'} · {hook}".replace('\u00a0', ' '), version=v, v=2, formato=fmt,
                 objetivo=f'Baixar o CPA de {CAMP} (equilíbrio ~R$ 22 por compra).', publico='Tenistas amadores de 25 a 55 anos (o da campanha atual).', hipotese=BASE,
                 copy=texto(a['dor']), titulo=titulo(a['dor']), cta=f'Na arte: "{a["cta"]} →". Botão do anúncio: Saiba mais.', url=url(v, term),
                 direitos=['Telas reais do site com marcas borradas; vídeo de banco Mixkit sem rosto em close; música Mixkit; sem voz e sem IA.'], notes=NOTE,
                 producao='pronto para revisão', mudou='v2 (16/12): você pediu outro mote (performance e custo, não só dor) e a tela sem manter ou trocar. Visual igual ao v1.', arquivos=[{'label': 'LEIA-ME', 'path': f'{RAW}ads/em-aprovacao/sportdna/{v}/LEIA-ME.md'}], **e)
        x['hash'] = h(x); ent.append(x)
    print('ok', a['id'], a['es'], flush=True)
# Mesa
RX = r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
s = Path(sys.argv[1]).read_text(); D = json.loads(re.search(RX, s, re.S).group(2))
vids = [x for x in ent if x['fmt'] == 'reel']; sts = [x for x in ent if x['fmt'] != 'reel']
order = [y for pair in zip(vids, sts) for y in pair]
D['ads'] = order  # o resto já foi decidido (aprovado em 13/12) e sai da Mesa, como você pediu
D['adsLote'] = ['16/12 · v2 do lote RACKET, como você pediu: mesmo visual, motes novos. Performance: "Joga tênis? Descubra a raquete que mais combina com o seu jogo", "Quer jogar melhor? Comece pela raquete certa", "A melhor raquete pro seu jogo. Em 3 minutos", "Seu jogo pode render mais". Custo: "Raquete custa R$ 2.000. Errar custa caro", "Não erre na sua próxima raquete". A tela do relatório agora é só o resultado (DNA Score e as 3 raquetes) e o top 10, sem o bloco de manter ou trocar. Atenção: o site no ar ainda mostra "Vale manter ou trocar?" na prévia; quando a versão nova for publicada, troco a tela em minutos.']
# D-S52 (story de seg 21/12) no Dia 0
from PIL import Image as I2
for i in (1, 2, 3):
    I2.open(S / f'packs/S06/sportdna/stories/D-S52-{i}.png').convert('RGB').resize((720, 1280)).save(M / f'S06-D-S52-{i}.jpg', quality=86); UP.append(f'S06-D-S52-{i}.jpg')
D['days']['0'] = 'Dia 0 · semana de 17 a 21/12: correções SURF e o story novo de seg 21/12'
p = dict(id='D-S52', brand='SPORT DNA', fmt='story', day=0, dia='seg 21/12', slot='12h', title='Enquete DNA · RUN: Qual treino você nunca pula? · sequência de 3', kind='story',
         caption='(story, sem legenda; postar os 3 quadros em sequência, no mesmo horário)',
         notes='Story novo para seg 21/12, no lugar do D-S43, que você reprovou. Formato Enquete DNA do S07 (base: D-S45), com pergunta nova: Rodagem leve, Tiro na pista, Treino longo ou Pulo todos. Dica: "Treino leve também conta. Constância vale mais que o treino perfeito." O quadro 3 é o CTA do RUN DNA já aprovado.',
         version='S06-D-S52-v1', v=1, media=['D-S52-1.png', 'D-S52-2.png', 'D-S52-3.png'], editable='https://github.com/gtorniero/beyondtheworkproject/blob/social/packs/S06/sportdna/editaveis/D-S52.html',
         duration=None, sticker='Sem adesivo: a enquete está desenhada na arte.', music='', frames=3, previews=['S06-D-S52-1.jpg', 'S06-D-S52-2.jpg', 'S06-D-S52-3.jpg'], mudou='Peça nova (14/12): cobre o buraco de seg 21/12.')
p['hash'] = h(p)
D['pieces'] = [x for x in D['pieces'] if x['id'] != 'D-S52']
i = max(k for k, x in enumerate(D['pieces']) if x.get('day') == 0) + 1; D['pieces'].insert(i, p)
s = re.sub(RX, lambda m: m.group(1) + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + m.group(3), s, flags=re.S)
(H.parent / 'mesa' / 'index.html').write_text(s)
json.dump({f'media/{u}': f'mesa/media/{u}' for u in dict.fromkeys(UP)}, open(H / 'files.json', 'w'))
print(len(D['ads']), 'ads ·', len(D['pieces']), 'peças ·', len(UP), 'arquivos')

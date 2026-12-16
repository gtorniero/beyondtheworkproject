"""Fecha o lote RACKET dor: pastas em ads/em-aprovacao/sportdna + LEIA-ME; mídia 720 p para a Mesa; manifesto da Mesa.
Uso: python3 fin.py <live.html>"""
import sys, json, re, hashlib, shutil, subprocess
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rk_v3 import ADS
from meta import texto, titulo
H = Path(__file__).resolve().parent; S = H.parent / 'social'; OUT = H / 'out'; M = H.parent / 'mesa' / 'media'; M.mkdir(parents=True, exist_ok=True)
RAW = 'https://raw.githubusercontent.com/gtorniero/beyondtheworkproject/social/'
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
def h(x): return hashlib.md5(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:10]
def url(v, term): return f'https://sportdna.com.br/racket/?utm_source=meta&utm_medium=paid_social&utm_campaign=racket_v3_1612&utm_term={term}&utm_content={v}'
CAMP = 'RACKET DNA | Compra | Escolher raquete'
BASE = 'Mesmo visual e mesmos motes da v2 (que você gostou). v3: a PRÉVIA NOVA do site (a sua raquete, o seu DNA de jogo e as 10 raquetes do perfil), mais tempo pra ler (22,5 s), telas inteiras e som do começo ao fim.'
NOTE = ('Tela real da prévia grátis do site (sportdna.com.br/racket), com marcas, modelos e atletas borrados. Nenhum número é apresentado como se fosse da pessoa: '
        'o texto diz o que ela vai ver, não o resultado dela. Sem voz; música de banco Mixkit. Passou pelo filtro de duplo sentido.')
UP = []; ent = []
for a in ADS:
    term = a['dor'].replace(' ', '-').replace('º', '')
    for kind, vid in (('video', a['id']), ('static', a['es'])):
        v = vid + '-v3'; d = S / 'ads/em-aprovacao/sportdna' / v; d.mkdir(parents=True, exist_ok=True)
        if kind == 'video':
            shutil.copy(OUT / f'{v}_reels-stories-9x16.mp4', d); shutil.copy(OUT / f'{v}_capa-9x16.jpg', d)
            files = f'- `{v}_reels-stories-9x16.mp4`: Reels e Stories (22,5 s, música de banco do início ao fim, sem voz).\n- `{v}_capa-9x16.jpg`: capa.'
            fmt = 'Vídeo 9:16 · 22,5 s · música de banco Mixkit, sem voz.'
            ff('-i', d / f'{v}_reels-stories-9x16.mp4', '-vf', 'scale=720:-2', '-c:v', 'libx264', '-crf', '24', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', M / f'{v}.mp4')
            Image.open(OUT / f'{v}_capa-9x16.jpg').convert('RGB').resize((720, 1280)).save(M / f'{v}-capa.jpg', quality=86); UP += [f'{v}.mp4', f'{v}-capa.jpg']
            e = dict(fmt='reel', media=[f'{v}.mp4'], cover=f'{v}-capa.jpg', duration=22.5)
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

Versão: {v} · SPORT DNA · aguardando aprovação na Mesa (lote racket-v3-1612; v3 pedida pelo Gui na Mesa em 16/12: prévia nova, mais tempo pra ler, telas inteiras, som sem corte)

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
        x = dict(id=vid, brand='SPORT DNA', lote='racket-v3-1612', title=f"RACKET · {'vídeo' if kind == 'video' else 'estático'} · {hook}".replace('\u00a0', ' '), version=v, v=3, formato=fmt,
                 objetivo=f'Baixar o CPA de {CAMP} (equilíbrio ~R$ 22 por compra).', publico='Tenistas amadores de 25 a 55 anos (o da campanha atual).', hipotese=BASE,
                 copy=texto(a['dor']), titulo=titulo(a['dor']), cta=f'Na arte: "{a["cta"]} →". Botão do anúncio: Saiba mais.', url=url(v, term),
                 direitos=['Telas reais do site com marcas borradas; vídeo de banco Mixkit sem rosto em close; música Mixkit; sem voz e sem IA.'], notes=NOTE,
                 producao='pronto para revisão', mudou='v3 (16/12): o que você apontou na v2. 1) Tela: agora é a prévia nova (sua raquete, DNA de jogo, 10 raquetes travadas), sem nota e sem manter ou trocar. 2) Tempo: 13 s → 22,5 s, cada tela fica quase 3 s. 3) Celular: saiu; a tela aparece inteira, sem cortar texto. 4) Som: o áudio da v2 parava no meio (bug na montagem); agora vai do começo ao fim, com faixa nova do Mixkit e saída suave.', arquivos=[{'label': 'LEIA-ME', 'path': f'{RAW}ads/em-aprovacao/sportdna/{v}/LEIA-ME.md'}], **e)
        x['hash'] = h(x); ent.append(x)
    print('ok', a['id'], a['es'], flush=True)
# Mesa
RX = r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
s = Path(sys.argv[1]).read_text(); D = json.loads(re.search(RX, s, re.S).group(2))
vids = [x for x in ent if x['fmt'] == 'reel']; sts = [x for x in ent if x['fmt'] != 'reel']
order = [y for pair in zip(vids, sts) for y in pair]
D['ads'] = order  # o resto já foi decidido (aprovado em 13/12) e sai da Mesa, como você pediu
D['adsLote'] = ['16/12 · v3 do lote RACKET, com o que você apontou na v2: a prévia nova do site (a sua raquete, o seu DNA de jogo e as 10 raquetes do seu perfil, sem nota e sem manter ou trocar), 22,5 s pra dar tempo de ler, telas inteiras sem o celular cortando e som do começo ao fim (o áudio da v2 parava no meio por um bug na montagem, já corrigido). Mesmos motes.']
s = re.sub(RX, lambda m: m.group(1) + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + m.group(3), s, flags=re.S)
(H.parent / 'mesa' / 'index.html').write_text(s)
json.dump({f'media/{u}': f'mesa/media/{u}' for u in dict.fromkeys(UP)}, open(H / 'files.json', 'w'))
print(len(D['ads']), 'ads ·', len(D['pieces']), 'peças ·', len(UP), 'arquivos')

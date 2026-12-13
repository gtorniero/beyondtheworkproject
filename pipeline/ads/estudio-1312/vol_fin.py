"""Fecha o lote "volume" (13/12): pastas em ads/em-aprovacao/sportdna com todos os posicionamentos + LEIA-ME; JSON para a Mesa."""
import json, subprocess, shutil
from pathlib import Path
from PIL import Image
H = Path(__file__).resolve().parent; W = H.parent; S = W.parent / 'social'; MK = W.parent / 'mk'; N = W / 'n1' / 'out'; M = W / 'mesa' / 'media'
def run(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)]))
def addmus(src, out, track='644', ss=40.0):
    T = dur(src)
    run('-i', src, '-ss', ss, '-i', MK / f'{track}.mp3', '-filter_complex', f'[1:a]atrim=0:{T},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.3,afade=t=out:st={T-0.8}:d=0.8,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo[a]',
        '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', T, '-movflags', '+faststart', out)
U = 'https://sportdna.com.br/surf/?utm_source=meta&utm_medium=paid_social&utm_campaign={c}&utm_term=volume&utm_content={v}'
PUB = 'Surfistas iniciantes e intermediários de 20 a 50 anos (interesses: surf, pranchas, shapers).'
OBJ = 'Levar ao teste SURF DNA (prévia grátis) e vender o relatório completo (R$ 19,99).'
A = [
 ('ADC-SF-02-v3', 'ADC-SF-02-v2', 'SURF · Calculadora grátis de volume', 'Tráfego para a calculadora grátis de volume (porta de entrada para o teste SURF DNA).',
  'Qual volume a sua prancha precisa ter? 🌊\nO volume é o quanto a prancha boia. Calcule grátis pelo seu peso e pelo seu nível e depois faça o SURF DNA para ver o tipo de prancha.', 'Calculadora de volume grátis', 'Calcular grátis',
  'https://sportdna.com.br/ferramentas/litragem/index.html?utm_source=meta&utm_medium=paid_social&utm_campaign=surf_volume&utm_content=ADC-SF-02-v3',
  'O endereço da calculadora (/ferramentas/litragem) é do site e fica com a sessão do Board; a palavra não aparece no anúncio.'),
 ('ADC-SF-05-v2', 'ADC-SF-05-v1', 'SURF · Duas 6\'0" com 10 L de volume de diferença', OBJ,
  'Duas 6\'0" podem ter 10 L de volume de diferença. 🏄\nO volume pesa na remada e na entrada da onda. O SURF DNA compara 416 tamanhos de 35 modelos, medida por medida, e mostra quanto a sua prancha deve boiar.\nPrévia grátis, 3 minutos, sem cadastro.',
  'Duas 6\'0": 10 L de volume de diferença', 'Fazer o teste', U.format(c='surf_kv_volume', v='ADC-SF-05-v2'), 'Tela trocada: a do v1 não está mais no banco de telas; usei a do resultado real (surf_res).'),
 ('ADC-SF-07-v2', 'ADC-SF-07-v1', 'SURF · A prancha do amigo foi feita pra outro surfista', OBJ,
  'A prancha do amigo foi feita pra outro surfista. 🏄\nO volume dela foi pensado para outro peso, outro nível e outro mar. O SURF DNA foi calibrado com 422 casos reais e mais de 1.000 fontes de surf para achar a sua.\nPrévia grátis, 3 minutos, sem cadastro.',
  'A prancha do amigo é de outro surfista', 'Fazer o teste', U.format(c='surf_kv_amigo', v='ADC-SF-07-v2'), 'Tela trocada para os cards de DNA (surf_cards).'),
 ('ADC-SF-11-v2', 'ADC-SF-11-v1', 'SURF · Qual prancha é a certa pra você?', OBJ,
  'Qual prancha é a certa pra você? 🏄\nEm 3 minutos, conte sobre seu corpo, seu surf e o seu mar. O SURF DNA compara 13 tipos de prancha e entrega medidas e volume prontos para levar à loja ou ao shaper.\nPrévia grátis, sem cadastro.',
  'Qual prancha é a certa pra você?', 'Fazer o teste', U.format(c='sf_teste_previa', v='ADC-SF-11-v2'), ''),
 ('ADC-SF-12-v2', 'ADC-SF-12-v1', 'SURF · Antes de comprar prancha, faça o teste', OBJ,
  'Vai comprar prancha? Faça o teste antes. 🏄\nUma prancha nova sai por R$ 1.500 a R$ 4.000. O SURF DNA mostra o tipo, as medidas e o volume certos para você: 17 medidas na ficha técnica, prontas para qualquer shaper. Prévia grátis; relatório completo por R$ 19,99.',
  'Antes de comprar, faça o teste', 'Fazer o teste', U.format(c='sf_antes_comprar', v='ADC-SF-12-v2'), 'Sem Black Friday no título (a v1 era só até 27/11). Tela trocada para o resultado real (surf_res).'),
 ('ADC-SF-13-v2', 'ADC-SF-13-v1', 'SURF · Sua prancha tem o volume certo?', OBJ,
  'Sua prancha tem o volume certo? 🏄\nO volume ajuda a decidir se você rema e entra na onda. Em 3 minutos, o SURF DNA calcula o seu pelo seu peso, nível e mar. Prévia grátis, sem cadastro.',
  'O seu volume certo', 'Fazer o teste', U.format(c='sf_volume', v='ADC-SF-13-v2'), 'Substitui o SF-13-v1, o melhor SURF da campanha (CTR 5,49%). Tela trocada para o resultado real (surf_res), que não tem a palavra "litros".'),
 ('ADC-SF-15-v2', 'ADC-SF-15-v1', 'SURF · Vai encomendar no shaper? Leve a ficha', OBJ,
  'Vai encomendar prancha no shaper? Leve a ficha pronta. 🏄\nComprimento, largura, espessura, volume e mais: 17 medidas do SURF DNA, calculadas para o seu surf. Prévia grátis · 3 minutos · sem cadastro.',
  'A ficha para o shaper', 'Fazer o teste', U.format(c='sf_shaper', v='ADC-SF-15-v2'), 'Tela trocada para os cards de DNA (surf_cards).'),
]
FILES = [('feed45', 'feed-4x5.png'), ('sq', 'feed-1x1.png'), ('story', 'stories-reels-9x16.png'), ('land', 'busca-audience-1.91x1.png')]
out = []
for v, old, t, obj, copy, tit, cta, url, note in A:
    o = N / v; d = S / 'ads/em-aprovacao/sportdna' / v; d.mkdir(parents=True, exist_ok=True)
    for f, n in FILES: shutil.copy(o / f'{v}-{f}.png', d / f'{v}_{n}')
    for f, n in (('story', 'reels-stories-9x16.mp4'), ('feed45', 'video-feed-4x5.mp4'), ('sq', 'video-feed-coluna-1x1.mp4')):
        addmus(o / f'{v}-motion-{f}.mp4', d / f'{v}_{n}')
    (d / 'LEIA-ME.md').write_text(f'''# {v} · {t}

Versão: {v} · SPORT DNA · aguardando aprovação na Mesa. Substitui o {old} (marcado NÃO USAR pelo Growth em 13/12).

**Por quê:** leitores do SURF DNA corrigiram e o Gui pediu (13/12): o certo é "volume", não "litros" nem "litragem". Tom de apoio, sem promessa.

- **Objetivo:** {obj}
- **Público:** {PUB}
- **CTA:** Na arte: "{cta}". Botão do anúncio: Saiba mais.
- **URL final:** {url}
{f"- **Atenção:** {note}" if note else ""}

## Copy

{copy}

Título: {tit}

## Arquivos (mesmo criativo em todos os posicionamentos)

**Vídeo** (12 s, música de banco Mixkit 644, sem voz):
- `{v}_reels-stories-9x16.mp4`: Stories e Reels.
- `{v}_video-feed-4x5.mp4`: Feed.
- `{v}_video-feed-coluna-1x1.mp4`: coluna e in-stream.

**Estático:**
- `{v}_feed-4x5.png`, `{v}_feed-1x1.png`, `{v}_stories-reels-9x16.png`, `{v}_busca-audience-1.91x1.png`.

Sem voz de IA. Nada foi enviado à conta de anúncios.
''')
    run('-i', d / f'{v}_reels-stories-9x16.mp4', '-vf', 'scale=720:-2', '-c:v', 'libx264', '-crf', '24', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', M / f'{v}.mp4')
    Image.open(d / f'{v}_feed-4x5.png').convert('RGB').resize((720, 900)).save(M / f'{v}-4x5.jpg', quality=86)
    Image.open(d / f'{v}_stories-reels-9x16.png').convert('RGB').resize((720, 1280)).save(M / f'{v}-capa.jpg', quality=86)
    out.append(dict(v=v, old=old, t=t, obj=obj, copy=copy, tit=tit, cta=cta, url=url, note=note))
    print('ok', v, flush=True)
json.dump(out, open(H / 'vol_ads.json', 'w'), ensure_ascii=False)

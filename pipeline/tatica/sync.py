"""Sincroniza o repo (packs S06/S07/S08 da SPORT DNA) com a rodada 1 da Mesa (16/12) e com as peças novas:
- STATUS.json por quadro (o postar.py casa peça+versão da agenda), com aprovado/reprovado do DB da Mesa;
- S06: D-S39/D-S42/D-R23 v2 (volume) e D-S52 entram na agenda; v1 sai;
- S07: substitutos D-S60, D-S61, D-C27, D-S62 (no lugar de D-S44, D-S46, D-C23, D-S50, reprovados);
- S08: D-R31 v2 (som novo); LEGENDAS.txt no formato que o postar.py lê.
Uso: python3 sync.py"""
import json, csv, io, glob, shutil, re
from pathlib import Path
H = Path(__file__).resolve().parent; SC = H.parent; PK = SC / 'social/packs'; OUT = H / 'out'
RAW = 'https://raw.githubusercontent.com/gtorniero/beyondtheworkproject/social/packs/'
COLS = 'data,hora,marca,formato,peca,versao,onde,arquivos,links,audio,titulo,como,serie,observacao,quadro,anterior'.split(',')
AUD = 'Música de banco (Mixkit) já no vídeo, sem narração; entrada e saída suaves.'
STORY_NOTE = 'Sequência de 3 sem adesivo: enquete desenhada → resposta → ponte pro teste. Estilo "Tática em 30 segundos" aprovado pelo Gui (16/12).'
# decisões da Mesa (DB, coleção reviews, chave S07_<id>)
DB = {}
for f in glob.glob(str(SC / 'db2/reviews/S07_*.json')):
    d = json.load(open(f)); DB[Path(f).stem[4:]] = (d.get('status'), d.get('version'))
def st_of(pid, ver):
    s, v = DB.get(pid, (None, None))
    if v == ver and s == 'aprovado': return True, 'aprovado (rodada 1 do S07, Mesa, 16/12)'
    if v == ver and s == 'reprovado': return False, 'reprovado (rodada 1 do S07, Mesa, 16/12)'
    return False, 'pendente'

def rd(pk):
    a = list(csv.DictReader(open(PK / pk / 'agenda.csv', encoding='utf-8')))
    s = json.load(open(PK / pk / 'STATUS.json', encoding='utf-8'))
    return a, s
def wr(pk, a, s):
    b = io.StringIO(); w = csv.DictWriter(b, fieldnames=COLS, lineterminator='\n'); w.writeheader(); w.writerows(a); (PK / pk / 'agenda.csv').write_text(b.getvalue(), encoding='utf-8')
    s['total'] = len(s['pecas']); s['liberadas'] = sum(1 for x in s['pecas'] if x.get('liberado'))
    (PK / pk / 'STATUS.json').write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding='utf-8')

def story_rows(pk, data, hora, pid, n, title, serie, files):
    rows = []
    for i in (1, 2, 3):
        rows.append(dict(data=data, hora=hora, marca='SPORT DNA', formato='story', peca=f'{pid}.{i}', versao=f'{pk}-{pid}.{i}-v{n}', onde='Instagram · story (sequência)',
                         arquivos=files[i - 1], links=RAW + f'{pk}/sportdna/stories/' + files[i - 1], audio='', titulo=title, como='postar.py', serie=serie,
                         observacao='sequência de 3, mesmo horário', quadro=str(i), anterior=f'{pid}.{i - 1}' if i > 1 else ''))
    return rows
def st_rows(pk, dia, hora, pid, n, fmt, ok_ver, frames=True):
    lib, sm = st_of(pid, ok_ver)
    if fmt == 'story':
        return [dict(peca=f'{pid}.{i}', versao=f'{pk}-{pid}.{i}-v{n}', marca='SPORT DNA', formato='story', dia=dia, hora=hora, liberado=lib, status_mesa=sm) for i in (1, 2, 3)]
    return [dict(peca=pid, versao=f'{pk}-{pid}-v{n}', marca='SPORT DNA', formato=fmt, dia=dia, hora=hora, liberado=lib, status_mesa=sm)]
def leg_story(pk, pid, n, dia, hora, title, note):
    return ''.join(f'{pk}-{pid}.{i}-v{n} · {dia} · {hora} · STORY (quadro {i} de 3) · {title}\nArquivos: {pid}-{i}.png\n\nNotas: {note}\n\n' + '-' * 60 + '\n\n' for i in (1, 2, 3))
def leg_feed(pk, pid, n, dia, hora, fmt, esp, title, arqs, cap, note, audio=True):
    return (f'{pk}-{pid}-v{n} · {dia} · {hora} · {fmt.upper()} · {esp} · {title}\nArquivos: {arqs}\n' + (f'Áudio: {AUD}\n' if audio else '')
            + f'\nLEGENDA\n{cap}\n\nNotas: {note}\n\n' + '-' * 60 + '\n\n')

# ======================= S06 =======================
a, s = rd('S06')
for r in a:
    if r['peca'] in ('D-S39.3', 'D-S42.3'):
        base = r['peca'][:5]; r['versao'] = f'S06-{r["peca"]}-v2'; r['arquivos'] = f'{base}-3-v2.png'; r['links'] = RAW + f'S06/sportdna/stories/{base}-3-v2.png'
    elif r['peca'] in ('D-S39.1', 'D-S39.2', 'D-S42.1', 'D-S42.2'):
        r['versao'] = f'S06-{r["peca"]}-v2'
    elif r['peca'] == 'D-R23':
        r['versao'] = 'S06-D-R23-v2'; r['arquivos'] = 'D-R23-v2.mp4, D-R23-capa.png, D-R23-capa.png'
        r['links'] = ' '.join(RAW + f'S06/sportdna/reels/{x}' for x in ('D-R23-v2.mp4', 'D-R23-capa.png', 'D-R23-capa.png'))
for x in s['pecas']:
    if re.match(r'D-(S39|S42)\.\d$|D-R23$', x['peca']) and x['versao'].endswith('-v1'):
        x['liberado'] = False; x['status_mesa'] = 'substituída pela v2 (13/12: "volume" no lugar de "litros")'
s['pecas'] = [x for x in s['pecas'] if not (re.match(r'D-(S39|S42)\.\d$|D-R23$', x['peca']) and x['versao'].endswith('-v2'))]
for pid, dia, fmt in (('D-S39', 'qui 17/12', 'story'), ('D-S42', 'dom 20/12', 'story'), ('D-R23', 'qui 17/12', 'reel')):
    s['pecas'] += st_rows('S06', dia, '12h' if fmt == 'story' else '19h45', pid, 2, fmt, f'S06-{pid}-v2')
if not any(r['peca'].startswith('D-S52') for r in a):
    a += story_rows('S06', '21/12/2026 (seg)', '12h', 'D-S52', 1, 'Enquete DNA · RUN: Qual treino você nunca pula? · sequência de 3', '', [f'D-S52-{i}.png' for i in (1, 2, 3)])
s['pecas'] = [x for x in s['pecas'] if not x['peca'].startswith('D-S52')] + st_rows('S06', 'seg 21/12', '12h', 'D-S52', 1, 'story', 'S06-D-S52-v1')
wr('S06', a, s)
L = (PK / 'S06/sportdna/LEGENDAS.txt').read_text(encoding='utf-8')
add = ''
for pid, dia, t in (('D-S39', 'qui 17/12', 'Dicionário DNA: Funboard · sequência de 3 (v2: "volume")'), ('D-S42', 'dom 20/12', 'Dicionário DNA · sequência de 3 (v2: "volume")')):
    if f'S06-{pid}.1-v2' not in L: add += leg_story('S06', pid, 2, dia, '12h', t, 'v2 (13/12): "volume" no lugar de "litros/litragem", pedido do Gui. Quadros 1 e 2 iguais ao v1.').replace(f'Arquivos: {pid}-3.png', f'Arquivos: {pid}-3-v2.png')
if 'S06-D-S52.1-v1' not in L: add += leg_story('S06', 'D-S52', 1, 'seg 21/12', '12h', 'Enquete DNA · RUN: Qual treino você nunca pula? · sequência de 3', 'Story novo no lugar do D-S43 (reprovado). Quadro 3 = CTA RUN DNA aprovado.')
(PK / 'S06/sportdna/LEGENDAS.txt').write_text(L.rstrip('\n') + '\n\n' + '-' * 60 + '\n\n' + add if add else L, encoding='utf-8')

# ======================= S07 =======================
a, s = rd('S07')
for x in s['pecas']:
    pid = x['peca'].split('.')[0]; ver = re.sub(r'\.\d(-v\d+)$', r'\1', x['versao'])
    if pid in DB:
        x['liberado'], x['status_mesa'] = st_of(pid, ver)
NEW7 = [  # dia, data, hora, id, fmt, esp, título, série, substitui
 ('ter 22/12', '22/12/2026 (ter)', '12h', 'D-S60', 'story', 'RACKET', 'Enquete Tática: lob alto ou passada? · sequência de 3', 'tatica-enquete-lob', 'D-S44'),
 ('qui 24/12', '24/12/2026 (qui)', '12h', 'D-S61', 'story', 'SURF', 'Enquete SURF: em qual onda da série você entra? · sequência de 3', 'surf-dica-serie', 'D-S46'),
 ('seg 28/12', '28/12/2026 (seg)', '12h', 'D-S62', 'story', 'RUN', 'Enquete RUN: treinou forte ontem, e hoje? · sequência de 3', 'run-dica-descanso', 'D-S50'),
 ('seg 28/12', '28/12/2026 (seg)', '12h30', 'D-C27', 'carrossel', 'RACKET', 'Devolução de saque: onde ficar? (guia salvável)', 'guia-salvavel-devolucao', 'D-C23'),
 ('sáb 26/12', '26/12/2026 (sáb)', '12h', 'D-S63', 'story', 'RACKET', 'Enquete Tática: ele está lá atrás, funda ou curta? · sequência de 3', 'tatica-enquete-curta', 'ALT:D-S48'),
 ('dom 27/12', '27/12/2026 (dom)', '12h', 'D-S64', 'story', 'RACKET', 'Enquete Tática: perdeu dois games seguidos · sequência de 3', 'tatica-enquete-dois-games', 'ALT:D-S49'),
 ('ter 29/12', '29/12/2026 (ter)', '12h', 'D-S65', 'story', 'RACKET', 'Enquete Tática: break point a seu favor · sequência de 3', 'tatica-enquete-ponto-importante', 'ALT:D-S51'),
 ('dom 20/12', '20/12/2026 (dom)', '12h', 'D-S66', 'story', 'RACKET', 'Enquete Tática: chegou na quadra, e o aquecimento? · sequência de 3', 'tatica-enquete-aquecimento', 'D-S42'),
 ('dom 27/12', '27/12/2026 (dom)', '12h30', 'D-C28', 'carrossel', 'RACKET', 'Duplas: onde ficar e quem pega a bola (guia salvável)', 'guia-salvavel-duplas', 'D-R28'),
 ('ter 29/12', '29/12/2026 (ter)', '19h45', 'D-R34', 'reel', 'RACKET', 'Tática em 30 segundos · Lob: defesa ou ataque?', 'tatica-30s-lob', 'D-R29'),
 ('sex 19/12', '19/12/2026 (sex)', '12h30', 'D-C29', 'carrossel', 'RUN', 'Dica de corrida · Prova: largue mais devagar (guia salvável)', 'run-dica-largada', 'FEED-19/12'),
 ('seg 21/12', '21/12/2026 (seg)', '19h45', 'D-R35', 'reel', 'RACKET', 'Tática em 30 segundos · Ventou? Muda o jogo', 'tatica-30s-vento', 'FEED-21/12'),
]
VER7 = {'D-S60': 2, 'D-S61': 2, 'D-S62': 2, 'D-S63': 2, 'D-S64': 2, 'D-S65': 2, 'D-C27': 2}
CAPS = {'D-C28': ('Duplas: onde ficar e quem pega a bola. 🎾\nNo saque: um no fundo, um na rede. Andem juntos, como se estivessem ligados por uma corda.\n'
  'A bola do meio: combinem antes. Uma regra comum: pega quem está com o forehand no meio.\nFala antes da bola chegar: "Minha!", "Sua!". Erro comum: ficar no meio da quadra, onde a bola cai no pé.\n\n'
  'Manda pro seu parceiro de dupla. E você: joga mais simples ou duplas? 👇\nSeu estilo de jogo muda a raquete ideal. Teste grátis no link da bio.\n#tenis #tenisamador #duplas #taticadetenis #racketdna'),
  'D-R34': ('Lob: defesa ou ataque? 🎾\nEsticado e fora da quadra? Lob alto e fundo: dá tempo de voltar pro meio.\nEle colou na rede? Lob de ataque, mais baixo e rápido, por cima do lado do backhand dele.\n'
  'Erro comum: lob curto é smash dele. A margem do lob é a profundidade.\n\nE você: usa o lob? Conta aqui 👇\nSeu estilo de jogo muda a raquete ideal. Teste grátis no link da bio.\n#tenis #tenisamador #taticadetenis #lob #racketdna')}
CAPS.update({'D-C29': 'Prova: largue mais devagar. 🏃\nCom a multidão e a empolgação, os primeiros quilômetros costumam sair mais rápidos do que o ritmo treinado.\nQuem sai acima do ritmo costuma perder no fim mais tempo do que ganhou no começo.\nSegure o 1º km no ritmo de treino e, se sobrar perna depois da metade, acelere aos poucos.\n\nSalve antes da próxima prova. E você: costuma largar rápido demais? 👇\nO RUN DNA mostra o tênis certo pro seu jeito de correr. Link na bio.\n#corrida #corridaderua #provadecorrida #rundna',
 'D-R35': 'Ventou? Muda o jogo. 🎾\nVento nas costas: a bola costuma passar do fundo. Mais spin e menos força.\nVento contra: a bola encurta. Bata mais firme e mire mais fundo.\nDica: contra o vento, o lob segura dentro e a curta para mais rápido.\n\nE você: o vento te atrapalha? Conta aqui 👇\nSeu estilo de jogo muda a raquete ideal. Teste grátis no link da bio.\n#tenis #tenisamador #taticadetenis #racketdna'})
NOTES = {'D-C29': 'Cobre o feed de 19/12, que estava vazio (o Growth apontou). RUN: largada de prova, ritmo por km desenhado. Sem promessa de saúde.',
  'D-R35': 'Cobre o feed de 21/12, que estava vazio (o Growth apontou). Reel tática: vento a favor, contra e dica de lob/curta. Mixkit sem voz, faixa diferente.',
'D-C27': 'v2 (17/12): "winner" no lugar de "vencedor", pedido do Gui. Guia salvável: saque forte e fraco, largura, pra onde devolver, erro comum.',
  'D-C28': 'No lugar do D-R28 (reprovado). Guia salvável de duplas, tática alternando com carrossel (pedido do Gui).',
  'D-R34': 'No lugar do D-R29 (reprovado). Reel Tática em 30 segundos: lob de defesa e de ataque, erro comum. Mixkit sem voz, faixa diferente dos outros reels.'}
CAP27 = ('Devolução de saque: onde ficar? 🎾\nSaque forte: um passo atrás da linha. Saque fraco: um passo pra dentro.\nNa largura, fique no meio entre o saque no T e o aberto.\n'
         'Na dúvida, devolva fundo e no meio. Erro comum: querer o winner na devolução.\n\nSalve pro próximo jogo. E você: devolve atrás ou em cima da linha? 👇\n'
         'Seu estilo de jogo muda a raquete ideal. Teste grátis no link da bio.\n#tenis #tenisamador #taticadetenis #devolucao #racketdna')
add = ''
L = (PK / 'S07/sportdna/LEGENDAS.txt').read_text(encoding='utf-8')
for dia, data, hora, pid, fmt, esp, tit, serie, sub in NEW7:
    n = VER7.get(pid, 1)
    a = [r for r in a if not r['peca'].startswith(pid)]; s['pecas'] = [x for x in s['pecas'] if not x['peca'].startswith(pid)]
    if fmt == 'story':
        files = [f'{pid}-{i}.png' for i in (1, 2, 3)]
        for f in files: shutil.copy(OUT / f, PK / 'S07/sportdna/stories')
        a += story_rows('S07', data, hora, pid, n, tit, serie, files)
        if sub.startswith('ALT:'):
            for r in a[-3:]: r['observacao'] = f'sequência de 3, mesmo horário · alternativa ao {sub[4:]}: sai só um dos dois'
        if f'S07-{pid}.1-v{n}' not in L: add += leg_story('S07', pid, n, dia, hora, tit, ('v2 (17/12): sem a linha "Manda A ou B na DM" (pedido do Gui). ' if n > 1 else '') + (f'Alternativa ao {sub[4:]} (sem decisão na rodada 1): sai só um dos dois no horário. ' if sub.startswith('ALT:') else f'No lugar do {sub} (reprovado na rodada 1). ') + STORY_NOTE)
    elif fmt == 'carrossel':
        files = [f'{pid}-{i}.png' for i in range(1, 8)]
        for f in files: shutil.copy(OUT / f, PK / 'S07/sportdna/carrosseis')
        a.append(dict(data=data, hora=hora, marca='SPORT DNA', formato='carrossel', peca=pid, versao=f'S07-{pid}-v{n}', onde='Instagram · carrossel', arquivos=', '.join(files),
                      links=' '.join(RAW + 'S07/sportdna/carrosseis/' + f for f in files), audio='', titulo=tit, como='postar.py', serie=serie, observacao='', quadro='', anterior=''))
        if f'S07-{pid}-v{n}' not in L: add += leg_feed('S07', pid, n, dia, hora, 'carrossel', esp, tit, ', '.join(files), CAPS.get(pid, CAP27), NOTES.get(pid, ''), audio=False)
    else:
        files = [f'{pid}.mp4', f'{pid}-capa.jpg', f'{pid}-capa45.jpg']
        for f in files: shutil.copy(OUT / f, PK / 'S07/sportdna/reels')
        a.append(dict(data=data, hora=hora, marca='SPORT DNA', formato='reel', peca=pid, versao=f'S07-{pid}-v{n}', onde='Instagram · reel', arquivos=', '.join(files),
                      links=' '.join(RAW + 'S07/sportdna/reels/' + f for f in files), audio=AUD, titulo=tit, como='postar.py', serie=serie, observacao='', quadro='', anterior=''))
        if f'S07-{pid}-v{n}' not in L: add += leg_feed('S07', pid, n, dia, hora, 'reel', esp, tit, ', '.join(files), CAPS[pid], NOTES.get(pid, ''))
    shutil.copy(OUT / f'{pid}.html', PK / 'S07/sportdna/editaveis')
    s['pecas'] += st_rows('S07', dia, hora, pid, n, fmt, f'S07-{pid}-v{n}')
a.sort(key=lambda r: (r['data'][6:10], r['data'][3:5], r['data'][:2], r['hora'].zfill(5)))
wr('S07', a, s)
if add: (PK / 'S07/sportdna/LEGENDAS.txt').write_text(L.rstrip('\n') + '\n\n' + '-' * 60 + '\n\n' + add, encoding='utf-8')

# ======================= S08 =======================
src = (H / 'pack.py').read_text(); src = src[:src.rindex('\nmain()')]
ns = {'__file__': str(H / 'pack.py')}; exec(src, ns); P, DAYS = ns['P'], ns['DAYS']
man = {x['id']: x for x in json.loads(re.search(r'<script id="manifest" type="application/json">(.*?)</script>', (SC / 'mesa/index.html').read_text(), re.S).group(1))['pieces']}
VER = {'D-R30': 2, 'D-R31': 2, **{f'D-S5{i}': 2 for i in range(3, 10)}}
a, s = rd('S08')
for r in a:
    pid = r['peca'].split('.')[0]
    if pid in VER: r['versao'] = re.sub(r'-v\d+$', f'-v{VER[pid]}', r['versao'])
s['pecas'] = []; leg = ['SPORTDNA · PACK SEMANAL 08 (30/12/2026 a 05/01/2027) · Tática em 30 segundos\nReels: 1080×1920, 30 fps, H.264, música de banco (Mixkit) sem narração. Feed: 1080×1350. Stories: sequências de 3 quadros 1080×1920, sem adesivo (a enquete está desenhada).\n\n' + '-' * 60 + '\n\n']
for day, pid, fmt, slot, esp, tit, serie, cap, notes in P:
    dia = DAYS[day][0]; n = VER.get(pid, 1); mp = man.get(pid, {})
    s['pecas'] += st_rows('S08', dia, slot, pid, n, fmt, f'S08-{pid}-v{n}')
    if fmt == 'story':
        leg.append(leg_story('S08', pid, n, dia, slot, tit, ('v2 (17/12): sem a linha "Manda A ou B na DM" (pedido do Gui). ' if n > 1 else '') + (notes or STORY_NOTE)))
    else:
        arqs = ', '.join(f'{pid}-{i}.png' for i in range(1, 8)) if fmt == 'carrossel' else f'{pid}.mp4, {pid}-capa.jpg, {pid}-capa45.jpg'
        leg.append(leg_feed('S08', pid, n, dia, slot, fmt, esp, tit, arqs, cap or mp.get('caption', ''), (notes or mp.get('notes', '')) + (' v2 (16/12): som novo (faixa Mixkit diferente), pedido do Gui na Mesa.' if pid == 'D-R31' else ''), audio=(fmt == 'reel')))
wr('S08', a, s)
(PK / 'S08/sportdna/LEGENDAS.txt').write_text(''.join(leg), encoding='utf-8')
[shutil.copy(OUT / f'D-S5{i}-{k}.png', PK / 'S08/sportdna/stories') for i in range(3, 10) for k in (1, 2, 3)]; [shutil.copy(OUT / f'D-S5{i}.html', PK / 'S08/sportdna/editaveis') for i in range(3, 10)]
shutil.copy(OUT / 'D-R31.mp4', PK / 'S08/sportdna/reels'); shutil.copy(OUT / 'D-R31-capa.jpg', PK / 'S08/sportdna/reels'); shutil.copy(OUT / 'D-R31-capa45.jpg', PK / 'S08/sportdna/reels')
for pk in ('S06', 'S07', 'S08'):
    s = json.load(open(PK / pk / 'STATUS.json')); print(pk, 'liberadas', s['liberadas'], 'de', s['total'])

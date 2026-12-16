"""Mesa: D-R31 v2 (som novo) e os substitutos do S07 (D-S60, D-S61, D-C27, D-S62)."""
import json, re, hashlib, subprocess
from pathlib import Path
H = Path(__file__).resolve().parent; SC = H.parent; OUT = H / 'out'; MM = SC / 'mesa/media'
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
def h10(f): return hashlib.md5(open(f, 'rb').read()).hexdigest()[:10]
RX = r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
p = SC / 'mesa/index.html'; s = p.read_text(); D = json.loads(re.search(RX, s, re.S).group(2))
files = {}
# D-R31 v2
ff('-i', OUT / 'D-R31.mp4', '-vf', 'scale=720:1280', '-c:v', 'libx264', '-crf', 23, '-preset', 'medium', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', MM / 'S08-D-R31-v2.mp4')
ff('-i', OUT / 'D-R31-capa.jpg', '-vf', 'scale=720:1280', '-q:v', 4, MM / 'S08-D-R31-v2-capa.jpg')
ff('-i', OUT / 'D-R31-capa45.jpg', '-vf', 'scale=720:900', '-q:v', 4, MM / 'S08-D-R31-v2-capa45.jpg')
for x in D['pieces']:
    if x['id'] == 'D-R31':
        x.update(version='S08-D-R31-v2', v=2, media=['S08-D-R31-v2.mp4'], poster='S08-D-R31-v2-capa.jpg', cover='S08-D-R31-v2-capa.jpg', cover45='S08-D-R31-v2-capa45.jpg',
                 mudou='v2 (16/12): som trocado, como você pediu (outra faixa do Mixkit, do começo ao fim). Imagem igual.', hash=h10(MM / 'S08-D-R31-v2.mp4'))
for k in ('S08-D-R31-v2.mp4', 'S08-D-R31-v2-capa.jpg', 'S08-D-R31-v2-capa45.jpg'): files[f'media/{k}'] = f'mesa/media/{k}'
ED = 'https://github.com/gtorniero/beyondtheworkproject/blob/social/packs/S07/sportdna/editaveis/'
CAP27 = ('Devolução de saque: onde ficar? 🎾\nSaque forte: um passo atrás da linha. Saque fraco: um passo pra dentro.\nNa largura, fique no meio entre o saque no T e o aberto.\n'
         'Na dúvida, devolva fundo e no meio. Erro comum: querer o vencedor na devolução.\n\nSalve pro próximo jogo. E você: devolve atrás ou em cima da linha? 👇\n'
         'Seu estilo de jogo muda a raquete ideal. Teste grátis no link da bio.\n#tenis #tenisamador #taticadetenis #devolucao #racketdna')
SC_ = '(story, sem legenda; postar os 3 quadros em sequência, no mesmo horário)'
NEW = [(1, 'ter 22/12', '12h', 'D-S60', 'story', 'Enquete Tática: lob alto ou passada? · sequência de 3', 'D-S44', SC_,
        'Ele subiu na rede e você está esticado: A passada, B lob. Resposta B (o lob alto e fundo dá tempo de voltar pro meio). Tema novo (T7, lob defensivo).'),
       (3, 'qui 24/12', '12h', 'D-S61', 'story', 'Enquete SURF: em qual onda da série você entra? · sequência de 3', 'D-S46', SC_,
        'A primeira onda ou a segunda/terceira. Resposta: deixa a primeira passar (costuma ser a menor, e quem entra nela pode ficar no caminho das outras). Passou no filtro de duplo sentido; sem "volume".'),
       (7, 'seg 28/12', '12h', 'D-S62', 'story', 'Enquete RUN: treinou forte ontem, e hoje? · sequência de 3', 'D-S50', SC_,
        'Semana desenhada em barras. Resposta: leve ou descanso depois de um dia forte. Sem promessa de lesão.'),
       (7, 'seg 28/12', '12h30', 'D-C27', 'carrossel', 'Tática em 30 segundos · Devolução de saque: onde ficar? (guia salvável)', 'D-C23', CAP27,
        'Carrossel de tática (como você pediu: variar com carrossel). Saque forte, saque fraco, posição na largura, pra onde devolver, erro comum, fecho com ponte pro teste.'),
       (5, 'sáb 26/12', '12h', 'D-S63', 'story', 'Enquete Tática: ele está lá atrás, funda ou curta? · sequência de 3', 'ALT:D-S48', SC_, 'Curta quando ele está longe da linha; em cima da linha é presente. Alternativa em estilo tática ao D-S48 (que ficou sem decisão): sai só um dos dois.'),
       (6, 'dom 27/12', '12h', 'D-S64', 'story', 'Enquete Tática: perdeu dois games seguidos · sequência de 3', 'ALT:D-S49', SC_, 'Voltar pro básico (primeiro saque dentro, fundo no meio, uma mudança por vez). Alternativa ao D-S49 (sem decisão): sai só um dos dois.'),
       (8, 'ter 29/12', '12h', 'D-S65', 'story', 'Enquete Tática: break point a seu favor · sequência de 3', 'ALT:D-S51', SC_, 'No ponto importante, bola dentro com margem. Alternativa ao D-S51 (sem decisão): sai só um dos dois.')]
D['pieces'] = [x for x in D['pieces'] if x['id'] not in [n[3] for n in NEW]]
for day, dia, slot, pid, fmt, tit, sub, cap, notes in NEW:
    n = 3 if fmt == 'story' else 7
    for i in range(1, n + 1):
        sz = 'scale=720:1280' if fmt == 'story' else 'scale=864:1080'
        ff('-i', OUT / f'{pid}-{i}.png', '-vf', sz, '-q:v', 4, MM / f'S07-{pid}-{i}.jpg'); files[f'media/S07-{pid}-{i}.jpg'] = f'mesa/media/S07-{pid}-{i}.jpg'
    x = dict(id=pid, brand='SPORT DNA', fmt=fmt, day=day, dia=dia, slot=slot, title=tit, kind='tática', caption=cap,
             notes=('' if sub.startswith('ALT:') else f'No lugar do {sub}, que você reprovou na rodada 1. ') + 'Estilo Tática em 30 segundos. ' + notes, version=f'S07-{pid}-v1', v=1,
             media=[f'{pid}-{i}.png' for i in range(1, n + 1)], editable=ED + f'{pid}.html', duration=None,
             sticker='Sem adesivo: a enquete está desenhada na arte.' if fmt == 'story' else '', music='', frames=3 if fmt == 'story' else 0,
             previews=[f'S07-{pid}-{i}.jpg' for i in range(1, n + 1)], mudou=(f'Peça nova (16/12), alternativa ao {sub[4:]}: aprove um dos dois.' if sub.startswith('ALT:') else f'Peça nova (16/12) no lugar do {sub}.'), hash=h10(MM / f'S07-{pid}-1.jpg'))
    D['pieces'].append(x)
s = re.sub(RX, lambda m: m.group(1) + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + m.group(3), s, flags=re.S)
p.write_text(s); json.dump(files, open(H / 'files_org.json', 'w')); print(len(files), 'arquivos')

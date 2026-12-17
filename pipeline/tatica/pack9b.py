"""S09, rodada 2 (17/12): entra no pack e na Mesa os substitutos D-S74 (RUN, qui 07/01), D-S75 + D-C35 (RACKET, sex 08/01) e D-S76 (SURF, seg 11/01),
no lugar de D-S68, D-S69, D-C31 e D-S72 (reprovados sem comentário em 17/12). Pendentes até o Gui aprovar. Uso: python3 pack9b.py"""
import json, re, hashlib, shutil, subprocess, csv, io
from pathlib import Path
H = Path(__file__).resolve().parent; SC = H.parent; OUT = H / 'out'; MM = SC / 'mesa/media'; PK = SC / 'social/packs/S09'; SD = PK / 'sportdna'
RAW = 'https://raw.githubusercontent.com/gtorniero/beyondtheworkproject/social/packs/S09/sportdna/'
ED = 'https://github.com/gtorniero/beyondtheworkproject/blob/social/packs/S09/sportdna/editaveis/'
COLS = 'data,hora,marca,formato,peca,versao,onde,arquivos,links,audio,titulo,como,serie,observacao,quadro,anterior'.split(',')
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
def h10(f): return hashlib.md5(open(f, 'rb').read()).hexdigest()[:10]
DAYS = {17: ('qui 07/01', '07/01/2027 (qui)'), 18: ('sex 08/01', '08/01/2027 (sex)'), 21: ('seg 11/01', '11/01/2027 (seg)')}
RK = '\nSeu estilo de jogo muda a raquete ideal. Teste grátis no link da bio.\n#tenis #tenisamador #taticadetenis #passada #racketdna'
SC_ = '(story, sem legenda; postar os 3 quadros em sequência, no mesmo horário)'
P = [
 (17, 'D-S74', 'story', '12h', 'RUN', 'Enquete RUN: chegou a subida, você? · sequência de 3', 'run-dica-subida', 'D-S68', None,
  'A: segura o mesmo ritmo; B: segura o esforço (passada mais curta, ritmo cai um pouco). Resposta B, com o perfil da subida desenhado. Sem promessa de saúde. Quadro 3 chama o carrossel das 12h30 (D-C30, aprovado).'),
 (18, 'D-S75', 'story', '12h', 'RACKET', 'Enquete Tática: ele subiu na rede, você? · sequência de 3', 'tatica-enquete-passada', 'D-S69', None,
  'A: tenta passar na força; B: joga baixa, nos pés dele. Resposta B (o voleio sai pra cima e a segunda bola é a passada ou o lob). Quadro 3 chama o carrossel das 12h30 (D-C35).'),
 (18, 'D-C35', 'carrossel', '12h30', 'RACKET', 'Tática em 30 segundos · Ele subiu na rede: 4 saídas (guia salvável)', 'tatica-30s-passada', 'D-C31',
  'Ele subiu na rede: 4 saídas. 🎾\n1. Baixa nos pés: ele voleia pra cima e a próxima bola é sua.\n2. Cruzada curta, com ângulo.\n3. Lob, se ele colou na rede.\n4. Paralela, quando ele cobre a cruzada.\nErro comum: tentar passar na força, na altura da cintura dele.\n\nSalve pro próximo jogo. Você passa ou dá lob? 👇' + RK,
  'Guia salvável: baixa nos pés, cruzada curta, lob, paralela, erro comum (passar na força). Complementa o D-R36 (você sobe na rede) com o outro lado: ele subiu.'),
 (21, 'D-S76', 'story', '12h', 'SURF', 'Enquete SURF: no drop, você olha pra onde? · sequência de 3', 'surf-dica-olhar', 'D-S72', None,
  'A: pra base da onda; B: pra onde quer ir. Resposta B (o corpo vai pra onde o olhar vai). Sem prancha, sem volume; passou no filtro de duplo sentido. Quadro 3 chama o carrossel das 12h30 (D-C33, aprovado).'),
]
def main():
    p = SC / 'mesa/index.html'; html = p.read_text(); RX = r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
    D = json.loads(re.search(RX, html, re.S).group(2))
    ids = {x[1] for x in P}; D['pieces'] = [x for x in D['pieces'] if x['id'] not in ids]
    files = {}; agenda = []; status = []; leg = []
    for day, pid, fmt, slot, esp, tit, serie, sub, cap, notes in P:
        dia, data = DAYS[day]; ver = f'S09-{pid}-v1'
        pc = dict(id=pid, brand='SPORT DNA', fmt=fmt, day=day, dia=dia, slot=slot, title=tit, kind='tática' if esp == 'RACKET' else 'dica', serie=serie,
                  caption=cap or SC_, notes=f'No lugar do {sub}, reprovado em 17/12 (sem comentário): tema novo. ' + notes, version=ver, v=1, editable=ED + f'{pid}.html',
                  sticker='', music='', frames=0, mudou=f'Peça nova (17/12, noite) no lugar do {sub}.')
        if fmt == 'story':
            arq = [f'{pid}-{i}.png' for i in (1, 2, 3)]
            for i in (1, 2, 3):
                ff('-i', OUT / arq[i - 1], '-vf', 'scale=720:1280', '-q:v', 4, MM / f'S09-{pid}-{i}.jpg'); files[f'media/S09-{pid}-{i}.jpg'] = f'mesa/media/S09-{pid}-{i}.jpg'
                shutil.copy(OUT / arq[i - 1], SD / 'stories')
                agenda.append(dict(data=data, hora=slot, marca='SPORT DNA', formato='story', peca=f'{pid}.{i}', versao=f'S09-{pid}.{i}-v1', onde='Instagram · story (sequência)', arquivos=arq[i - 1],
                                   links=RAW + 'stories/' + arq[i - 1], audio='', titulo=tit, como='postar.py', serie=serie, observacao=f'sequência de 3, mesmo horário · substitui o {sub} (reprovado)', quadro=str(i), anterior=f'{pid}.{i - 1}' if i > 1 else ''))
                status.append(dict(peca=f'{pid}.{i}', versao=f'S09-{pid}.{i}-v1', marca='SPORT DNA', formato='story', dia=dia, hora=slot, liberado=False, status_mesa='pendente'))
                leg.append(f'S09-{pid}.{i}-v1 · {dia} · {slot} · STORY (quadro {i} de 3) · {tit}\nArquivos: {arq[i - 1]}\n\nNotas: {notes}\n\n' + '-' * 60 + '\n\n')
            pc.update(media=arq, previews=[f'S09-{pid}-{i}.jpg' for i in (1, 2, 3)], frames=3, duration=None, sticker='Sem adesivo: a enquete está desenhada na arte.', hash=h10(MM / f'S09-{pid}-1.jpg'))
        else:
            arq = [f'{pid}-{i}.png' for i in range(1, 8)]
            for i in range(1, 8):
                ff('-i', OUT / arq[i - 1], '-vf', 'scale=864:1080', '-q:v', 4, MM / f'S09-{pid}-{i}.jpg'); files[f'media/S09-{pid}-{i}.jpg'] = f'mesa/media/S09-{pid}-{i}.jpg'
                shutil.copy(OUT / arq[i - 1], SD / 'carrosseis')
            pc.update(media=arq, previews=[f'S09-{pid}-{i}.jpg' for i in range(1, 8)], duration=None, hash=h10(MM / f'S09-{pid}-1.jpg'))
            agenda.append(dict(data=data, hora=slot, marca='SPORT DNA', formato=fmt, peca=pid, versao=ver, onde=f'Instagram · {fmt}', arquivos=', '.join(arq),
                               links=' '.join(RAW + 'carrosseis/' + a for a in arq), audio='', titulo=tit, como='postar.py', serie=serie, observacao=f'substitui o {sub} (reprovado)', quadro='', anterior=''))
            status.append(dict(peca=pid, versao=ver, marca='SPORT DNA', formato=fmt, dia=dia, hora=slot, liberado=False, status_mesa='pendente'))
            leg.append(f'{ver} · {dia} · {slot} · {fmt.upper()} · {esp} · {tit}\nArquivos: {", ".join(arq)}\n\nLEGENDA\n{cap}\n\nNotas: {notes}\n\n' + '-' * 60 + '\n\n')
        shutil.copy(OUT / f'{pid}.html', SD / 'editaveis'); D['pieces'].append(pc)
    p.write_text(re.sub(RX, lambda m: m.group(1) + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + m.group(3), html, flags=re.S))
    # agenda: insere na ordem do dia/hora (depois das linhas do mesmo dia com hora menor ou igual)
    rows = list(csv.DictReader(open(PK / 'agenda.csv', encoding='utf-8')))
    rows = [r for r in rows if r['peca'].split('.')[0] not in ids]
    def key(r):
        d, h = r['data'][:10], r['hora']; return (d[6:10] + d[3:5] + d[:2], int(h.split('h')[0]) * 60 + int(h.split('h')[1] or 0), r['formato'] != 'story', r['peca'])
    rows = sorted(rows + agenda, key=key)
    b = io.StringIO(); w = csv.DictWriter(b, fieldnames=COLS, lineterminator='\n'); w.writeheader(); w.writerows(rows); (PK / 'agenda.csv').write_text(b.getvalue(), encoding='utf-8')
    s = json.load(open(PK / 'STATUS.json', encoding='utf-8')); s['pecas'] = [x for x in s['pecas'] if x['peca'].split('.')[0] not in ids] + status
    s['total'] = len(s['pecas']); s['liberadas'] = sum(1 for x in s['pecas'] if x['liberado'])
    (PK / 'STATUS.json').write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding='utf-8')
    L = (SD / 'LEGENDAS.txt').read_text(encoding='utf-8')
    if 'S09-D-S74.1-v1' not in L: (SD / 'LEGENDAS.txt').write_text(L.rstrip('\n') + '\n\n' + ''.join(leg), encoding='utf-8')
    (H / 'files9b.json').write_text(json.dumps(files))
    print(len(D['pieces']), 'peças na Mesa ·', len(s['pecas']), 'linhas no STATUS ·', len(rows), 'linhas na agenda ·', len(files), 'arquivos')
main()

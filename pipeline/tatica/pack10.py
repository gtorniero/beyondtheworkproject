"""Monta o S10 (SPORT DNA, qua 13/01 a ter 19/01/2027) já no formato que o postar.py lê:
agenda.csv e STATUS.json por quadro, LEGENDAS.txt, LEIA-ME.md, mídia e manifesto da Mesa. Tudo pendente até o Gui aprovar.
Uso: python3 pack9.py"""
import json, re, hashlib, shutil, subprocess, csv, io
from pathlib import Path
H = Path(__file__).resolve().parent; SC = H.parent; OUT = H / 'out'; MM = SC / 'mesa/media'; PK = SC / 'social/packs/S10'; SD = PK / 'sportdna'
RAW = 'https://raw.githubusercontent.com/gtorniero/beyondtheworkproject/social/packs/S10/sportdna/'
ED = 'https://github.com/gtorniero/beyondtheworkproject/blob/social/packs/S10/sportdna/editaveis/'
COLS = 'data,hora,marca,formato,peca,versao,onde,arquivos,links,audio,titulo,como,serie,observacao,quadro,anterior'.split(',')
AUD = 'Música de banco (Mixkit) já no vídeo, sem narração; entrada e saída suaves.'
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
def h10(f): return hashlib.md5(open(f, 'rb').read()).hexdigest()[:10]
DAYS = {23: ('qua 13/01', '13/01/2027 (qua)'), 24: ('qui 14/01', '14/01/2027 (qui)'), 25: ('sex 15/01', '15/01/2027 (sex)'), 26: ('sáb 16/01', '16/01/2027 (sáb)'),
        27: ('dom 17/01', '17/01/2027 (dom)'), 28: ('seg 18/01', '18/01/2027 (seg)'), 29: ('ter 19/01', '19/01/2027 (ter)')}
RK = '\nSeu estilo de jogo muda a raquete ideal. Teste grátis no link da bio.\n#tenis #tenisamador #taticadetenis #racketdna'
MUS = {'D-R39': 'trilha Mixkit do D-R35 (reprovado em 17/12, nunca foi ao ar)', 'D-R40': 'trilha Mixkit do D-R28 (reprovado, nunca foi ao ar)', 'D-R41': 'trilha Mixkit do D-R29 (reprovado, nunca foi ao ar)'}
P = [
 (23, 'D-S77', 'story', '12h', 'RACKET', 'Enquete Tática: bateu cruzado, volta pra onde? · sequência de 3', 'tatica-enquete-recuperacao', None,
  'A: pro meio exato; B: um passo antes do meio, do lado da cruzada. Resposta B (meio das duas bolas dele). Quadro 3 chama o reel das 19h45.'),
 (23, 'D-R39', 'reel', '19h45', 'RACKET', 'Tática em 30 segundos · Bateu cruzado. Volta pra onde?', 'tatica-30s-recuperacao',
  'Bateu cruzado. Volta pra onde? 🎾\nA bola: cruzada funda, ele vai bater do canto.\nErro comum: correr até o meio exato. A cruzada dele abre ângulo e te deixa esticado.\nO certo: pare um passo antes do meio, do lado da cruzada. Você fica no meio das duas bolas dele.\n\nE você: depois de bater, volta pra onde? Conta aqui 👇' + RK,
  'Gancho → a bola (sua cruzada) → erro comum (meio exato) → o certo (um passo antes do meio, bissetriz das bolas dele). Sem voz. Trilha: a do D-R35, que nunca foi ao ar (sem acesso ao Mixkit nesta sessão).'),
 (24, 'D-S78', 'story', '12h', 'RUN', 'Enquete RUN: o primeiro tiro, você faz? · sequência de 3', 'run-dica-tiros', None,
  'A: no máximo; B: forte, mas dá pra repetir. Resposta B com a escala de esforço (7 a 8 de 10). Sem promessa de saúde. Quadro 3 chama o carrossel das 12h30.'),
 (24, 'D-C36', 'carrossel', '12h30', 'RUN', 'Dica de corrida · Seu primeiro treino de tiros (guia salvável)', 'run-dica-tiros-guia',
  'Seu primeiro treino de tiros. 🏃\n1. Aquece: 8 a 10 minutos de trote leve.\n2. Tiros de 1 minuto, num esforço de uns 7 ou 8 de 10.\n3. 2 minutos leves entre um tiro e outro. Pra começar, 5 ou 6 tiros.\n4. Termine com 5 minutos devagar. Uns 30 minutos no total.\n\nSalve pro próximo treino e manda pra quem corre com você. Já faz treino de tiros? 👇\nO RUN DNA mostra o tênis certo pro seu jeito de correr. Link na bio.\n#corrida #corridaderua #treinodecorrida #intervalado #rundna',
  'Guia salvável com a linha do tempo do treino (minutos × esforço), um passo por quadro, erro comum (1º tiro no máximo). Tom de tendência ("costuma"), sem promessa de saúde ou de lesão. Não repete o aquecimento do D-C30.'),
 (25, 'D-S79', 'story', '12h', 'RACKET', 'Enquete Tática: esticado no backhand · sequência de 3', 'tatica-enquete-slice', None,
  'Bola funda no backhand, você esticado: A top spin forte, B slice baixo e fundo. Resposta B (ganha tempo pra voltar). Quadro 3 chama o carrossel das 12h30.'),
 (25, 'D-C37', 'carrossel', '12h30', 'RACKET', 'Tática em 30 segundos · Slice de backhand: 3 usos (guia salvável)', 'tatica-30s-slice',
  'Slice de backhand: 3 usos. 🎾\nDefesa: esticado, o slice sai mais lento e te dá tempo de voltar.\nSubindo: slice paralelo, quica baixo e complica a passada.\nRitmo: no meio de uma troca com top spin, um slice muda a altura e a velocidade.\nO bom slice passa baixo e vai fundo.\n\nSalve pro próximo jogo e manda pro seu parceiro de quadra. Usa slice ou só top spin? 👇' + RK.replace('#taticadetenis', '#taticadetenis #slice'),
  'Guia salvável: defesa, aproximação, ritmo, como é o bom slice, erro comum (slice alto e curto). Complementa o D-R36 (subir na rede) sem repetir.'),
 (26, 'D-S80', 'story', '12h', 'RACKET', 'Enquete Tática: ele deu uma deixadinha · sequência de 3', 'tatica-enquete-deixadinha', None,
  'A: bate forte na bola; B: depende de como chegou. Resposta B (baixo: curta e cruzada; bem: funda e paralela e fica na rede). Quadro 3 chama o reel das 19h45.'),
 (26, 'D-R40', 'reel', '19h45', 'RACKET', 'Tática em 30 segundos · Ele deu uma deixadinha?', 'tatica-30s-deixadinha',
  'Ele deu uma deixadinha? 🎾\nA corrida: saia na hora, direto pra bola. Ela quica duas vezes rápido.\nA resposta: chegou baixo, curta e cruzada. Chegou bem, funda e paralela, e fique na rede.\n\nE você: deixadinha te pega? Conta aqui 👇\nManda pro parceiro que vive dando curtinha.' + RK,
  'Gancho → corrida (sai na hora) → resposta (curta e cruzada ou funda e paralela). 2 cenas, 15 s, porque a trilha que sobrou (do D-R28, que nunca foi ao ar) tem 15 s. Sem voz.'),
 (27, 'D-S81', 'story', '12h', 'RACKET', 'Enquete Tática: saque + 1, pra onde a bola seguinte? · sequência de 3', 'tatica-enquete-saque-mais-1', None,
  'Saque aberto tirou ele da quadra: A de volta onde ele está, B no lado vazio. Resposta B. Quadro 3 chama o carrossel das 12h30.'),
 (27, 'D-C38', 'carrossel', '12h30', 'RACKET', 'Tática em 30 segundos · Saque + 1: a bola depois do saque (guia salvável)', 'tatica-30s-saque-mais-1',
  'Saque + 1: a bola depois do saque. 🎾\nSaque aberto: bata no lado vazio.\nSaque no T: costuma voltar pelo meio, mande fundo num canto.\nSaque no corpo: a devolução costuma vir curta, entre e ataque.\nAntes de sacar, planeje duas bolas, não uma.\n\nSalve pro próximo jogo e manda pra sua dupla. Já pensa na bola depois do saque? 👇' + RK.replace('#taticadetenis', '#taticadetenis #saque'),
  'Guia salvável: a bola seguinte para cada saque do D-C25 (aberto, T, corpo), o plano de duas bolas, erro comum (devolver a bola pra ele). Não repete o D-C25, que era sobre o saque em si.'),
 (28, 'D-S82', 'story', '12h', 'SURF', 'Enquete SURF: a corrente está te puxando pra fora · sequência de 3', 'surf-dica-corrente', None,
  'A: rema forte de volta pra areia; B: rema de lado, paralelo à praia. Resposta B. Segurança, sem prancha nem volume. Passou no filtro de duplo sentido. Quadro 3 chama o carrossel das 12h30.'),
 (28, 'D-C39', 'carrossel', '12h30', 'SURF', 'Dica de surf · Corrente de retorno: como sair (guia salvável)', 'surf-dica-corrente-guia',
  'Corrente de retorno: como sair. 🌊\n1. Reconheça: faixa com menos onda quebrando, água mais escura, espuma indo pra fora.\n2. Não reme contra ela: cansa rápido.\n3. Saia pela lateral, paralelo à praia, e volte pela área onde a onda quebra.\n4. Fique na prancha: ela flutua. Se cansar, levante o braço e peça ajuda.\nEm emergência, bombeiros: 193.\n\nSalve e manda pro grupo do surf. Já pegou uma corrente forte? 👇\nO SURF DNA calcula a prancha pro seu peso, o seu nível e o seu mar. Link na bio.\n#surf #surfista #surfdna #dicadesurf #segurancanomar',
  'Segurança no mar, no mesmo mar desenhado do S08/S09 (o canal = a corrente). Conselho padrão (não nadar contra, sair paralelo à praia, boiar e pedir ajuda; bombeiros 193). Passou no filtro de duplo sentido; sem "volume".'),
 (29, 'D-S83', 'story', '12h', 'RACKET', 'Enquete Tática: bola lenta no seu backhand · sequência de 3', 'tatica-enquete-invertido', None,
  'A: bate de backhand; B: contorna e bate de forehand. Resposta B, se der tempo (forehand invertido no backhand dele). Destro contra destro. Quadro 3 chama o reel das 19h45.'),
 (29, 'D-R41', 'reel', '19h45', 'RACKET', 'Tática em 30 segundos · Forehand invertido: bola no seu backhand?', 'tatica-30s-invertido',
  'Bola no seu backhand? 🎾\nQuando: bola lenta, no meio ou do lado do backhand. Dá tempo de contornar.\nPra onde: forehand invertido, cruzado no backhand dele. Depois, volte rápido pro meio.\n\nE você: contorna o backhand? Conta aqui 👇' + RK,
  'Gancho → quando (bola lenta no backhand) → pra onde (invertido no backhand dele, volta rápido). Destro contra destro. 2 cenas, 15 s (trilha do D-R29, que nunca foi ao ar). Sem voz.')
]

def main():
    p = SC / 'mesa/index.html'; html = p.read_text(); RX = r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
    D = json.loads(re.search(RX, html, re.S).group(2))
    ids = {x[1] for x in P}
    REM = [x for x in D['pieces'] if x['version'].split('-')[0] in ('S06', 'S07')]
    D['pieces'] = [x for x in D['pieces'] if x['id'] not in ids and x not in REM]
    rm = sorted({m for x in REM for m in (x.get('previews') or []) + [x.get(k) for k in ('poster', 'cover', 'cover45') if x.get(k)] + [y for y in (x.get('media') or []) if y.startswith('S0')]})
    for k, (d, _) in DAYS.items(): D['days'][str(k)] = f'S10 · {d} · SPORT DNA'
    D['titulo'] = 'SPORT DNA · S10 · 13–19/01'
    files = {}; agenda = []; status = []
    leg = ['SPORTDNA · PACK SEMANAL 09 (06/01/2027 a 12/01/2027) · Tática em 30 segundos\nReels: 1080×1920, 30 fps, H.264, música de banco (Mixkit) sem narração. Feed: 1080×1350. Stories: sequências de 3 quadros 1080×1920, sem adesivo (a enquete está desenhada).\n\n' + '-' * 60 + '\n\n']
    for d in ('stories', 'carrosseis', 'reels', 'editaveis'): (SD / d).mkdir(parents=True, exist_ok=True)
    for day, pid, fmt, slot, esp, tit, serie, cap, notes in P:
        dia, data = DAYS[day]; ver = f'S10-{pid}-v1'
        pc = dict(id=pid, brand='SPORT DNA', fmt=fmt, day=day, dia=dia, slot=slot, title=tit, kind='tática' if esp == 'RACKET' else 'dica', serie=serie,
                  caption=cap or '(story, sem legenda; postar os 3 quadros em sequência, no mesmo horário)', notes=notes, version=ver, v=1, editable=ED + f'{pid}.html',
                  sticker='', music='', frames=0, mudou='Peça nova do S10 (17/12), no molde aprovado do S08.')
        if fmt == 'story':
            arq = [f'{pid}-{i}.png' for i in (1, 2, 3)]
            for i in (1, 2, 3):
                ff('-i', OUT / arq[i - 1], '-vf', 'scale=720:1280', '-q:v', 4, MM / f'S10-{pid}-{i}.jpg'); files[f'media/S10-{pid}-{i}.jpg'] = f'mesa/media/S10-{pid}-{i}.jpg'
                shutil.copy(OUT / arq[i - 1], SD / 'stories')
                agenda.append(dict(data=data, hora=slot, marca='SPORT DNA', formato='story', peca=f'{pid}.{i}', versao=f'S10-{pid}.{i}-v1', onde='Instagram · story (sequência)', arquivos=arq[i - 1],
                                   links=RAW + 'stories/' + arq[i - 1], audio='', titulo=tit, como='postar.py', serie=serie, observacao='sequência de 3, mesmo horário', quadro=str(i), anterior=f'{pid}.{i - 1}' if i > 1 else ''))
                status.append(dict(peca=f'{pid}.{i}', versao=f'S10-{pid}.{i}-v1', marca='SPORT DNA', formato='story', dia=dia, hora=slot, liberado=False, status_mesa='pendente'))
                leg.append(f'S10-{pid}.{i}-v1 · {dia} · {slot} · STORY (quadro {i} de 3) · {tit}\nArquivos: {arq[i - 1]}\n\nNotas: {notes}\n\n' + '-' * 60 + '\n\n')
            pc.update(media=arq, previews=[f'S10-{pid}-{i}.jpg' for i in (1, 2, 3)], frames=3, duration=None, sticker='Sem adesivo: a enquete está desenhada na arte.', hash=h10(MM / f'S10-{pid}-1.jpg'))
        else:
            if fmt == 'carrossel':
                arq = [f'{pid}-{i}.png' for i in range(1, 8)]
                for i in range(1, 8):
                    ff('-i', OUT / arq[i - 1], '-vf', 'scale=864:1080', '-q:v', 4, MM / f'S10-{pid}-{i}.jpg'); files[f'media/S10-{pid}-{i}.jpg'] = f'mesa/media/S10-{pid}-{i}.jpg'
                    shutil.copy(OUT / arq[i - 1], SD / 'carrosseis')
                pc.update(media=arq, previews=[f'S10-{pid}-{i}.jpg' for i in range(1, 8)], duration=None, hash=h10(MM / f'S10-{pid}-1.jpg'))
                sub, audio = 'carrosseis/', ''
            else:
                arq = [f'{pid}.mp4', f'{pid}-capa.jpg', f'{pid}-capa45.jpg']
                dv = [float(x) for x in subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=duration', '-of', 'csv=p=0', str(OUT / arq[0])]).split()]
                assert len(dv) == 2 and abs(dv[0] - dv[1]) < .05, (pid, dv)
                ff('-i', OUT / arq[0], '-vf', 'scale=720:1280', '-c:v', 'libx264', '-crf', 23, '-preset', 'medium', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', MM / f'S10-{pid}.mp4')
                ff('-i', OUT / arq[1], '-vf', 'scale=720:1280', '-q:v', 4, MM / f'S10-{pid}-capa.jpg'); ff('-i', OUT / arq[2], '-vf', 'scale=720:900', '-q:v', 4, MM / f'S10-{pid}-capa45.jpg')
                for k in ('.mp4', '-capa.jpg', '-capa45.jpg'): files[f'media/S10-{pid}{k}'] = f'mesa/media/S10-{pid}{k}'
                for a in arq: shutil.copy(OUT / a, SD / 'reels')
                pc.update(media=[f'S10-{pid}.mp4'], poster=f'S10-{pid}-capa.jpg', cover=f'S10-{pid}-capa.jpg', cover45=f'S10-{pid}-capa45.jpg', duration=round(dv[0], 1),
                          music=f'{MUS[pid]}, sem voz, faixa que nunca foi ao ar', hash=h10(MM / f'S10-{pid}.mp4'))
                sub, audio = 'reels/', AUD
            agenda.append(dict(data=data, hora=slot, marca='SPORT DNA', formato=fmt, peca=pid, versao=ver, onde=f'Instagram · {fmt}', arquivos=', '.join(arq),
                               links=' '.join(RAW + sub + a for a in arq), audio=audio, titulo=tit, como='postar.py', serie=serie, observacao='', quadro='', anterior=''))
            status.append(dict(peca=pid, versao=ver, marca='SPORT DNA', formato=fmt, dia=dia, hora=slot, liberado=False, status_mesa='pendente'))
            leg.append(f'{ver} · {dia} · {slot} · {fmt.upper()} · {esp} · {tit}\nArquivos: {", ".join(arq)}\n' + (f'Áudio: {AUD}\n' if fmt == 'reel' else '')
                       + f'\nLEGENDA\n{cap}\n\nNotas: {notes}' + (f' Música: {MUS[pid]}.' if fmt == 'reel' else '') + '\n\n' + '-' * 60 + '\n\n')
        shutil.copy(OUT / f'{pid}.html', SD / 'editaveis')
        D['pieces'].append(pc)
    p.write_text(re.sub(RX, lambda m: m.group(1) + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + m.group(3), html, flags=re.S))
    b = io.StringIO(); w = csv.DictWriter(b, fieldnames=COLS, lineterminator='\n'); w.writeheader(); w.writerows(agenda); (PK / 'agenda.csv').write_text(b.getvalue(), encoding='utf-8')
    (PK / 'STATUS.json').write_text(json.dumps(dict(pack='S10', liberadas=0, total=len(status), pecas=status), ensure_ascii=False, indent=1), encoding='utf-8')
    (SD / 'LEGENDAS.txt').write_text(''.join(leg), encoding='utf-8')
    (PK / 'LEIA-ME.md').write_text('''# Pack S10 · SPORT DNA · qua 13/01 a ter 19/01/2027

Continua o S08/S09 no mesmo molde ("Tática em 30 segundos" + dicas de SURF e RUN), 70% RACKET / 15% SURF / 15% RUN.
RUN na quinta e SURF na segunda (não seguidos); sábado e domingo são RACKET. Feed: reel, carrossel, carrossel, reel, carrossel, carrossel, reel (como o S09).

| Dia | 12h (story, 3 quadros) | Feed |
|---|---|---|
| qua 13/01 | D-S77 RACKET enquete: bateu cruzado, volta pra onde? | 19h45 D-R39 reel "Bateu cruzado. Volta pra onde?" |
| qui 14/01 | D-S78 RUN enquete: o primeiro tiro | 12h30 D-C36 carrossel RUN "Seu primeiro treino de tiros" |
| sex 15/01 | D-S79 RACKET enquete: esticado no backhand | 12h30 D-C37 carrossel "Slice de backhand: 3 usos" |
| sáb 16/01 | D-S80 RACKET enquete: ele deu uma deixadinha | 19h45 D-R40 reel "Ele deu uma deixadinha?" |
| dom 17/01 | D-S81 RACKET enquete: saque + 1 | 12h30 D-C38 carrossel "Saque + 1: a bola depois do saque" |
| seg 18/01 | D-S82 SURF enquete: a corrente te puxando | 12h30 D-C39 carrossel SURF "Corrente de retorno: como sair" |
| ter 19/01 | D-S83 RACKET enquete: bola lenta no backhand | 19h45 D-R41 reel "Forehand invertido" |

Total: 10 RACKET, 2 RUN, 2 SURF. Sem preço, sem DM, sem voz, sem pessoa gerada. Stories terminam com "A resposta está no próximo story →".
Música: esta sessão não alcança o Mixkit; os reels usam as trilhas dos reels reprovados que nunca foram ao ar (D-R35, D-R28, D-R29). D-R40 e D-R41 têm 15 s e 2 cenas por isso.
Tudo `liberado: false` até o Gui aprovar na Mesa. Gerado em 31/12 pela rotina diária (regra de backlog): `pipeline/tatica/` (s10.py, kit.py, court.py, pack10.py).
''', encoding='utf-8')
    (H / 'files10.json').write_text(json.dumps(files)); (H / 'rm10.json').write_text(json.dumps(rm))
    print(len(D['pieces']), 'peças na Mesa ·', len(status), 'linhas no STATUS do S10 ·', len(files), 'arquivos')

main()

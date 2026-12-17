"""Monta o S09 (SPORT DNA, qua 06/01 a ter 12/01/2027) já no formato que o postar.py lê:
agenda.csv e STATUS.json por quadro, LEGENDAS.txt, LEIA-ME.md, mídia e manifesto da Mesa. Tudo pendente até o Gui aprovar.
Uso: python3 pack9.py"""
import json, re, hashlib, shutil, subprocess, csv, io
from pathlib import Path
H = Path(__file__).resolve().parent; SC = H.parent; OUT = H / 'out'; MM = SC / 'mesa/media'; PK = SC / 'social/packs/S09'; SD = PK / 'sportdna'
RAW = 'https://raw.githubusercontent.com/gtorniero/beyondtheworkproject/social/packs/S09/sportdna/'
ED = 'https://github.com/gtorniero/beyondtheworkproject/blob/social/packs/S09/sportdna/editaveis/'
COLS = 'data,hora,marca,formato,peca,versao,onde,arquivos,links,audio,titulo,como,serie,observacao,quadro,anterior'.split(',')
AUD = 'Música de banco (Mixkit) já no vídeo, sem narração; entrada e saída suaves.'
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
def h10(f): return hashlib.md5(open(f, 'rb').read()).hexdigest()[:10]
DAYS = {16: ('qua 06/01', '06/01/2027 (qua)'), 17: ('qui 07/01', '07/01/2027 (qui)'), 18: ('sex 08/01', '08/01/2027 (sex)'), 19: ('sáb 09/01', '09/01/2027 (sáb)'),
        20: ('dom 10/01', '10/01/2027 (dom)'), 21: ('seg 11/01', '11/01/2027 (seg)'), 22: ('ter 12/01', '12/01/2027 (ter)')}
RK = '\nSeu estilo de jogo muda a raquete ideal. Teste grátis no link da bio.\n#tenis #tenisamador #taticadetenis #racketdna'
MUS = {'D-R36': 'Mixkit "Sports Highlights" (Ahjay Stelino)', 'D-R37': 'Mixkit "Rising Forest" (Diego Nava)', 'D-R38': 'Mixkit "K.O." (Michael Ramir C.)'}
P = [
 (16, 'D-S67', 'story', '12h', 'RACKET', 'Enquete Tática: subindo na rede, bate pra onde? · sequência de 3', 'tatica-enquete-aproximacao', None,
  'Bola curta dele, você sobe: A cruzada com ângulo, B paralela e funda. Resposta B (sobe atrás da bola e fecha o lado). Quadro 3 chama o reel das 19h45.'),
 (16, 'D-R36', 'reel', '19h45', 'RACKET', 'Tática em 30 segundos · Vai subir na rede?', 'tatica-30s-aproximacao',
  'Vai subir na rede? 🎾\nA bola certa: a curta dele. Você já está dentro da quadra.\nA direção: paralela e funda, e siga a bola. Você fecha o lado por onde ela foi.\nErro comum: parar no meio do caminho. Entre o fundo e a linha de saque, a bola cai no seu pé.\n\nE você: sobe ou fica no fundo? Conta aqui 👇' + RK,
  'Gancho → bola certa (curta dele, você entra na quadra) → direção (paralela e funda, segue a bola) → erro comum (parar no meio). Sem voz; música inédita nos reels.'),
 (17, 'D-S68', 'story', '12h', 'RUN', 'Enquete RUN: antes de correr, você? · sequência de 3', 'run-dica-aquecimento', None,
  'A: alonga parado e sai forte; B: começa trotando leve. Resposta B com a linha do tempo do aquecimento desenhada. Sem promessa de saúde ou de lesão. Quadro 3 chama o carrossel das 12h30.'),
 (17, 'D-C30', 'carrossel', '12h30', 'RUN', 'Dica de corrida · Aqueça antes de acelerar (guia salvável)', 'run-dica-aquecimento-guia',
  'Aqueça antes de acelerar. 🏃\n1. Trote leve: 5 a 10 minutos num ritmo de conversa.\n2. Movimentos soltos: elevação de joelho, chute pra trás, passada lateral.\n3. Acelerações curtas: 3 ou 4 de uns 20 segundos, antes de treino forte ou prova.\n4. Aí começa o treino.\n\nSalve pro próximo treino. Você aquece ou já sai correndo? 👇\nO RUN DNA mostra o tênis certo pro seu jeito de correr. Link na bio.\n#corrida #corridaderua #treinodecorrida #aquecimento #rundna',
  'Guia salvável com a linha do tempo do aquecimento (minutos × esforço), um passo por quadro, erro comum (sair forte com o corpo frio). Tom de tendência ("costuma"), sem promessa de lesão.'),
 (18, 'D-S69', 'story', '12h', 'RACKET', 'Enquete Tática: o 2º saque · sequência de 3', 'tatica-enquete-2saque', None,
  'Errou o 1º saque na rede: A bate forte do mesmo jeito, B efeito mirando o lugar. Resposta B (trajetória mais alta + no corpo). Quadro 3 chama o carrossel das 12h30.'),
 (18, 'D-C31', 'carrossel', '12h30', 'RACKET', 'Tática em 30 segundos · 2º saque sem dupla falta (guia salvável)', 'tatica-30s-2saque',
  '2º saque sem dupla falta. 🎾\nAltura: mire mais alto sobre a rede. Muita dupla falta para ali.\nEfeito: com efeito a bola sobe e cai dentro da área de saque.\nLugar: no corpo ou no backhand. Sem velocidade, o lugar faz o trabalho.\nE a mesma rotina nos dois saques.\n\nSalve pro próximo jogo. Quantas duplas faltas no último jogo? 👇' + RK.replace('#taticadetenis', '#taticadetenis #saque'),
  'Guia salvável: altura, efeito, lugar, rotina, erro comum (só colocar a bola em jogo vira ataque dele). Complementa o D-C25 (os 3 saques) sem repetir.'),
 (19, 'D-S70', 'story', '12h', 'RACKET', 'Enquete Tática: bola alta no backhand · sequência de 3', 'tatica-enquete-bola-alta', None,
  'A: bate forte na altura do ombro; B: devolve alta e cruzada. Resposta B. Quadro 3 chama o reel das 19h45.'),
 (19, 'D-R37', 'reel', '19h45', 'RACKET', 'Tática em 30 segundos · Bola alta no backhand?', 'tatica-30s-bola-alta',
  'Bola alta no backhand? 🎾\nCom spin e alta, ela quica acima do seu ombro, onde é difícil bater forte.\nOpção 1: recue um passo e deixe a bola descer até a cintura.\nOpção 2: devolva alta, cruzada e funda. Agora quem lida com a bola difícil é ele.\n\nE você: bola alta te incomoda? Conta aqui 👇' + RK,
  'Gancho → o que ele quer (tirar você da zona boa) → opção 1 (passo atrás) → opção 2 (alta e cruzada). Sem voz; música inédita nos reels.'),
 (20, 'D-S71', 'story', '12h', 'RACKET', 'Enquete: você sabe quanto pesa a sua raquete? (ponte equipamento) · sequência de 3', 'ponte-equipamento-peso', None,
  'Pilar B (ponte com o equipamento), sem desenho de raquete e sem preço: peso, equilíbrio e padrão de cordas mudam como a raquete joga. Quadro 3: "o que a sua raquete traz pro seu jogo" (o mesmo ângulo do ad RK-47).'),
 (20, 'D-C32', 'carrossel', '12h30', 'RACKET', 'Tática em 30 segundos · Tie-break: 4 regras (guia salvável)', 'tatica-30s-tiebreak',
  'Tie-break: 4 regras pra jogar melhor. 🎾\n1. Menos força, mais primeiro saque dentro.\n2. Na dúvida, fundo e no meio.\n3. Mire um metro pra dentro: deixe ele ter que acertar.\n4. Esqueça o placar: um ponto de cada vez, com a mesma rotina.\n\nSalve pro próximo jogo. Como você se sai nos tie-breaks? 👇' + RK.replace('#taticadetenis', '#taticadetenis #tiebreak'),
  'Guia salvável: saque dentro, fundo e no meio, margem, ponto a ponto, erro comum (mudar o jogo todo). Mesmo tom de tendência do S08.'),
 (21, 'D-S72', 'story', '12h', 'SURF', 'Enquete SURF: o mar subiu acima do seu nível · sequência de 3', 'surf-dica-nivel-do-mar', None,
  'A: entra mesmo assim; B: espera ou procura um pico mais calmo. Resposta B. Sem falar de prancha nem de volume. Passou no filtro de duplo sentido. Quadro 3 chama o carrossel das 12h30.'),
 (21, 'D-C33', 'carrossel', '12h30', 'SURF', 'Dica de surf · Como passar a arrebentação: 5 dicas', 'surf-dica-arrebentacao',
  'Como passar a arrebentação. 🌊\n1. Espere o intervalo da série pra remar.\n2. Use o canal, onde a onda não quebra.\n3. Chegou a espuma? Reme mais forte em vez de parar.\n4. Passe por baixo da onda: pato com prancha curta, tartaruga com longboard.\n5. Na espuma, segure a prancha.\n\nSalve e manda pro grupo do surf. Pato ou tartaruga? 👇\nO SURF DNA calcula a prancha pro seu peso, o seu nível e o seu mar. Link na bio.\n#surf #surfista #surfdna #dicadesurf',
  'Um diagrama por dica no mesmo mar desenhado do S08. Passou no filtro de duplo sentido (troquei "bico" por "ponta" e tirei "quem vem atrás"). Sem "volume" e sem litragem.'),
 (22, 'D-S73', 'story', '12h', 'RACKET', 'Enquete Tática: contra canhoto · sequência de 3', 'tatica-enquete-canhoto', None,
  'A: joga igual; B: ajusta dois detalhes. Resposta B: um passo pro lado do backhand na devolução (o saque dele abre pra fora). Quadro 3 chama o reel das 19h45.'),
 (22, 'D-R38', 'reel', '19h45', 'RACKET', 'Tática em 30 segundos · Jogo contra canhoto?', 'tatica-30s-canhoto',
  'Jogo contra canhoto? 🎾\nO saque dele, do lado da vantagem, foge pra fora, no seu backhand.\nNa devolução: comece um passo mais perto da lateral.\nNo rali: a sua cruzada de forehand cai no backhand dele. E a dele vem no seu backhand.\n\nE você: canhoto te complica? Conta aqui 👇' + RK,
  'Gancho → saque dele (abre no seu backhand) → devolução (um passo pro lado) → rali (cruzada de forehand no backhand dele). Geometria conferida pra destro contra canhoto. Sem voz; música inédita nos reels.'),
]

def main():
    p = SC / 'mesa/index.html'; html = p.read_text(); RX = r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
    D = json.loads(re.search(RX, html, re.S).group(2))
    ids = {x[1] for x in P}
    D['pieces'] = [x for x in D['pieces'] if x['id'] not in ids]
    for k, (d, _) in DAYS.items(): D['days'][str(k)] = f'S09 · {d} · SPORT DNA'
    D['titulo'] = 'SPORT DNA · S09 · 06–12/01 (mais pendências do S07/S08)'
    files = {}; agenda = []; status = []
    leg = ['SPORTDNA · PACK SEMANAL 09 (06/01/2027 a 12/01/2027) · Tática em 30 segundos\nReels: 1080×1920, 30 fps, H.264, música de banco (Mixkit) sem narração. Feed: 1080×1350. Stories: sequências de 3 quadros 1080×1920, sem adesivo (a enquete está desenhada).\n\n' + '-' * 60 + '\n\n']
    for d in ('stories', 'carrosseis', 'reels', 'editaveis'): (SD / d).mkdir(parents=True, exist_ok=True)
    for day, pid, fmt, slot, esp, tit, serie, cap, notes in P:
        dia, data = DAYS[day]; ver = f'S09-{pid}-v1'
        pc = dict(id=pid, brand='SPORT DNA', fmt=fmt, day=day, dia=dia, slot=slot, title=tit, kind='tática' if esp == 'RACKET' else 'dica', serie=serie,
                  caption=cap or '(story, sem legenda; postar os 3 quadros em sequência, no mesmo horário)', notes=notes, version=ver, v=1, editable=ED + f'{pid}.html',
                  sticker='', music='', frames=0, mudou='Peça nova do S09 (17/12), no molde aprovado do S08.')
        if fmt == 'story':
            arq = [f'{pid}-{i}.png' for i in (1, 2, 3)]
            for i in (1, 2, 3):
                ff('-i', OUT / arq[i - 1], '-vf', 'scale=720:1280', '-q:v', 4, MM / f'S09-{pid}-{i}.jpg'); files[f'media/S09-{pid}-{i}.jpg'] = f'mesa/media/S09-{pid}-{i}.jpg'
                shutil.copy(OUT / arq[i - 1], SD / 'stories')
                agenda.append(dict(data=data, hora=slot, marca='SPORT DNA', formato='story', peca=f'{pid}.{i}', versao=f'S09-{pid}.{i}-v1', onde='Instagram · story (sequência)', arquivos=arq[i - 1],
                                   links=RAW + 'stories/' + arq[i - 1], audio='', titulo=tit, como='postar.py', serie=serie, observacao='sequência de 3, mesmo horário', quadro=str(i), anterior=f'{pid}.{i - 1}' if i > 1 else ''))
                status.append(dict(peca=f'{pid}.{i}', versao=f'S09-{pid}.{i}-v1', marca='SPORT DNA', formato='story', dia=dia, hora=slot, liberado=False, status_mesa='pendente'))
                leg.append(f'S09-{pid}.{i}-v1 · {dia} · {slot} · STORY (quadro {i} de 3) · {tit}\nArquivos: {arq[i - 1]}\n\nNotas: {notes}\n\n' + '-' * 60 + '\n\n')
            pc.update(media=arq, previews=[f'S09-{pid}-{i}.jpg' for i in (1, 2, 3)], frames=3, duration=None, sticker='Sem adesivo: a enquete está desenhada na arte.', hash=h10(MM / f'S09-{pid}-1.jpg'))
        else:
            if fmt == 'carrossel':
                arq = [f'{pid}-{i}.png' for i in range(1, 8)]
                for i in range(1, 8):
                    ff('-i', OUT / arq[i - 1], '-vf', 'scale=864:1080', '-q:v', 4, MM / f'S09-{pid}-{i}.jpg'); files[f'media/S09-{pid}-{i}.jpg'] = f'mesa/media/S09-{pid}-{i}.jpg'
                    shutil.copy(OUT / arq[i - 1], SD / 'carrosseis')
                pc.update(media=arq, previews=[f'S09-{pid}-{i}.jpg' for i in range(1, 8)], duration=None, hash=h10(MM / f'S09-{pid}-1.jpg'))
                sub, audio = 'carrosseis/', ''
            else:
                arq = [f'{pid}.mp4', f'{pid}-capa.jpg', f'{pid}-capa45.jpg']
                dv = [float(x) for x in subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'stream=duration', '-of', 'csv=p=0', str(OUT / arq[0])]).split()]
                assert len(dv) == 2 and abs(dv[0] - dv[1]) < .05, (pid, dv)
                ff('-i', OUT / arq[0], '-vf', 'scale=720:1280', '-c:v', 'libx264', '-crf', 23, '-preset', 'medium', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', MM / f'S09-{pid}.mp4')
                ff('-i', OUT / arq[1], '-vf', 'scale=720:1280', '-q:v', 4, MM / f'S09-{pid}-capa.jpg'); ff('-i', OUT / arq[2], '-vf', 'scale=720:900', '-q:v', 4, MM / f'S09-{pid}-capa45.jpg')
                for k in ('.mp4', '-capa.jpg', '-capa45.jpg'): files[f'media/S09-{pid}{k}'] = f'mesa/media/S09-{pid}{k}'
                for a in arq: shutil.copy(OUT / a, SD / 'reels')
                pc.update(media=[f'S09-{pid}.mp4'], poster=f'S09-{pid}-capa.jpg', cover=f'S09-{pid}-capa.jpg', cover45=f'S09-{pid}-capa45.jpg', duration=round(dv[0], 1),
                          music=f'{MUS[pid]}, sem voz, faixa ainda não usada', hash=h10(MM / f'S09-{pid}.mp4'))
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
    (PK / 'STATUS.json').write_text(json.dumps(dict(pack='S09', liberadas=0, total=len(status), pecas=status), ensure_ascii=False, indent=1), encoding='utf-8')
    (SD / 'LEGENDAS.txt').write_text(''.join(leg), encoding='utf-8')
    (PK / 'LEIA-ME.md').write_text('''# Pack S09 · SPORT DNA · qua 06/01 a ter 12/01/2027

Continua o S08 no mesmo molde ("Tática em 30 segundos" + dicas de SURF e RUN), 70% RACKET / 15% SURF / 15% RUN.
SURF e RUN em dias não seguidos; sábado e domingo são RACKET. As táticas alternam reel e carrossel; cada reel tem uma faixa Mixkit que ainda não foi usada.

| Dia | 12h (story, 3 quadros) | Feed |
|---|---|---|
| qua 06/01 | D-S67 RACKET enquete: subindo na rede, bate pra onde? | 19h45 D-R36 reel "Vai subir na rede?" |
| qui 07/01 | D-S68 RUN enquete: antes de correr | 12h30 D-C30 carrossel RUN "Aqueça antes de acelerar" |
| sex 08/01 | D-S69 RACKET enquete: o 2º saque | 12h30 D-C31 carrossel "2º saque sem dupla falta" |
| sáb 09/01 | D-S70 RACKET enquete: bola alta no backhand | 19h45 D-R37 reel "Bola alta no backhand?" |
| dom 10/01 | D-S71 RACKET ponte equipamento (peso, equilíbrio, cordas) | 12h30 D-C32 carrossel "Tie-break: 4 regras" |
| seg 11/01 | D-S72 SURF enquete: o mar subiu acima do seu nível | 12h30 D-C33 carrossel SURF "Como passar a arrebentação" |
| ter 12/01 | D-S73 RACKET enquete: contra canhoto | 19h45 D-R38 reel "Jogo contra canhoto?" |

Total: 10 RACKET, 2 RUN, 2 SURF. Sem preço, sem DM, sem voz, sem pessoa gerada. Stories terminam com "A resposta está no próximo story →".
Tudo `liberado: false` até o Gui aprovar na Mesa. Gerado por `pipeline/tatica/` (s09.py, kit.py, court.py, pack9.py).
''', encoding='utf-8')
    (H / 'files9.json').write_text(json.dumps(files))
    print(len(D['pieces']), 'peças na Mesa ·', len(status), 'linhas no STATUS do S09 ·', len(files), 'arquivos')

main()

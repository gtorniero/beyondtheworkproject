"""Monta o S08 (SPORT DNA, 30/12–05/01): mídia da Mesa, manifesto da Mesa, pasta do pack no repo (agenda.csv, STATUS.json, LEGENDAS.txt).
Uso: python3 pack.py"""
import json, re, hashlib, shutil, subprocess, csv, io
from pathlib import Path
H = Path(__file__).resolve().parent; SC = H.parent; OUT = H / 'out'; MM = SC / 'mesa/media'; PK = SC / 'social/packs/S08'
SD = PK / 'sportdna'
RAW = 'https://raw.githubusercontent.com/gtorniero/beyondtheworkproject/social/packs/S08/sportdna/'
ED = 'https://github.com/gtorniero/beyondtheworkproject/blob/social/packs/S08/sportdna/editaveis/'
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
DAYS = {9: ('qua 30/12', '30/12/2026 (qua)'), 10: ('qui 31/12', '31/12/2026 (qui)'), 11: ('sex 01/01', '01/01/2027 (sex)'),
        12: ('sáb 02/01', '02/01/2027 (sáb)'), 13: ('dom 03/01', '03/01/2027 (dom)'), 14: ('seg 04/01', '04/01/2027 (seg)'), 15: ('ter 05/01', '05/01/2027 (ter)')}
RK = '\nSeu estilo de jogo muda a raquete ideal. Teste grátis no link da bio.\n#tenis #tenisamador #taticadetenis #racketdna'
STORY_CAP = '(story, sem legenda; postar os 3 quadros em sequência, no mesmo horário)'
P = [
 # dia, id, fmt, slot, esporte, título, série, legenda, notas
 (9, 'D-S53', 'story', '12h', 'RACKET', 'Enquete Tática: o próximo saque (T2) · sequência de 3', 'tatica-enquete-t2', STORY_CAP,
  'Quadro 1: cenário na quadra + enquete A/B desenhada (A: aberto de novo, B: no T ou no corpo). Quadro 2: resposta + regra (variar o lugar). Quadro 3: ponte pro carrossel do dia e pro teste.'),
 (9, 'D-C25', 'carrossel', '12h30', 'RACKET', 'Os 3 saques e quando usar cada um (guia salvável)', 'guia-salvavel-saques',
  'Os 3 saques e quando usar cada um. 🎾\nNo T: passa pela parte mais baixa da rede e tira o ângulo da devolução.\nNo corpo: vem em cima de quem devolve e tira o espaço pra armar o golpe.\nAberto: puxa ele pra fora e abre a quadra pra sua próxima bola. No 2º saque, segurança antes de velocidade.\n\nSalve pro próximo jogo. Qual é o seu saque de confiança? 👇' + RK.replace('#taticadetenis', '#taticadetenis #saque'),
  'Guia salvável, um diagrama por quadro: T, corpo, aberto, quando variar, 2º saque, fecho. Regras em tom de tendência (sem "2 devoluções seguidas", ajuste da conferência técnica).'),
 (10, 'D-S54', 'story', '12h', 'RACKET', 'Enquete Tática: contra quem joga melhor (T3) · sequência de 3', 'tatica-enquete-t3', STORY_CAP,
  'A: ganhar o ponto rápido; B: fazer ele jogar mais uma bola. Resposta B: tirar o ritmo (altura, velocidade, fundo e no meio). Quadro 3 chama o reel das 19h45.'),
 (10, 'D-R31', 'reel', '19h45', 'RACKET', 'Tática em 30 segundos (T3) · Ele joga melhor que você?', 'tatica-30s-t3',
  'Ele joga melhor que você? 🎾\nQuem joga melhor costuma gostar de ritmo: bola rápida e reta, na altura certa.\nTire o ritmo dele: varie altura e velocidade e jogue fundo, no meio.\nErro comum: arriscar a linha cedo demais. Faça ele jogar mais uma bola.\n\nE você: arrisca ou espera a bola? Conta aqui 👇' + RK,
  'Molde aprovado do D-R30: gancho → o que ele quer (ritmo) → o que fazer (tirar o ritmo, fundo e no meio) → erro comum (arriscar a linha cedo) → pergunta + ponte. Sem voz; música Mixkit. 18,3 s.'),
 (11, 'D-S55', 'story', '12h', 'RUN', 'Enquete RUN: primeira corrida do ano, qual ritmo? · sequência de 3', 'run-dica-ritmo', STORY_CAP,
  'Escala de esforço de 1 a 10 desenhada. A: forte; B: leve, dá pra conversar. Resposta B com o teste da conversa. Sem promessa de saúde ou de lesão. Quadro 3 chama o reel das 19h45 + ponte RUN DNA.'),
 (11, 'D-R32', 'reel', '19h45', 'RUN', 'Dica de corrida · Primeira corrida do ano? Como dividir a semana', 'run-dica-semana',
  'Primeira corrida do ano? 🏃\nComece leve: se dá pra falar frases inteiras correndo, o ritmo é leve.\nMuitos planos usam a regra 80/20: perto de 80% do tempo leve e o resto forte.\nErro comum: todo treino no limite. Falta descanso pro corpo assimilar.\n\nE você: qual é o plano pra 2027? Conta aqui 👇\nO RUN DNA mostra o tênis certo pro seu jeito de correr. Link na bio.\n#corrida #corridaderua #treinodecorrida #anonovo #rundna',
  'Escala de esforço (ponteiro desce de 8 pra 3), semana com 3 leves + 1 forte, e o erro comum (4 treinos fortes). "80/20" dito como regra usada por muitos planos, não como número da marca. Sem promessa de lesão. 18,2 s, Mixkit.'),
 (12, 'D-S56', 'story', '12h', 'RACKET', 'Enquete Tática: cruzada ou paralela (T5) · sequência de 3', 'tatica-enquete-t5', STORY_CAP,
  'Veio cruzada rápida e funda: A cruzada, B paralela. Resposta A (mudar a direção de bola rápida é onde mais se erra). Quadro 3 chama o carrossel D-C24 do dia.'),
 (12, 'D-C24', 'carrossel', '12h30', 'RACKET', 'Tática em 30 segundos (T5) · Cruzada ou paralela? Guia salvável', 'tatica-30s-t5', None, None),
 (13, 'D-S57', 'story', '12h', 'RACKET', 'Enquete: você joga no fundo ou na rede? (ponte equipamento) · sequência de 3', 'ponte-equipamento-estilo', STORY_CAP,
  'Pilar B (ponte com o equipamento), em tom de tendência e sem desenho de raquete: no fundo pesa estabilidade e controle; na rede, equilíbrio mais perto do cabo vira mais rápido no voleio. Quadro 3: "183 raquetes medidas" (número da base do RACKET DNA, o mesmo dos ads).'),
 (13, 'D-R33', 'reel', '19h45', 'RACKET', 'Tática em 30 segundos (T4) · Ele joga menos que você?', 'tatica-30s-t4',
  'Ele joga menos que você? 🎾\nErro comum: querer ganhar com uma bola só. É assim que jogo ganho vira perdido.\nJogue os seus padrões: pressione cedo, mova ele de um lado pro outro e termine quando a quadra abrir.\nMire dentro da quadra, com um metro de margem das linhas. Ele é quem vai ter que acertar várias seguidas.\n\nE você: já perdeu jogo ganho? Conta aqui 👇' + RK,
  'Erro comum primeiro (vencedor demais: fora e na rede) → padrões (1 cruzada, 2 paralela, 3 termina na quadra aberta) → dica de margem. 18,5 s, Mixkit.'),
 (14, 'D-S58', 'story', '12h', 'RACKET', 'Enquete Tática: sua bola saiu curta, e agora? (T1) · sequência de 3', 'tatica-enquete-t1', STORY_CAP,
  'A: subo na rede; B: fico no fundo. Resposta B (bola curta sua dá tempo e ângulo pra passada ou lob). Quadro 3 chama o reel D-R30 das 19h45.'),
 (14, 'D-R30', 'reel', '19h45', 'RACKET', 'Tática em 30 segundos (T1) · Subo na rede agora?', 'tatica-30s-t1', None, None),
 (15, 'D-S59', 'story', '12h', 'SURF', 'Enquete SURF: chegou na praia, e agora? · sequência de 3', 'surf-dica-ler-o-mar', STORY_CAP,
  'Vista de cima do pico (onda, canal, areia). A: entra direto; B: olha o mar uns minutos. Resposta B: onde quebra, de quanto em quanto tempo vem a série e por onde se volta. Sem falar de prancha nem de volume.'),
 (15, 'D-C26', 'carrossel', '12h30', 'SURF', 'Dica de surf · Quem tem a vez na onda? 5 regras do pico', 'surf-dica-prioridade',
  'Quem tem a vez na onda? 🌊\n1. A vez é de quem está mais perto do pico. 2. Não rabeie: se alguém já está na onda, ela é dele.\n3. Não fure a fila pra ganhar a vez. 4. Volte pelo canal, onde a onda não quebra.\n5. Na série, segure a prancha: solta, ela pode machucar outro surfista.\n\nSalve e manda pro grupo do surf. Qual regra mais falta no seu pico? 👇\nO SURF DNA calcula a prancha pro seu peso, o seu nível e o seu mar. Link na bio.\n#surf #surfista #surfdna #regrasdosurf',
  'Etiqueta do pico, um diagrama por regra: preferência, rabeada, furar a fila, canal, segurar a prancha. Passou no filtro de duplo sentido (troquei "remar por dentro" e "quem está atrás"). Sem "volume".'),
]
FRAMES = {'carrossel': {'D-C25': 7, 'D-C26': 7, 'D-C24': 7}}

def h10(f): return hashlib.md5(open(f, 'rb').read()).hexdigest()[:10]

def main():
    live = SC / 'mesa/index.html'; html = live.read_text()
    m = re.search(r'(<script id="manifest" type="application/json">)(.*?)(</script>)', html, re.S)
    D = json.loads(m.group(2))
    old = {x['id']: x for x in D['pieces'] if x['id'] in ('D-R30', 'D-C24')}
    D['pieces'] = [x for x in D['pieces'] if x.get('day') not in DAYS and x['id'] not in ('D-R30', 'D-C24')]
    D['days'].pop('9', None)
    for k, (d, _) in DAYS.items(): D['days'][str(k)] = f'S08 · {d} · SPORT DNA'
    D['titulo'] = 'PACK SEMANAL 07 · 22–29/12 + S08 SPORT DNA · 30/12–05/01'
    files = {}; agenda = []; status = []; leg = []
    for d in ('stories', 'carrosseis', 'reels', 'editaveis'): (SD / d).mkdir(parents=True, exist_ok=True)
    for day, pid, fmt, slot, esp, tit, serie, cap, notes in P:
        dia, data = DAYS[day]
        if pid in old:
            pc = dict(old[pid]); pc.update(day=day, dia=dia, slot=slot, serie=serie)
            if pid == 'D-R30':
                pc.update(version='S08-D-R30-v2', v=2, mudou='v2 (16/12): tirei o "#1" do topo, porque no S08 a série sai em outra ordem. Estilo aprovado por você na prova de conceito.')
                pc['caption'] = pc['caption'].replace('Subir atrás de uma bola curta sua', 'Subir depois de uma bola curta sua')
            else:
                pc['mudou'] = 'Estilo aprovado por você na prova de conceito (16/12). Mesma peça, agora com dia no S08.'
            cap, notes = pc['caption'], pc['notes']
        else:
            pc = dict(id=pid, brand='SPORT DNA', fmt=fmt, day=day, dia=dia, slot=slot, title=tit, kind='tática' if esp == 'RACKET' else 'dica',
                      serie=serie, caption=cap, notes=notes, version=f'S08-{pid}-v1', v=1, editable=ED + f'{pid}.html', sticker='', music='', frames=0,
                      mudou='Peça nova do S08 (16/12), no molde aprovado na prova de conceito.')
        # mídia
        if fmt == 'story':
            for i in (1, 2, 3):
                ff('-i', OUT / f'{pid}-{i}.png', '-vf', 'scale=720:1280', '-q:v', 4, MM / f'S08-{pid}-{i}.jpg'); files[f'media/S08-{pid}-{i}.jpg'] = f'mesa/media/S08-{pid}-{i}.jpg'
                shutil.copy(OUT / f'{pid}-{i}.png', SD / 'stories')
            pc.update(media=[f'{pid}-{i}.png' for i in (1, 2, 3)], previews=[f'S08-{pid}-{i}.jpg' for i in (1, 2, 3)], frames=3, duration=None,
                      sticker='Sem adesivo: a enquete está desenhada na arte.')
            arq = [f'{pid}-{i}.png' for i in (1, 2, 3)]
            for i in (1, 2, 3):
                agenda.append([data, slot, 'SPORT DNA', 'story', f'{pid}.{i}', f'S08-{pid}.{i}-v1', 'Instagram · story (sequência)', arq[i - 1], RAW + 'stories/' + arq[i - 1], '', tit, 'postar.py', serie, 'sequência de 3, mesmo horário', i, f'{pid}.{i - 1}' if i > 1 else ''])
        elif fmt == 'carrossel':
            n = FRAMES['carrossel'][pid]
            for i in range(1, n + 1):
                ff('-i', OUT / f'{pid}-{i}.png', '-vf', 'scale=864:1080', '-q:v', 4, MM / f'S08-{pid}-{i}.jpg'); files[f'media/S08-{pid}-{i}.jpg'] = f'mesa/media/S08-{pid}-{i}.jpg'
                shutil.copy(OUT / f'{pid}-{i}.png', SD / 'carrosseis')
            pc.update(media=[f'{pid}-{i}.png' for i in range(1, n + 1)], previews=[f'S08-{pid}-{i}.jpg' for i in range(1, n + 1)], duration=None)
            arq = [f'{pid}-{i}.png' for i in range(1, n + 1)]
            agenda.append([data, slot, 'SPORT DNA', 'carrossel', pid, pc['version'], 'Instagram · carrossel', ', '.join(arq), ' '.join(RAW + 'carrosseis/' + a for a in arq), '', tit, 'postar.py', serie, '', '', ''])
        else:
            ff('-i', OUT / f'{pid}.mp4', '-vf', 'scale=720:1280', '-c:v', 'libx264', '-crf', 23, '-preset', 'medium', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', MM / f'S08-{pid}.mp4')
            ff('-i', OUT / f'{pid}-capa.jpg', '-vf', 'scale=720:1280', '-q:v', 4, MM / f'S08-{pid}-capa.jpg')
            ff('-i', OUT / f'{pid}-capa45.jpg', '-vf', 'scale=720:900', '-q:v', 4, MM / f'S08-{pid}-capa45.jpg')
            for s in ('.mp4', '-capa.jpg', '-capa45.jpg'): files[f'media/S08-{pid}{s}'] = f'mesa/media/S08-{pid}{s}'; shutil.copy(OUT / f'{pid}{s}', SD / 'reels')
            dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', OUT / f'{pid}.mp4'], capture_output=True, text=True).stdout)
            pc.update(media=[f'S08-{pid}.mp4'], poster=f'S08-{pid}-capa.jpg', cover=f'S08-{pid}-capa.jpg', cover45=f'S08-{pid}-capa45.jpg', duration=round(dur, 1), music='Mixkit (biblioteca licenciada), sem voz')
            arq = [f'{pid}.mp4', f'{pid}-capa.jpg', f'{pid}-capa45.jpg']
            agenda.append([data, slot, 'SPORT DNA', 'reel', pid, pc['version'], 'Instagram · reel', ', '.join(arq), ' '.join(RAW + 'reels/' + a for a in arq), 'Música Mixkit já no vídeo, sem narração; entrada e saída suaves.', tit, 'postar.py', serie, '', '', ''])
        shutil.copy(OUT / f'{pid}.html', SD / 'editaveis')
        pc['hash'] = h10(MM / pc['previews'][0]) if 'previews' in pc else h10(MM / f'S08-{pid}.mp4')
        D['pieces'].append(pc)
        status.append(dict(peca=pid, versao=pc['version'], marca='SPORT DNA', formato=fmt, dia=dia, hora=slot, serie=serie, liberado=False, status_mesa='pendente'))
        leg.append(f'== {pid} · {dia} {slot} · {fmt} · {esp} · série {serie}\n{cap}\n\nNotas: {notes}\n')
    js = json.dumps(D, ensure_ascii=False).replace('</', '<\\/')
    live.write_text(html[:m.start(2)] + js + html[m.end(2):])
    b = io.StringIO(); w = csv.writer(b)
    w.writerow('data,hora,marca,formato,peca,versao,onde,arquivos,links,audio,titulo,como,serie,observacao,quadro,anterior'.split(','))
    w.writerows(agenda); (PK / 'agenda.csv').write_text(b.getvalue())
    (PK / 'STATUS.json').write_text(json.dumps(dict(pack='S08', liberadas=0, total=len(status), pecas=status), ensure_ascii=False, indent=1))
    (SD / 'LEGENDAS.txt').write_text('\n'.join(leg))
    (H / 'files.json').write_text(json.dumps(files))
    print(len(D['pieces']), 'peças na Mesa ·', len(status), 'no S08 ·', len(files), 'arquivos')

main()

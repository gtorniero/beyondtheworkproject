"""S09 · SPORT DNA (qua 06/01 a ter 12/01/2027): mesmo molde do S08 ("Tática em 30 segundos" + dicas de SURF e RUN).
Mix 10 RACKET / 2 RUN / 2 SURF; SURF e RUN em dias não seguidos, sábado e domingo RACKET; táticas alternam reel e carrossel; música Mixkit sem repetir.
Uso: python3 s09.py stories|carrosseis|reels [IDs]"""
import sys
import court as C
from court import player as P, arrow as AR, ball as BL, zone as Z, xmark as X, label as LB
from kit import story, carousel, reel, sea, VW, VH, PEAK, GREEN, RED, LIME, INK
from s08 import you, adv, srv_players, surfer, SRV, T_, CORPO, ABERTO, SURF, RUN, W_

# ---------- RUN: linha do tempo do aquecimento ----------
def warm(segs, hl=None, t0=None):
    """segs: [(minutos, intensidade 1-10, cor, rótulo)]."""
    x0, x1, base = 2.4, 26.6, 11.2; tot = sum(s[0] for s in segs); k = (x1 - x0) / tot
    s = f'<rect width="{VW}" height="{VH}" fill="#141414"/><line x1="{x0}" y1="{base}" x2="{x1}" y2="{base}" stroke="#3A3A38" stroke-width=".08"/>'
    x = x0; acc = 0
    for i, (m, it, cor, lab) in enumerate(segs):
        w = m * k; h = it * .8; op = 1 if hl is None or hl == i else .28
        an = f'transform-box:fill-box;transform-origin:50% 100%;animation:growY .45s cubic-bezier(.3,.7,.2,1) {t0 + i * .15:.2f}s both;' if t0 is not None else ''
        s += f'<rect x="{x + .06:.2f}" y="{base - h:.2f}" width="{w - .12:.2f}" height="{h:.2f}" rx=".25" fill="{cor}" opacity="{op}" style="{an}"/>'
        fa = f'animation:fade .3s {t0 + i * .15 + .3:.2f}s both;' if t0 is not None else ''
        for j, ln in enumerate(lab.split('|')):
            s += f'<text x="{x + w / 2:.2f}" y="{base - h - .5 - (len(lab.split("|")) - 1 - j) * .9:.2f}" text-anchor="middle" font-family="JB" font-weight="700" font-size=".74" fill="{cor}" opacity="{op}" style="{fa}">{ln}</text>'
        x += w; acc += m
        s += f'<text x="{x:.2f}" y="{base + 1.1}" text-anchor="middle" font-family="JB" font-weight="700" font-size=".6" fill="#8E8A85">{acc}</text>'
    s += f'<text x="{x0}" y="{base + 1.1}" text-anchor="middle" font-family="JB" font-weight="700" font-size=".6" fill="#8E8A85">0</text>'
    s += f'<text x="{x0}" y="13.5" font-family="JB" font-weight="700" font-size=".6" fill="#8E8A85" letter-spacing=".04em">MINUTOS · ALTURA = ESFORÇO</text>'
    return s
WARM = [(6, 3, '#3DDC84', 'TROTE|LEVE'), (3, 4, '#F5C24B', 'MOVIMENTOS|SOLTOS'), (3, 7, RUN, 'ACELERA-|ÇÕES'), (8, 6, '#C9C9C4', 'TREINO')]
FRIO = [(2, 2, '#3A3A38', 'PAROU'), (18, 8, RED, 'JÁ SAI FORTE')]

# ---------- RACKET: helpers ----------
def margem(t0=None):
    st = f' style="animation:fade .4s {t0:.2f}s both"' if t0 is not None else ''
    return (f'<rect x="{C.NET + 1}" y="{C.SGL + 1}" width="{C.L - C.NET - 2}" height="{C.W - 2 * C.SGL - 2}" rx=".3" fill="{GREEN}" fill-opacity=".2" stroke="{GREEN}" '
            f'stroke-width=".1" stroke-dasharray=".3 .2"{st}/>')
# 2º saque: trajetória mais alta (curva) até o corpo / backhand
S2 = lambda cor=LIME, dest=CORPO, **k: AR([SRV, dest], cor, curve=((SRV[0] + dest[0]) / 2, (SRV[1] + dest[1]) / 2 - 2.2), **k)
CANH = lambda x=24.6, y=5.5, **k: P(x, y, 'CANHOTO', W_, **k)

# ======================= STORIES =======================
ST = {
 'D-S67': lambda: story('D-S67', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Bola curta dele, você vai subir na rede. *Bate pra onde?*',
    P(7.6, 8.0, 'VOCÊ', LIME, below=True) + adv(24.6, 3.0) + AR([(24.0, 3.2), (7.9, 7.4)], W_, dashed=True) + LB(15.0, 4.2, 'CURTA', W_, .7),
    ['Cruzada, com ângulo', 'Paralela e funda'], 1, 'B: *paralela e funda.*',
    adv(24.6, 3.0) + AR([(8.2, 8.4), (22.4, 8.8)], LIME) + LB(16.4, 10.2, 'PARALELA E FUNDA', LIME, .7) + P(10.8, 6.4, 'VOCÊ', LIME)
      + AR([(8.2, 7.8), (10.2, 6.9)], GREEN, w=.14) + LB(6.4, 6.6, 'SEGUE A BOLA', GREEN, .6),
    'Na paralela você <b>sobe atrás da bola</b> e fecha o lado por onde ela foi. A cruzada abre a quadra pra passada dele.',
    'Hoje, 19h45: *como chegar bem na rede*, no reel.'),
 'D-S68': lambda: story('D-S68', 'run', 'ENQUETE · DICA DE CORRIDA',
    'Antes de correr, *você:*',
    warm([(20, 5, '#3A3A38', '?')]).replace('fill="#3A3A38" opacity="1" style="">?', 'fill="#C9C9C4" opacity="1" style="">?'),
    ['Alonga parado e sai forte', 'Começa trotando leve'], 1, 'B: *trote leve antes.*',
    warm(WARM),
    'Uns <b>5 a 10 minutos de trote leve</b> e alguns movimentos soltos costumam deixar o começo do treino mais confortável do que sair forte com o corpo frio.',
    'No feed, 12h30: *aquecimento em 4 passos.*'),
 'D-S69': lambda: story('D-S69', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Errou o primeiro saque. *No segundo, você:*',
    srv_players() + AR([SRV, (12.4, 4.2)], RED, head=False) + X(12.4, 4.2) + LB(12.4, 2.8, '1º: NA REDE', RED, .7),
    ['Bate forte do mesmo jeito', 'Com efeito, mirando o lugar'], 1, 'B: *efeito e lugar.*',
    srv_players() + S2() + LB(8.4, 2.2, 'ALTO SOBRE A REDE', LIME, .65) + Z(14.2, 1.8, 4.0, 2.6, GREEN, 'NO CORPO', lsize=.55),
    'Com efeito, a bola <b>passa mais alta sobre a rede</b> e desce dentro. Escolha o lugar e deixe a força pro primeiro saque.',
    'No feed, 12h30: *o 2º saque sem dupla falta.* Salve.'),
 'D-S70': lambda: story('D-S70', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Bola alta e com spin, *no seu backhand.* Você:',
    you(-1.0, 2.4) + adv(24.6, 8.2) + AR([(24.0, 8.0), (2.4, 2.6)], W_, dashed=True, curve=(13.0, 2.0)) + LB(8.0, 1.0, 'ALTA NO BACKHAND', W_, .65),
    ['Bate forte, na altura do ombro', 'Devolve alta e cruzada'], 1, 'B: *alta e cruzada.*',
    you(-1.0, 2.4) + adv(24.6, 8.2) + AR([(-.4, 2.6), (21.6, 8.6)], LIME, curve=(10.0, 3.6)) + LB(14.0, 9.8, 'ALTA E CRUZADA', LIME, .7),
    'Bater forte acima do ombro é difícil pra quase todo mundo. <b>Devolva alta e cruzada</b>, sem pressa, e espere uma bola melhor.',
    'Hoje, 19h45: *o reel da bola alta* no backhand.'),
 'D-S71': lambda: story('D-S71', 'racket', 'ENQUETE · O SEU EQUIPAMENTO',
    'Você sabe *quanto pesa a sua raquete?*',
    you(-1.1, 5.5) + adv(25.0, 5.5) + LB(11.9, 8.4, 'SUA RAQUETE: ? G', W_, .8),
    ['Sei, de cabeça', 'Não faço ideia'], None, 'O peso é *só o começo.*',
    you(-1.1, 5.5) + adv(25.0, 5.5) + LB(6.0, 2.6, 'PESO', LIME, .8) + LB(11.9, 8.4, 'EQUILÍBRIO', LIME, .8) + LB(18.0, 2.6, 'CORDAS', LIME, .8),
    '<b>Peso, equilíbrio e padrão de cordas</b> mudam como a raquete joga. Duas raquetes do mesmo peso podem jogar bem diferente.',
    'O RACKET DNA mostra *o que a sua raquete traz* pro seu jogo.'),
 'D-S72': lambda: story('D-S72', 'surf', 'ENQUETE · DICA DE SURF',
    'O mar subiu e está *acima do seu nível.* Você:',
    sea() + '<path d="M2,7.4 Q8,6.6 13,4.4 Q18,6.4 22.6,7.2" fill="none" stroke="#fff" stroke-width=".3" stroke-linecap="round"/>' + LB(18.6, 4.6, 'SÉRIE GRANDE', W_, .62)
      + surfer(7.0, 13.2, 'VOCÊ', SURF),
    ['Entra mesmo assim', 'Espera ou procura um pico menor'], 1, 'B: *espera ou troca de pico.*',
    sea() + surfer(4.0, 13.2, 'VOCÊ', SURF) + AR([(5.4, 13.3), (20.0, 13.3)], SURF, dashed=True) + LB(20.4, 11.9, 'PICO MAIS CALMO', SURF, .62, anchor='start'),
    'Acima do seu nível costuma render <b>poucas ondas e muito tempo na espuma</b>. Um pico mais calmo dá mais onda e mais evolução.',
    'No feed, 12h30: *como passar a arrebentação.*'),
 'D-S73': lambda: story('D-S73', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Vai jogar contra *um canhoto.* Você:',
    you(-1.1, 5.5) + CANH(),
    ['Joga igual, como sempre', 'Ajusta dois detalhes'], 1, 'B: *ajuste dois detalhes.*',
    P(-1.0, 2.0, 'VOCÊ', LIME, below=True) + CANH(24.6, 6.2) + AR([(24.0, 6.2), (6.6, 1.8)], W_, curve=(15.0, 2.2)) + AR([(6.6, 1.8), (2.2, -0.6)], W_, dashed=True)
      + LB(13.0, 0.6, 'ABRE NO SEU BACKHAND', W_, .62) + AR([(-1.0, 4.2), (-1.0, 2.9)], GREEN, w=.16) + LB(2.6, 5.4, 'UM PASSO PRA CÁ', GREEN, .62),
    'Na devolução, <b>um passo pro lado do backhand</b>. No rali, a sua cruzada de forehand <b>cai no backhand dele</b>.',
    'Hoje, 19h45: *como jogar contra canhoto*, no reel.'),
}

# ======================= CARROSSÉIS =======================
CA = {
 'D-C30': lambda: carousel('D-C30', 'run', [
   dict(kind='capa', title='Aqueça antes de acelerar.', fs=124, subtop=470, sub='4 passos, uns 10 minutos. Salve pro próximo treino.', d=warm(WARM)),
   dict(kind='diag', tag='1 · TROTE LEVE', tagc=GREEN, title='Comece *bem devagar.*', d=warm(WARM, 0),
        body='<b>5 a 10 minutos</b> num ritmo em que dá pra conversar. O corpo esquenta aos poucos.'),
   dict(kind='diag', tag='2 · MOVIMENTOS SOLTOS', tagc='#F5C24B', title='Solte *as pernas.*', d=warm(WARM, 1),
        body='Elevação de joelho, chute pra trás e passada lateral: <b>movimentos curtos, sem forçar</b>.'),
   dict(kind='diag', tag='3 · ACELERAÇÕES', tagc=RUN, title='Algumas *acelerações curtas.*', d=warm(WARM, 2),
        body='3 ou 4 de uns <b>20 segundos</b>, subindo o ritmo aos poucos, com caminhada entre elas. Vale antes de treino forte ou prova.'),
   dict(kind='texto', tag='4 · PRONTO', big='10 MIN', bigfs=170, title='Aí *começa o treino.*',
        body='Somando tudo, uns 10 a 15 minutos. Em treino leve, <b>o próprio começo devagar</b> já faz o papel do aquecimento.'),
   dict(kind='diag', tag='ERRO COMUM', tagc=RED, title='Sair *no ritmo forte.*', d=warm(FRIO),
        body='Começar forte com o corpo frio costuma <b>deixar os primeiros quilômetros pesados</b>. O ritmo vem depois.'),
   dict(kind='fecho', title='Primeiro esquenta, depois acelera.', fs=110, qtop=560, prox='treino', q='E você: aquece antes ou já sai correndo? Conta nos comentários.'),
 ]),
 'D-C31': lambda: carousel('D-C31', 'racket', [
   dict(kind='capa', title='2º saque sem dupla falta.', fs=120, subtop=470, sub='Um diagrama por ajuste. Salve pro próximo jogo.', d=srv_players() + S2() + LB(8.4, 2.2, 'ALTO SOBRE A REDE', LIME, .65)),
   dict(kind='diag', tag='ALTURA', title='Mire *mais alto sobre a rede.*', d=srv_players() + AR([SRV, (12.4, 4.2)], RED, head=False) + X(12.4, 4.2) + S2() + LB(8.4, 2.2, 'COM FOLGA', LIME, .65),
        body='Muita dupla falta <b>para na rede</b>. Passar com folga costuma ser o primeiro ajuste.'),
   dict(kind='diag', tag='EFEITO', title='O efeito *traz a bola pra dentro.*', d=srv_players() + S2() + Z(C.NET, C.SGL, C.SV, C.W / 2 - C.SGL, GREEN, 'CAI DENTRO', lsize=.62),
        body='Com efeito, a bola <b>sobe sobre a rede e cai</b> dentro da área de saque. Mais efeito, menos força.'),
   dict(kind='diag', tag='LUGAR', title='No corpo *ou no backhand.*', d=srv_players() + S2(dest=CORPO) + S2(dest=(17.6, 1.9), dashed=True) + LB(18.7, 3.85, 'CORPO', LIME, .6, anchor='start') + LB(18.7, 1.95, 'BACKHAND', LIME, .6, anchor='start'),
        body='Sem velocidade, o lugar faz o trabalho: <b>no corpo</b> tira o espaço; <b>no backhand</b>, a devolução costuma vir mais fraca.'),
   dict(kind='texto', tag='ROTINA', big='IGUAL', bigfs=170, title='A mesma rotina *dos dois saques.*',
        body='Quiques, respiração e o mesmo lançamento de bola. <b>Mudar tudo no 2º saque</b> costuma trazer o erro.'),
   dict(kind='diag', tag='ERRO COMUM', tagc=RED, title='Só *colocar a bola em jogo.*', d=srv_players() + AR([SRV, (15.0, 3.6)], W_, dashed=True) + LB(15.0, 2.5, 'FRACO E NO MEIO', W_, .6) + AR([(23.0, 3.6), (1.2, 9.4)], RED) + LB(9.0, 9.9, 'ATAQUE DELE', RED, .65),
        body='Saque devagar, sem efeito, no meio da área <b>vira ataque dele</b>. Segurança é efeito e lugar, não só bola lenta.'),
   dict(kind='fecho', title='Dupla falta se evita com margem.', fs=104, qtop=600, q='E você: quantas duplas faltas no último jogo? Conta nos comentários.'),
 ]),
 'D-C32': lambda: carousel('D-C32', 'racket', [
   dict(kind='capa', title='Tie-break: 4 regras pra jogar melhor.', fs=100, subtop=480, sub='Um diagrama por regra. Salve pro próximo jogo.', d=you(-1.1, 5.5) + adv(25.0, 5.5) + LB(6.0, 8.6, '6–6', LIME, 1.4)),
   dict(kind='diag', tag='1 · PRIMEIRO SAQUE DENTRO', title='Menos força, *mais saque dentro.*', d=srv_players() + AR([SRV, CORPO], LIME) + Z(14.6, 1.6, 3.4, 2.4, GREEN, 'DENTRO', lsize=.6),
        body='No tie-break cada ponto pesa. <b>Tire um pouco da força</b> e coloque mais primeiros saques em jogo.'),
   dict(kind='diag', tag='2 · FUNDO E NO MEIO', title='Na dúvida, *fundo e no meio.*', d=you(-1.1, 5.5) + adv(25.0, 5.5) + Z(18.3, 3.4, 5.4, 4.2, GREEN, 'FUNDO E NO MEIO', lsize=.6, lpos=(21.0, 3.0)) + AR([(-.4, 5.5), (21.0, 5.5)], LIME),
        body='Bola funda no meio <b>tira o ângulo dele</b> e diminui o seu risco.'),
   dict(kind='diag', tag='3 · MARGEM', title='Mire *um metro pra dentro.*', d=you(-1.1, 5.5) + adv(25.0, 5.5) + margem() + LB(17.8, 5.75, 'COM MARGEM', GREEN, .7) + AR([(-.4, 5.5), (21.0, 4.0)], LIME),
        body='Ponto perdido em erro não volta. <b>Deixe ele ter que acertar.</b>'),
   dict(kind='texto', tag='4 · PONTO A PONTO', big='7', bigfs=240, title='Esqueça *o placar.*',
        body='Perdeu um ponto no seu saque? <b>Ainda tem jogo.</b> Um ponto de cada vez, com a mesma rotina antes de cada saque.'),
   dict(kind='diag', tag='ERRO COMUM', tagc=RED, title='Mudar *o jogo todo.*', d=you(-1.1, 5.5) + adv(25.0, 5.5) + AR([(-.4, 5.5), (24.2, 0.6)], RED) + X(24.2, 0.6) + AR([(-.4, 5.5), (11.6, 9.0)], RED, head=False) + X(11.6, 9.0) + LB(6.0, 10.4, 'NA REDE', RED, .62) + LB(21.0, 1.9, 'FORA', RED, .62),
        body='Arriscar o que você não jogou no set inteiro <b>costuma dar ponto de graça</b> pra ele.'),
   dict(kind='fecho', title='Tie-break se ganha no básico.', fs=110, qtop=580, q='E você: como se sai nos tie-breaks? Conta nos comentários.'),
 ]),
 'D-C33': lambda: carousel('D-C33', 'surf', [
   dict(kind='capa', title='Como passar a arrebentação.', fs=120, subtop=470, sub='5 dicas pra chegar lá fora com menos esforço. Salve.', d=sea() + AR([(26.2, 11.8), (26.2, 4.0)], SURF) + LB(26.2, 3.3, 'LÁ FORA', SURF, .6) + surfer(26.2, 12.6, '', SURF)),
   dict(kind='diag', tag='1 · OLHE ANTES', title='Espere *o intervalo da série.*', d=sea() + LB(12.0, 4.6, 'SÉRIE', W_, .65) + LB(12.0, 11.3, 'INTERVALO: REMA', SURF, .65) + surfer(6.0, 13.2, 'VOCÊ', SURF),
        body='Entre uma série e outra o mar costuma <b>dar uma trégua</b>. É a hora de remar pra fora.'),
   dict(kind='diag', tag='2 · USE O CANAL', title='Reme *por onde não quebra.*', d=sea() + AR([(26.2, 11.8), (26.2, 4.0)], SURF) + LB(26.2, 3.3, 'REMA AQUI', SURF, .55) + AR([(14.0, 11.8), (14.0, 7.4)], RED, dashed=True, head=False) + X(14.0, 7.4),
        body='No <b>canal</b> a onda não quebra e tem menos espuma. Gasta menos braço do que remar pelo meio.'),
   dict(kind='diag', tag='3 · REME FIRME', title='Chegou a espuma? *Acelere.*', d=sea() + surfer(13.0, 11.2, 'VOCÊ', SURF) + AR([(13.0, 10.4), (13.0, 8.2)], SURF, w=.2) + LB(16.4, 9.8, 'REMADA FORTE', SURF, .6),
        body='Perto da espuma, <b>reme mais forte</b> em vez de parar: parado, ela te leva de volta pra areia.'),
   dict(kind='diag', tag='4 · POR BAIXO DA ONDA', title='Pato *ou tartaruga.*', d=sea() + surfer(13.0, 10.0, 'VOCÊ', SURF) + LB(17.6, 11.6, 'PASSA POR BAIXO', SURF, .6),
        body='Com prancha curta, o <b>pato</b>: afunde a ponta e passe por baixo. Com longboard, a <b>tartaruga</b>: vire junto com a prancha. Sempre segurando firme.'),
   dict(kind='diag', tag='5 · NÃO SOLTE', tagc=RED, title='Na espuma, *segure a prancha.*', d=sea() + surfer(13.0, 8.6, 'VOCÊ', SURF) + surfer(13.0, 11.4, 'OUTRO', W_, below=True) + Z(11.6, 9.4, 2.8, 1.2, RED, '', lsize=.5),
        body='Solta, ela pode <b>atingir outro surfista</b>. Segure firme até a onda passar.'),
   dict(kind='fecho', title='Chegar lá fora também é técnica.', fs=104, qtop=560, prox='surf', q='E você: pato ou tartaruga? Conta nos comentários.'),
 ]),
}

# ======================= REELS =======================
def r36(only=None):  # aproximação à rede
    S1, S2_, S3, S4, T = 2.8, 7.4, 11.8, 15.2, 18.4
    base0 = you(-1.1, 5.5, t0=.5) + adv(25.0, 5.5, t0=.65)
    sc = [
     (S1, S2_, 'A BOLA CERTA', GREEN, ['Suba com', '*bola curta dele.*'], 'Bola curta dele: <b>você já está dentro da quadra</b>. É a hora de subir.', S1 + 1.8,
      adv(25.0, 5.5) + AR([(24.4, 5.6), (7.6, 7.6)], W_, dashed=True, t0=S1 + .2, dur=.6) + BL([(24.4, 5.6), (7.6, 7.6)], S1 + .2, .6) + LB(15.0, 8.6, 'CURTA', W_, .7, t0=S1 + .7)
      + P(0, 0, 'VOCÊ', LIME, moves=[(S1, -1.1, 5.5), (S1 + .4, -1.1, 5.5), (S1 + 1.4, 7.0, 7.8)]) + LB(3.4, 9.6, 'ENTRA NA QUADRA', GREEN, .62, t0=S1 + 1.5)),
     (S2_, S3, 'A DIREÇÃO', LIME, ['Paralela', '*e funda.*'], 'Bata <b>paralela e funda</b> e siga a bola. Você fecha o lado por onde ela foi.', S2_ + 2.0,
      P(0, 0, 'ADV.', W_, moves=[(S2_, 25.0, 5.5), (S2_ + .6, 25.0, 5.5), (S2_ + 1.4, 24.2, 8.2)])
      + AR([(7.6, 7.8), (22.4, 8.4)], LIME, t0=S2_ + .3, dur=.7) + BL([(7.6, 7.8), (22.4, 8.4)], S2_ + .3, .7) + LB(15.6, 9.7, 'PARALELA E FUNDA', LIME, .7, t0=S2_ + .9)
      + P(0, 0, 'VOCÊ', LIME, moves=[(S2_, 7.0, 7.8), (S2_ + .5, 7.0, 7.8), (S2_ + 1.6, 9.8, 7.0)]) + LB(9.6, 5.4, 'SEGUE A BOLA', GREEN, .62, t0=S2_ + 1.7)),
     (S3, S4, 'ERRO COMUM', RED, ['Parar no', '*meio do caminho.*'], 'Entre o fundo e a linha de saque, <b>a bola cai no seu pé</b>. Siga até perto da rede.', S3 + 1.6,
      Z(0.4, C.SGL, 5.0, C.W - 2 * C.SGL, RED, 'BOLA NO PÉ', t0=S3 + .2, lsize=.62, lpos=(2.9, 2.6)) + P(3.0, 6.6, 'VOCÊ', LIME, t0=S3 + .1) + adv(24.2, 8.2)
      + AR([(23.6, 8.0), (3.6, 7.4)], RED, dashed=True, t0=S3 + .6, dur=.5) + BL([(23.6, 8.0), (3.6, 7.4)], S3 + .6, .5) + X(3.6, 8.4, t0=S3 + 1.1)),
    ]
    return reel('D-R36', 'racket', (['Vai subir', '*na rede?*'], 128), base0, sc, ['Você sobe', '*ou fica no fundo?*'], T, '51', 4, only)

def r37(only=None):  # bola alta no backhand
    S1, S2_, S3, S4, T = 2.8, 7.4, 11.8, 15.2, 18.4
    base0 = you(-1.0, 2.4, t0=.5) + adv(24.6, 8.2, t0=.65)
    sc = [
     (S1, S2_, 'O QUE ELE QUER', W_, ['Te tirar', '*da zona boa.*'], 'Com spin e alta, a bola <b>quica acima do seu ombro</b>, onde é difícil bater forte.', S1 + 1.8,
      you(-1.0, 2.4) + adv(24.6, 8.2) + AR([(24.0, 8.0), (2.4, 2.6)], W_, dashed=True, curve=(13.0, 2.0), t0=S1 + .2, dur=.9)
      + BL([(24.0, 8.0), (2.4, 2.6)], S1 + .2, .9, curve=(13.0, 2.0), r=.42) + LB(8.0, 1.0, 'QUICA ALTO', W_, .7, t0=S1 + 1.1)),
     (S2_, S3, 'OPÇÃO 1', GREEN, ['Recue', '*um passo.*'], 'Deixe a bola <b>descer até a altura da cintura</b>. Você ganha tempo e bate no seu ponto.', S2_ + 1.6,
      adv(24.6, 8.2) + P(0, 0, 'VOCÊ', LIME, moves=[(S2_, -1.0, 2.4), (S2_ + .5, -1.0, 2.4), (S2_ + 1.3, -1.9, 2.4)])
      + AR([(-0.4, 3.6), (-1.7, 3.6)], GREEN, w=.16, t0=S2_ + .5, dur=.5) + LB(1.8, 4.8, 'PASSO ATRÁS', GREEN, .62, t0=S2_ + 1.0)),
     (S3, S4, 'OPÇÃO 2', LIME, ['Devolva', '*alta e cruzada.*'], 'Sem pressa: <b>alta, cruzada e funda</b>. Agora quem lida com a bola difícil é ele.', S3 + 1.6,
      you(-1.0, 2.4) + adv(24.6, 8.2) + AR([(-.4, 2.6), (21.6, 8.6)], LIME, curve=(10.0, 3.6), t0=S3 + .3, dur=.9)
      + BL([(-.4, 2.6), (21.6, 8.6)], S3 + .3, .9, curve=(10.0, 3.6), r=.42) + LB(14.0, 9.8, 'ALTA E CRUZADA', LIME, .7, t0=S3 + 1.1)),
    ]
    return reel('D-R37', 'racket', (['Bola alta', '*no backhand?*'], 128), base0, sc, ['Bola alta', '*te incomoda?*'], T, '471', 10, only)

def r38(only=None):  # contra canhoto
    S1, S2_, S3, S4, T = 2.8, 7.4, 11.8, 15.2, 18.4
    base0 = you(-1.1, 5.5, t0=.5) + CANH(t0=.65)
    sc = [
     (S1, S2_, 'O SAQUE DELE', W_, ['Ele abre', '*pro seu backhand.*'], 'Do lado da vantagem, o saque com efeito do canhoto <b>foge pra fora</b>, no seu backhand.', S1 + 1.8,
      P(-1.0, 3.4, 'VOCÊ', LIME) + CANH(24.6, 6.2) + AR([(24.0, 6.2), (6.6, 1.8)], W_, curve=(15.0, 2.2), t0=S1 + .2, dur=.7)
      + BL([(24.0, 6.2), (6.6, 1.8)], S1 + .2, .7, curve=(15.0, 2.2)) + AR([(6.6, 1.8), (2.2, -0.6)], W_, dashed=True, t0=S1 + .9, dur=.4) + LB(9.0, 0.6, 'FOGE PRA FORA', W_, .65, t0=S1 + 1.2)),
     (S2_, S3, 'NA DEVOLUÇÃO', GREEN, ['Um passo', '*pro lado do backhand.*'], 'Comece a devolução <b>mais perto da lateral</b> pra não chegar esticado na bola.', S2_ + 1.6,
      CANH(24.6, 6.2) + P(0, 0, 'VOCÊ', LIME, moves=[(S2_, -1.0, 3.4), (S2_ + .4, -1.0, 3.4), (S2_ + 1.2, -1.0, 1.6)]) + Z(-2.4, 0.2, 2.8, 2.6, GREEN, '', t0=S2_ + .2)
      + LB(4.2, 4.2, 'MAIS PERTO DA LATERAL', GREEN, .62, t0=S2_ + 1.2)),
     (S3, S4, 'NO RALI', LIME, ['Cruzada de forehand', '*no backhand dele.*'], 'A sua cruzada de forehand <b>cai no backhand dele</b>. E a cruzada dele vem no seu backhand.', S3 + 1.8,
      P(-1.0, 8.6, 'VOCÊ', LIME, below=True) + CANH(24.6, 2.6) + AR([(-.4, 8.6), (21.6, 2.6)], LIME, t0=S3 + .3, dur=.7) + BL([(-.4, 8.6), (21.6, 2.6)], S3 + .3, .7)
      + LB(14.0, 1.0, 'NO BACKHAND DELE', LIME, .7, t0=S3 + 1.0)),
    ]
    return reel('D-R38', 'racket', (['Jogo contra', '*canhoto?*'], 128), base0, sc, ['Canhoto', '*te complica?*'], T, '1068', 8, only)

RE = {'D-R36': r36, 'D-R37': r37, 'D-R38': r38}

if __name__ == '__main__':
    what = sys.argv[1]; ids = sys.argv[2].split(',') if len(sys.argv) > 2 else None
    reg = {'stories': ST, 'carrosseis': CA, 'reels': RE}[what]
    for k, f in reg.items():
        if ids and k not in ids: continue
        f(); print('ok', k, flush=True)

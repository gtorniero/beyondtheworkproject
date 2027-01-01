"""S10 · SPORT DNA (qua 13/01 a ter 19/01/2027): mesmo molde do S08/S09 ("Tática em 30 segundos" + dicas de SURF e RUN).
Mix 10 RACKET / 2 RUN / 2 SURF; RUN qui 14/01 e SURF seg 18/01 (não seguidos); sábado e domingo RACKET; reel/carrossel como no S09.
Temas novos (não estão nas últimas 4 semanas): volta depois da cruzada, treino de tiros, slice, deixadinha, saque + 1,
corrente de retorno, forehand invertido. Geometria para destro contra destro.
Música: sem acesso ao Mixkit nesta sessão; os reels usam as faixas dos reels reprovados que nunca foram ao ar
(D-R35 18,4 s; D-R28 e D-R29 15 s), por isso D-R40 e D-R41 têm 2 cenas e 15 s.
Uso: python3 s10.py stories|carrosseis|reels [IDs]"""
import sys
import court as C
from court import player as P, arrow as AR, ball as BL, zone as Z, xmark as X, label as LB
from kit import story, carousel, reel, scale, sea, VW, VH, GREEN, RED, LIME, INK
from s08 import you, adv, srv_players, surfer, SRV, CORPO, ABERTO, SURF, RUN, W_

AMA = '#F5C24B'

# ---------- RUN: linha do tempo do treino de tiros ----------
def tiros(hl=None, first_max=False):
    """hl: None | 'aq' | 'tiro' | 'pausa' | 'fim'. first_max: erro comum (1º tiro no máximo e os outros caindo)."""
    x0, x1, base = 2.4, 26.6, 11.2
    segs = [(8, 3, GREEN, 'aq')]
    alt = [9.6, 7.6, 6.2, 5.2, 4.4, 3.8] if first_max else [7.5] * 6
    for i in range(6):
        segs.append((1, alt[i], RED if first_max and i == 0 else RUN, 'tiro'))
        if i < 5: segs.append((2, 2.4, AMA, 'pausa'))
    segs.append((5, 2.4, GREEN, 'fim'))
    tot = sum(s[0] for s in segs); k = (x1 - x0) / tot
    s = f'<rect width="{VW}" height="{VH}" fill="#141414"/><line x1="{x0}" y1="{base}" x2="{x1}" y2="{base}" stroke="#3A3A38" stroke-width=".08"/>'
    x = x0; marks = {0: x0}; acc = 0
    for m, it, cor, tp in segs:
        w = m * k; h = it * .8; op = 1 if hl is None or hl == tp else .28
        s += f'<rect x="{x + .05:.2f}" y="{base - h:.2f}" width="{w - .1:.2f}" height="{h:.2f}" rx=".18" fill="{cor}" opacity="{op}"/>'
        x += w; acc += m
        if acc in (8, 24, 29): marks[acc] = x
    for t, xx in marks.items():
        s += f'<text x="{xx:.2f}" y="{base + 1.1}" text-anchor="middle" font-family="JB" font-weight="700" font-size=".6" fill="#8E8A85">{t}</text>'
    lab = lambda xx, y, t, c, o=1: f'<text x="{xx:.2f}" y="{y}" text-anchor="middle" font-family="JB" font-weight="700" font-size=".74" fill="{c}" opacity="{o}">{t}</text>'
    o = lambda tp: 1 if hl is None or hl == tp else .28
    s += lab(x0 + 4 * k, base - 3.2, 'TROTE LEVE', GREEN, o('aq'))
    s += lab((marks[8] + marks[24]) / 2, base - (9.6 if first_max else 7.5) * .8 - .7, '6 TIROS DE 1 MIN' if not first_max else '1º NO MÁXIMO', RED if first_max else RUN, o('tiro'))
    s += f'<text x="{marks[24]:.2f}" y="{base + 2.3}" text-anchor="end" font-family="JB" font-weight="700" font-size=".6" fill="{AMA}" opacity="{o("pausa")}">2 MIN LEVE ENTRE ELES</text>' if not first_max else ''
    s += lab((marks[24] + marks[29]) / 2, base - 3.2, 'DEVAGAR', GREEN, o('fim'))
    s += f'<text x="{x0}" y="13.5" font-family="JB" font-weight="700" font-size=".6" fill="#8E8A85" letter-spacing=".04em">MINUTOS · ALTURA = ESFORÇO</text>'
    return s

# ---------- SURF: corrente de retorno (no canal do mar desenhado) ----------
def rip(t0=None, cor='#FFFFFF'):
    return ''.join(AR([(x, 11.6), (x, 5.2)], cor, w=.16, dashed=True) for x in (25.0, 26.3, 27.6))
def rip_lab(): return LB(26.3, 4.4, 'PUXA PRA FORA', W_, .58)

# ---------- RACKET: helpers ----------
CRUZ = [(-.4, 8.6), (21.6, 2.4)]          # sua cruzada de forehand, do seu canto direito ao canto dele
def meio_certo(t0=None):
    return Z(-2.2, 6.1, 2.4, 1.3, GREEN, '', t0=t0)

# ======================= STORIES =======================
ST = {
 'D-S77': lambda: story('D-S77', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Você bateu *cruzado.* Agora volta pra onde?',
    P(-1.0, 8.6, 'VOCÊ', LIME, below=True) + adv(23.0, 2.4) + AR(CRUZ, LIME) + LB(11.0, 4.2, 'CRUZADA', LIME, .7),
    ['Pro meio exato', 'Um passo antes do meio'], 1, 'B: *um passo antes do meio.*',
    adv(22.4, 2.4) + meio_certo() + P(-1.0, 6.7, 'VOCÊ', LIME) + AR([(21.8, 2.6), (1.0, 9.3)], W_, dashed=True) + AR([(21.8, 2.6), (1.0, 1.8)], W_, dashed=True)
      + LB(6.0, 10.4, 'CRUZADA DELE', W_, .6) + LB(6.0, 1.0, 'PARALELA DELE', W_, .6),
    'Um pouco <b>do lado da cruzada</b>, você fica no meio das duas bolas que ele tem. No meio exato, a cruzada dele abre ângulo.',
    'Hoje, 19h45: *pra onde voltar*, no reel.'),
 'D-S78': lambda: story('D-S78', 'run', 'ENQUETE · DICA DE CORRIDA',
    'Treino de tiros. *O primeiro tiro, você faz:*',
    scale(),
    ['No máximo, tudo que tem', 'Forte, mas dá pra repetir'], 1, 'B: *forte e repetível.*',
    scale(7.5),
    'Num esforço de <b>uns 7 ou 8 de 10</b>, o último tiro costuma sair no mesmo ritmo do primeiro.',
    'No feed, 12h30: *seu primeiro treino de tiros.*'),
 'D-S79': lambda: story('D-S79', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Bola funda *no seu backhand*, e você chegou esticado. Você:',
    P(-1.6, 0.6, 'VOCÊ', LIME, below=True) + adv(24.6, 7.0) + AR([(24.0, 7.0), (-1.0, 1.0)], W_, dashed=True) + LB(11.0, 2.6, 'FUNDA NO BACKHAND', W_, .62),
    ['Bate top spin forte', 'Slice baixo e fundo'], 1, 'B: *slice baixo e fundo.*',
    P(-1.6, 0.6, 'VOCÊ', LIME, below=True) + adv(24.6, 7.0) + AR([(-1.0, 1.0), (21.0, 6.0)], LIME) + LB(12.0, 5.4, 'LENTO E FUNDO', LIME, .7)
      + AR([(-1.6, 1.6), (-1.6, 4.6)], GREEN, w=.14) + LB(1.6, 4.6, 'VOLTA PRO MEIO', GREEN, .6),
    'Esticado, o slice <b>sai mais lento</b> e te dá tempo de voltar pro meio. Forçar o top spin ali costuma dar erro.',
    'No feed, 12h30: *3 usos do slice.* Salve.'),
 'D-S80': lambda: story('D-S80', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Ele deu uma *deixadinha.* Você chegou. E agora?',
    adv(24.6, 5.5) + AR([(24.0, 5.5), (9.6, 3.0)], W_, dashed=True, curve=(17.0, 3.2)) + LB(9.6, 1.8, 'CURTINHA', W_, .65) + P(8.2, 4.2, 'VOCÊ', LIME, below=True),
    ['Bate forte na bola', 'Depende de como chegou'], 1, 'B: *depende de como chegou.*',
    P(8.2, 3.4, 'VOCÊ', LIME, below=True) + adv(24.6, 5.5) + AR([(8.8, 3.6), (15.4, 9.0)], LIME) + LB(15.4, 10.2, 'CURTA E CRUZADA', LIME, .6)
      + AR([(8.8, 3.2), (22.4, 2.0)], GREEN, dashed=True) + LB(19.0, 0.8, 'FUNDA E PARALELA', GREEN, .6),
    'Chegou com a bola baixa? <b>Curta e cruzada</b>. Chegou antes dela cair? <b>Funda e paralela</b>, e fique na rede.',
    'Hoje, 19h45: *o reel da deixadinha.*'),
 'D-S81': lambda: story('D-S81', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Seu saque tirou ele *da quadra.* A devolução voltou. Você bate:',
    P(-1.0, 6.2, 'VOCÊ', LIME) + AR([SRV, ABERTO], LIME) + P(20.0, 0.2, 'ADV.', W_, below=True) + AR([(19.6, 0.6), (2.0, 5.2)], W_, dashed=True),
    ['De volta onde ele está', 'No lado vazio'], 1, 'B: *no lado vazio.*',
    P(1.4, 5.2, 'VOCÊ', LIME, below=True) + P(20.0, 0.2, 'ADV.', W_, below=True) + Z(18.6, 6.2, 4.8, 3.4, GREEN, 'VAZIO', lsize=.75, lpos=(21.0, 9.2)) + AR([(2.0, 5.6), (20.8, 8.2)], LIME),
    'Ele ainda está voltando pro meio. <b>Mire o lado oposto</b> e faça ele correr de novo.',
    'No feed, 12h30: *saque + 1*, um guia salvável.'),
 'D-S82': lambda: story('D-S82', 'surf', 'ENQUETE · DICA DE SURF',
    'A corrente está te *puxando pra fora.* Você:',
    sea() + rip() + rip_lab() + surfer(26.3, 8.8, 'VOCÊ', SURF, below=True),
    ['Rema forte de volta pra areia', 'Rema de lado, paralelo à praia'], 1, 'B: *de lado, paralelo à praia.*',
    sea() + rip() + surfer(26.3, 8.8, 'VOCÊ', SURF, below=True) + AR([(25.2, 8.8), (19.6, 8.8)], SURF) + AR([(19.6, 9.2), (19.6, 12.0)], SURF, dashed=True)
      + LB(20.4, 11.9, 'SAI DE LADO', SURF, .6),
    'Contra a corrente você <b>cansa rápido</b>. De lado, sai da faixa e volta pela área onde a onda quebra.',
    'No feed, 12h30: *corrente de retorno, como sair.*'),
 'D-S83': lambda: story('D-S83', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Bola lenta *no meio*, do lado do seu backhand. Você:',
    you(-1.1, 5.5) + adv(24.6, 5.5) + AR([(24.0, 5.5), (1.0, 4.0)], W_, dashed=True) + LB(12.0, 3.8, 'LENTA NO MEIO', W_, .65),
    ['Bate de backhand', 'Contorna e bate de forehand'], 1, 'B: *se der tempo, contorne.*',
    P(-1.0, 2.8, 'VOCÊ', LIME, below=True) + adv(24.6, 5.5) + AR([(-.4, 3.0), (21.6, 8.6)], LIME) + LB(15.0, 9.9, 'NO BACKHAND DELE', LIME, .62)
      + AR([(-1.1, 5.2), (-1.1, 3.9)], GREEN, w=.14) + LB(2.8, 6.6, 'CONTORNA', GREEN, .6),
    'Com tempo, o <b>forehand invertido</b> cruza pro backhand dele. Sem tempo, fique no backhand.',
    'Hoje, 19h45: *o forehand invertido*, no reel.'),
}

# ======================= CARROSSÉIS =======================
CA = {
 'D-C36': lambda: carousel('D-C36', 'run', [
   dict(kind='capa', title='Seu primeiro treino de tiros.', fs=116, subtop=470, sub='4 passos, uns 30 minutos. Salve pro próximo treino.', d=tiros()),
   dict(kind='diag', tag='1 · AQUECE', tagc=GREEN, title='Comece *com trote leve.*', d=tiros('aq'),
        body='<b>8 a 10 minutos</b> num ritmo de conversa antes do primeiro tiro.'),
   dict(kind='diag', tag='2 · TIROS', tagc=RUN, title='Tiros *de 1 minuto.*', d=tiros('tiro'),
        body='<b>1 minuto forte</b>, num esforço de uns 7 ou 8 de 10. Forte, mas não no máximo.'),
   dict(kind='diag', tag='3 · PAUSA', tagc=AMA, title='Recupere *trotando ou andando.*', d=tiros('pausa'),
        body='<b>2 minutos leves</b> entre um tiro e outro. Pra começar, 5 ou 6 tiros bastam.'),
   dict(kind='texto', tag='4 · FIM', big='30 MIN', bigfs=170, title='Termine *devagar.*',
        body='Uns 5 minutos de trote leve no fim. Tudo somado dá <b>cerca de meia hora</b>.'),
   dict(kind='diag', tag='ERRO COMUM', tagc=RED, title='O primeiro tiro *no máximo.*', d=tiros(first_max=True),
        body='Sair no máximo costuma fazer <b>os últimos tiros desmoronarem</b>. O bom é repetir o mesmo ritmo até o fim.'),
   dict(kind='fecho', title='Forte, mas repetível.', fs=116, qtop=480, prox='treino', q='E você: já faz treino de tiros? Conta nos comentários.'),
 ]),
 'D-C37': lambda: carousel('D-C37', 'racket', [
   dict(kind='capa', title='Slice de backhand: 3 usos.', fs=100, subtop=480, sub='Um diagrama por uso. Salve pro próximo jogo.',
        d=you(-1.0, 2.4) + adv(24.6, 8.2) + AR([(-.4, 2.6), (21.0, 8.4)], LIME) + LB(11.0, 7.4, 'BAIXO E FUNDO', LIME, .7)),
   dict(kind='diag', tag='1 · DEFESA', title='Esticado? *Slice pra ganhar tempo.*',
        d=P(-1.6, 0.6, 'VOCÊ', LIME, below=True) + adv(24.6, 7.0) + AR([(-1.0, 1.0), (21.0, 6.0)], LIME) + LB(12.0, 5.4, 'LENTO E FUNDO', LIME, .7)
          + AR([(-1.6, 1.6), (-1.6, 4.6)], GREEN, w=.14) + LB(1.6, 4.6, 'VOLTA PRO MEIO', GREEN, .6),
        body='Quando a bola te tira da quadra, o slice <b>sai mais lento</b> e te dá tempo de voltar pro meio.'),
   dict(kind='diag', tag='2 · SUBINDO', title='Subindo? *Slice paralelo.*',
        d=P(7.0, 2.6, 'VOCÊ', LIME, below=True) + adv(24.6, 5.5) + AR([(7.6, 2.6), (22.4, 2.0)], LIME) + LB(17.0, 3.6, 'QUICA BAIXO', LIME, .7)
          + AR([(7.6, 3.4), (9.8, 4.4)], GREEN, w=.14) + LB(8.0, 6.0, 'SEGUE A BOLA', GREEN, .6),
        body='O slice <b>quica baixo</b>: ele bate de baixo pra cima, e a passada costuma sair mais difícil.'),
   dict(kind='diag', tag='3 · RITMO', title='Mude *a velocidade.*',
        d=you(-1.0, 2.4) + adv(24.6, 5.5) + AR([(-.4, 2.2), (21.6, 4.6)], W_, dashed=True) + AR([(-.4, 2.8), (21.0, 6.8)], LIME) + LB(8.0, 0.8, 'TOP, TOP...', W_, .6) + LB(12.0, 7.4, '...E UM SLICE', LIME, .65),
        body='No meio de uma troca com top spin, um slice <b>muda a altura e o ritmo</b> da bola. Muita gente se atrapalha com a mudança.'),
   dict(kind='texto', tag='O BOM SLICE', big='BAIXO', bigfs=190, title='Passa baixo *e vai fundo.*',
        body='Raquete um pouco aberta, movimento <b>de cima pra baixo e pra frente</b>, terminando na direção do alvo.'),
   dict(kind='diag', tag='ERRO COMUM', tagc=RED, title='Slice *alto e curto.*',
        d=you(-1.0, 2.4) + AR([(-.4, 2.6), (15.6, 5.6)], W_, dashed=True) + LB(15.6, 4.4, 'ALTO E CURTO', W_, .6)
          + P(15.8, 7.0, 'ADV.', W_, below=True) + AR([(15.4, 6.6), (1.2, 9.2)], RED) + LB(7.0, 10.2, 'ATAQUE DELE', RED, .65),
        body='Slice que flutua e cai no meio da quadra <b>vira bola fácil</b> pra ele atacar.'),
   dict(kind='fecho', title='O slice compra tempo.', fs=120, qtop=480, q='E você: usa slice ou só top spin? Conta nos comentários.'),
 ]),
 'D-C38': lambda: carousel('D-C38', 'racket', [
   dict(kind='capa', title='Saque + 1: a bola depois do saque.', fs=104, subtop=480, sub='Um diagrama por saque. Salve pro próximo jogo.',
        d=srv_players() + AR([SRV, ABERTO], LIME) + LB(14.6, 0.6, '1. SAQUE', LIME, .62) + AR([(2.0, 5.6), (20.8, 8.2)], GREEN) + LB(10.0, 8.4, '2. A BOLA SEGUINTE', GREEN, .62)),
   dict(kind='diag', tag='SAQUE ABERTO', title='Abriu? *Bata no lado vazio.*',
        d=P(1.4, 5.2, 'VOCÊ', LIME, below=True) + P(20.0, 0.2, 'ADV.', W_, below=True) + Z(18.6, 6.2, 4.8, 3.4, GREEN, 'VAZIO', lsize=.75, lpos=(21.0, 9.2)) + AR([(2.0, 5.6), (20.8, 8.2)], LIME),
        body='O saque aberto tira ele da quadra. Na bola seguinte, <b>mire o lado oposto</b>, onde ele não está.'),
   dict(kind='diag', tag='SAQUE NO T', title='No T? *Funda num canto.*',
        d=P(0.4, 5.6, 'VOCÊ', LIME, below=True) + adv(23.2, 5.2) + AR([(1.0, 5.6), (22.0, 1.9)], LIME) + Z(19.0, 1.37, 4.77, 2.2, GREEN, 'CANTO', lsize=.6),
        body='O saque no T costuma voltar pelo meio. Aproveite e <b>mande fundo num canto</b>.'),
   dict(kind='diag', tag='SAQUE NO CORPO', title='No corpo? *Entre e ataque.*',
        d=adv(23.6, 3.2) + AR([(23.0, 3.4), (5.0, 5.0)], W_, dashed=True) + LB(14.0, 3.4, 'DEVOLUÇÃO CURTA', W_, .6)
          + P(4.2, 5.8, 'VOCÊ', LIME, below=True) + AR([(-1.0, 6.2), (3.4, 5.9)], GREEN, w=.14) + LB(0.8, 8.6, 'ENTRA NA QUADRA', GREEN, .6),
        body='Saque no corpo costuma dar devolução mais curta. <b>Entre na quadra</b> e ataque a bola.'),
   dict(kind='texto', tag='O PLANO', big='+1', bigfs=240, title='Planeje *duas bolas, não uma.*',
        body='Antes de sacar, decida <b>o saque e a bola seguinte</b>. Fica mais fácil reagir na hora.'),
   dict(kind='diag', tag='ERRO COMUM', tagc=RED, title='Devolver a bola *pra ele.*',
        d=P(1.4, 5.2, 'VOCÊ', LIME, below=True) + P(20.0, 0.2, 'ADV.', W_, below=True) + AR([(2.0, 4.8), (19.6, 1.2)], RED) + LB(10.0, 1.6, 'DE VOLTA PRA ELE', RED, .6),
        body='Sacar bem e mandar a bola seguinte <b>de volta onde ele está</b> devolve a vantagem pra ele.'),
   dict(kind='fecho', title='Saque bom pede a bola seguinte.', fs=104, qtop=560, q='E você: já pensa na bola depois do saque? Conta nos comentários.'),
 ]),
 'D-C39': lambda: carousel('D-C39', 'surf', [
   dict(kind='capa', title='Corrente de retorno: como sair.', fs=96, subtop=480, sub='Leia antes de entrar. Salve e manda pro grupo do surf.', d=sea() + rip() + rip_lab()),
   dict(kind='diag', tag='1 · RECONHEÇA', title='Onde *a onda não quebra.*', d=sea() + rip() + rip_lab(),
        body='Uma faixa com <b>menos onda quebrando</b>, água mais escura ou espuma indo pra fora costuma ser corrente puxando pro fundo. É o canal que o surfista usa pra remar pra fora.'),
   dict(kind='diag', tag='2 · NÃO BRIGUE', tagc=RED, title='Não reme *contra ela.*',
        d=sea() + rip() + surfer(26.3, 7.6, 'VOCÊ', SURF) + AR([(26.3, 8.6), (26.3, 11.6)], RED, w=.2) + X(26.3, 10.2),
        body='Remar direto pra areia, contra a corrente, <b>cansa rápido</b>. Ela costuma ser uma faixa estreita.'),
   dict(kind='diag', tag='3 · SAIA DE LADO', title='Saia *pela lateral.*',
        d=sea() + rip() + surfer(26.3, 8.8, 'VOCÊ', SURF, below=True) + AR([(25.2, 8.8), (19.6, 8.8)], SURF) + AR([(19.6, 9.2), (19.6, 12.0)], SURF, dashed=True) + LB(20.4, 11.9, 'PARALELO À PRAIA', SURF, .58),
        body='Reme <b>paralelo à praia</b> até sair da faixa. Depois volte pela área onde a onda quebra.'),
   dict(kind='diag', tag='4 · FIQUE NA PRANCHA', title='A prancha *te segura.*',
        d=sea() + rip() + surfer(26.3, 8.8, 'VOCÊ', SURF, below=True) + LB(20.6, 6.6, 'BOIA E DESCANSA', SURF, .6),
        body='Não solte a prancha: ela <b>flutua e te deixa descansar</b>. Se cansar, levante o braço e peça ajuda.'),
   dict(kind='texto', tag='ANTES DE ENTRAR', big='193', bigfs=240, title='Olhe o mar *por uns minutos.*',
        body='Da areia, procure as faixas sem onda e pergunte ao salva-vidas. Em emergência, <b>bombeiros: 193</b>.'),
   dict(kind='fecho', title='Conhecer o mar também é surf.', fs=110, qtop=560, prox='surf', q='E você: já pegou uma corrente forte? Conta nos comentários.'),
 ]),
}

# ======================= REELS =======================
def r39(only=None):  # volta depois da cruzada (3 cenas, 18,4 s, faixa do D-R35)
    S1, S2_, S3, S4, T = 2.8, 7.4, 11.8, 15.2, 18.4
    base0 = P(-1.0, 8.6, 'VOCÊ', LIME, t0=.5, below=True) + adv(23.0, 5.5, t0=.65)
    sc = [
     (S1, S2_, 'A BOLA', W_, ['Você bateu', '*cruzado.*'], 'Cruzada funda: <b>ele vai bater do canto</b>, de longe.', S1 + 1.8,
      P(-1.0, 8.6, 'VOCÊ', LIME, below=True) + AR(CRUZ, LIME, t0=S1 + .2, dur=.7) + BL(CRUZ, S1 + .2, .7)
      + P(0, 0, 'ADV.', W_, moves=[(S1, 23.0, 5.5), (S1 + .3, 23.0, 5.5), (S1 + 1.0, 22.6, 2.4)]) + LB(11.0, 4.2, 'CRUZADA', LIME, .7, t0=S1 + .8)),
     (S2_, S3, 'ERRO COMUM', RED, ['Correr até', '*o meio exato.*'], 'No meio exato, a cruzada dele <b>abre ângulo</b> e te deixa esticado.', S2_ + 1.8,
      adv(22.6, 2.4) + P(0, 0, 'VOCÊ', LIME, moves=[(S2_, -1.0, 8.6), (S2_ + .3, -1.0, 8.6), (S2_ + 1.0, -1.0, 5.5)])
      + AR([(22.0, 2.6), (5.0, 9.6)], RED, t0=S2_ + 1.1, dur=.6) + BL([(22.0, 2.6), (5.0, 9.6)], S2_ + 1.1, .6) + X(5.0, 9.6, t0=S2_ + 1.7) + LB(9.0, 10.6, 'ÂNGULO', RED, .65, t0=S2_ + 1.7)),
     (S3, S4, 'O CERTO', GREEN, ['Pare um passo', '*antes do meio.*'], 'Um pouco <b>do lado da cruzada</b>: você fica no meio das duas bolas dele.', S3 + 1.6,
      adv(22.6, 2.4) + meio_certo(S3 + .2) + P(0, 0, 'VOCÊ', LIME, moves=[(S3, -1.0, 8.6), (S3 + .3, -1.0, 8.6), (S3 + 1.0, -1.0, 6.7)])
      + AR([(22.0, 2.6), (1.0, 9.3)], W_, dashed=True, t0=S3 + 1.0, dur=.5) + AR([(22.0, 2.6), (1.0, 1.8)], W_, dashed=True, t0=S3 + 1.2, dur=.5)
      + LB(6.0, 10.4, 'CRUZADA DELE', W_, .6, t0=S3 + 1.4) + LB(6.0, 1.0, 'PARALELA DELE', W_, .6, t0=S3 + 1.6)),
    ]
    return reel('D-R39', 'racket', (['Bateu cruzado.', '*Volta pra onde?*'], 122), base0, sc, ['Depois de bater,', '*você volta pra onde?*'], T, 'D-R35', 0, only)

def r40(only=None):  # deixadinha (2 cenas, 15 s, faixa do D-R28)
    S1, S2_, S3, T = 2.6, 6.8, 11.0, 15.0
    base0 = you(-1.1, 5.5, t0=.5) + adv(24.6, 5.5, t0=.65)
    DX = [(24.0, 5.5), (9.6, 3.0)]
    sc = [
     (S1, S2_, 'A CORRIDA', GREEN, ['Saia na hora,', '*direto pra bola.*'], 'A deixadinha <b>quica duas vezes rápido</b>. Saia assim que ler a batida dele.', S1 + 1.8,
      adv(24.6, 5.5) + AR(DX, W_, dashed=True, curve=(17.0, 3.2), t0=S1 + .2, dur=.8) + BL(DX, S1 + .2, .8, curve=(17.0, 3.2)) + LB(9.6, 1.8, 'CURTINHA', W_, .65, t0=S1 + .9)
      + P(0, 0, 'VOCÊ', LIME, moves=[(S1, -1.1, 5.5), (S1 + .4, -1.1, 5.5), (S1 + 1.5, 8.2, 3.6)])),
     (S2_, S3, 'A RESPOSTA', LIME, ['Curta e cruzada', '*ou funda e paralela.*'], 'Chegou baixo? <b>Curta e cruzada</b>. Chegou bem? <b>Funda e paralela</b>, e fique na rede.', S2_ + 1.8,
      P(8.2, 3.4, 'VOCÊ', LIME, below=True) + adv(24.6, 5.5) + AR([(8.8, 3.6), (15.4, 9.0)], LIME, t0=S2_ + .3, dur=.6) + LB(15.4, 10.2, 'CURTA E CRUZADA', LIME, .6, t0=S2_ + .8)
      + AR([(8.8, 3.2), (22.4, 2.0)], GREEN, dashed=True, t0=S2_ + 1.1, dur=.6) + LB(19.0, 0.8, 'FUNDA E PARALELA', GREEN, .6, t0=S2_ + 1.6)),
    ]
    return reel('D-R40', 'racket', (['Ele deu uma', '*deixadinha?*'], 128), base0, sc, ['Deixadinha', '*te pega?*'], T, 'D-R28', 0, only)

def r41(only=None):  # forehand invertido (2 cenas, 15 s, faixa do D-R29)
    S1, S2_, S3, T = 2.6, 6.8, 11.0, 15.0
    base0 = you(-1.1, 5.5, t0=.5) + adv(24.6, 5.5, t0=.65)
    IN = [(24.0, 5.5), (1.0, 4.0)]; OUT_ = [(-.4, 3.0), (21.6, 8.6)]
    sc = [
     (S1, S2_, 'QUANDO', GREEN, ['Bola lenta', '*no seu backhand.*'], 'No meio ou do lado do backhand, sem pressa: <b>dá tempo de contornar</b> e bater de forehand.', S1 + 1.8,
      adv(24.6, 5.5) + AR(IN, W_, dashed=True, t0=S1 + .2, dur=.9) + BL(IN, S1 + .2, .9) + LB(12.0, 3.8, 'LENTA NO MEIO', W_, .65, t0=S1 + .9)
      + P(0, 0, 'VOCÊ', LIME, moves=[(S1, -1.1, 5.5), (S1 + .5, -1.1, 5.5), (S1 + 1.4, -1.0, 2.8)]) + LB(2.8, 7.0, 'CONTORNA', GREEN, .6, t0=S1 + 1.4)),
     (S2_, S3, 'PRA ONDE', LIME, ['Invertido,', '*no backhand dele.*'], 'Do canto, o forehand <b>cruza pro backhand dele</b>. Depois, volte rápido pro meio.', S2_ + 1.8,
      P(-1.0, 2.8, 'VOCÊ', LIME, below=True) + P(0, 0, 'ADV.', W_, moves=[(S2_, 24.6, 5.5), (S2_ + .6, 24.6, 5.5), (S2_ + 1.3, 24.2, 7.8)])
      + AR(OUT_, LIME, t0=S2_ + .3, dur=.7) + BL(OUT_, S2_ + .3, .7) + LB(15.0, 9.9, 'NO BACKHAND DELE', LIME, .62, t0=S2_ + 1.0)
      + Z(-2.4, 6.6, 3.4, 3.0, RED, 'VOLTE RÁPIDO', t0=S2_ + 1.6, lsize=.55, lpos=(0.9, 10.3))),
    ]
    return reel('D-R41', 'racket', (['Bola no', '*seu backhand?*'], 128), base0, sc, ['Você contorna', '*o backhand?*'], T, 'D-R29', 0, only)

RE = {'D-R39': r39, 'D-R40': r40, 'D-R41': r41}

if __name__ == '__main__':
    what = sys.argv[1]; ids = sys.argv[2].split(',') if len(sys.argv) > 2 else None
    reg = {'stories': ST, 'carrosseis': CA, 'reels': RE}[what]
    for k, f in reg.items():
        if ids and k not in ids: continue
        f(); print('ok', k, flush=True)

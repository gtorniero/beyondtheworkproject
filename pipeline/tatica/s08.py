"""S08 · SPORT DNA (qua 30/12 a ter 05/01): semana-modelo do briefing do Growth (16/12), estilo aprovado pelo Gui na prova de conceito.
Uso: python3 s08.py stories|carrosseis|reels [IDs]"""
import sys
import court as C
from court import player as P, arrow as AR, ball as BL, zone as Z, xmark as X, label as LB
from kit import story, carousel, reel, scale, week, sea, pace, PEAK, GREEN, RED, LIME, INK
SURF, RUN = '#6CCFF6', '#FF8A3D'
W_ = '#FFFFFF'
you = lambda x=-1.1, y=2.4, **k: P(x, y, 'VOCÊ', LIME, **k)
adv = lambda x=25.0, y=5.5, **k: P(x, y, 'ADV.', W_, **k)
SRV = (-.3, 6.2); T_ = (17.9, 5.2); CORPO = (17.8, 3.0); ABERTO = (17.6, 1.6)
def saques(sel=('T', 'CORPO', 'ABERTO'), cor=LIME):
    s = ''
    if 'ABERTO' in sel: s += AR([SRV, ABERTO], cor) + LB(18.7, 1.95, 'ABERTO', cor, .65, anchor='start')
    if 'CORPO' in sel: s += AR([SRV, CORPO], cor) + LB(18.7, 3.85, 'CORPO', cor, .65, anchor='start')
    if 'T' in sel: s += AR([SRV, T_], cor) + LB(18.7, 5.95, 'NO T', cor, .65, anchor='start')
    return s
srv_players = lambda: P(-1.0, 6.2, 'VOCÊ', LIME) + P(23.6, 3.4, 'ADV.', W_, below=True)

def surfer(x, y, lab, cor=SURF, below=False): return P(x, y, lab, cor, below=below)

# ======================= STORIES =======================
ST = {
 'D-S53': lambda: story('D-S53', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Ele devolveu bem os seus 3 últimos saques abertos. *O próximo vai:*',
    srv_players() + AR([SRV, ABERTO], LIME) + AR([SRV, (17.5, 1.9)], LIME) + AR([SRV, (17.7, 1.75)], LIME) + LB(18.7, 1.95, '3× ABERTO', LIME, .65, anchor='start')
      + AR([(23.0, 3.6), (2.0, 8.4)], W_, dashed=True) + LB(8.0, 8.7, 'DEVOLVEU BEM', W_, .65),
    ['Aberto de novo', 'No T ou no corpo'], 1, 'B: *troque o lugar.*',
    srv_players() + saques(),
    'Quem repete o saque fica previsível. <b>Alterne aberto, T e corpo</b>, e guarde o que mais funciona pro ponto importante.',
    'No feed, 12h30: *os 3 saques* e quando usar cada um.'),
 'D-S54': lambda: story('D-S54', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Contra alguém que joga melhor, *você tenta:*',
    you(-1.1, 4.4) + adv(25.0, 7.6) + AR([(-.4, 4.4), (21.5, 7.6)], W_) + AR([(24.4, 7.2), (.8, 3.4)], W_, dashed=True) + LB(11.9, 3.3, 'BOLA RÁPIDA E RETA = RITMO DELE', W_, .65),
    ['Ganhar o ponto rápido', 'Fazer ele jogar mais uma bola'], 1, 'B: *mais uma bola.*',
    you(-1.1, 5.0) + adv(25.0, 5.5) + Z(18.3, 3.4, 5.4, 4.2, GREEN, 'FUNDO E NO MEIO', lsize=.62) + AR([(-.4, 5.0), (21.0, 5.4)], LIME) + LB(9.0, 4.3, 'ALTA E FUNDA', LIME, .65),
    'Ele gosta de ritmo. <b>Varie altura e velocidade, jogue fundo e no meio</b>, e deixe o erro vir dele.',
    'Hoje, 19h45: *o reel completo* de como jogar contra quem joga melhor.'),
 'D-S56': lambda: story('D-S56', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Veio uma cruzada rápida e funda. *Você devolve:*',
    you(-1.1, 2.4) + adv(25.0, 8.6) + AR([(24.2, 8.6), (.2, 2.6)], W_, dashed=True) + LB(16.5, 8.9, 'RÁPIDA E FUNDA', W_, .7),
    ['Cruzada', 'Paralela'], 0, 'A: *cruzada.*',
    you(-1.1, 2.4) + adv(25.0, 8.6) + AR([(-.4, 2.4), (21.8, 8.6)], LIME) + LB(8, 6.6, 'CRUZADA', LIME, .8)
      + AR([(-.4, 2.4), (11.5, 2.4)], RED, head=False) + X(11.5, 2.4) + LB(5.2, 1.05, 'PARALELA', RED, .7),
    'Mudar a direção de uma bola rápida é onde mais se erra. <b>Devolva cruzada</b> e espere a bola boa pra ir na paralela.',
    'No feed, 12h30: *o guia cruzada x paralela.* Salve.'),
 'D-S57': lambda: story('D-S57', 'racket', 'ENQUETE · O SEU JOGO',
    'Você joga mais *no fundo ou na rede?*',
    Z(-1.6, C.SGL, 6.9, C.W - 2 * C.SGL, GREEN, 'FUNDO', lsize=.9) + Z(7.9, C.SGL, C.NET - 7.9, C.W - 2 * C.SGL, LIME, 'REDE', lsize=.9) + adv(25.0, 5.5),
    ['No fundo de quadra', 'Perto da rede'], None, 'Cada estilo *pede uma raquete.*',
    Z(-1.6, C.SGL, 6.9, C.W - 2 * C.SGL, GREEN, 'ESTABILIDADE', lsize=.72) + Z(7.9, C.SGL, C.NET - 7.9, C.W - 2 * C.SGL, LIME, 'MANEJO', lsize=.72) + adv(25.0, 5.5),
    '<b>No fundo</b>, com golpe longo, costuma pesar a estabilidade e o controle. <b>Na rede</b>, costuma ajudar o equilíbrio mais perto do cabo: a raquete vira mais rápido no voleio.',
    'O RACKET DNA cruza *o seu jeito de jogar* com 183 raquetes medidas.'),
 'D-S58': lambda: story('D-S58', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Sua bola saiu curta, no meio da quadra. *E agora?*',
    you(-1.1, 4.0) + adv(25.0, 5.5) + AR([(-.4, 4.0), (14.6, 4.5)], LIME) + LB(7.6, 3.3, 'SUA BOLA: CURTA', LIME, .7),
    ['Subo na rede', 'Fico no fundo'], 1, 'B: *fica no fundo.*',
    P(9.6, 4.6, 'VOCÊ', LIME, below=True) + adv(16.6, 4.4) + AR([(16.2, 4.8), (1.0, 9.2)], RED, dashed=True) + LB(6.0, 10.5, 'PASSADA', RED, .7)
      + AR([(16.2, 4.0), (1.4, 3.4)], RED, dashed=True) + LB(4.5, 2.8, 'LOB', RED, .7),
    'Subir depois de uma bola curta sua dá <b>tempo e ângulo</b> pra ele. Suba depois de uma bola <b>funda e forte</b>.',
    'Hoje, 19h45: *quando subir na rede*, no reel.'),
 'D-S55': lambda: story('D-S55', 'run', 'ENQUETE · DICA DE CORRIDA',
    'Primeira corrida do ano. *Qual ritmo?*',
    scale(None, acc=RUN),
    ['Forte, pra começar bem', 'Leve, dá pra conversar'], 1, 'B: *leve.*',
    scale(3, acc=RUN) + f'<text x="9.6" y="3.6" text-anchor="middle" font-family="JB" font-weight="700" font-size=".8" fill="#3DDC84">DÁ PRA CONVERSAR</text>',
    '<b>Teste da conversa:</b> se dá pra falar frases inteiras correndo, o ritmo é leve. A maior parte dos treinos da semana costuma ser assim.',
    'Hoje, 19h45: *como dividir* a semana de treino.'),
 'D-S59': lambda: story('D-S59', 'surf', 'ENQUETE · DICA DE SURF',
    'Chegou na praia. *Você:*',
    sea() + surfer(6.0, 13.2, 'VOCÊ', SURF, below=False),
    ['Entra direto', 'Olha o mar uns minutos'], 1, 'B: *olha o mar antes.*',
    sea() + AR([(26.3, 11.8), (26.3, 3.2)], SURF) + LB(26.3, 2.6, 'VOLTA', SURF, .6) + surfer(11.4, 4.4, '', W_) + surfer(14.6, 4.6, '', W_)
      + LB(PEAK[0], 3.4, 'ONDE QUEBRA', SURF, .62) + LB(6.0, 11.7, 'A SÉRIE', W_, .62),
    'Veja <b>onde a onda quebra</b>, de quanto em quanto tempo vem a série e <b>por onde o pessoal volta</b> pro outside.',
    'No feed, 12h30: *quem tem a vez* na onda.'),
 'D-S60': lambda: story('D-S60', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Ele subiu na rede e você está esticado, fora da quadra. *Você:*',
    P(-0.9, 10.3, 'VOCÊ', LIME, below=True) + P(13.6, 5.0, 'ADV.', W_) + AR([(20.5, 3.0), (1.0, 9.8)], W_, dashed=True) + LB(15.0, 2.4, 'BOLA ABERTA', W_, .65),
    ['Tento a passada', 'Jogo o lob alto'], 1, 'B: *lob alto e fundo.*',
    P(-0.9, 10.3, 'VOCÊ', LIME, below=True) + P(13.6, 5.0, 'ADV.', W_) + AR([(-.2, 10.0), (21.8, 5.0)], LIME, dashed=True) + LB(12.0, 9.0, 'ALTO E FUNDO', LIME, .7)
      + AR([(-.9, 9.0), (-.9, 6.2)], GREEN, w=.16) + LB(2.4, 7.0, 'TEMPO PRA VOLTAR', GREEN, .6),
    'Esticado e fora da quadra, a passada costuma sair fraca. <b>O lob alto e fundo te dá tempo de voltar pro meio.</b>',
    'Defender bem também *é tática.*'),
 'D-S61': lambda: story('D-S61', 'surf', 'ENQUETE · DICA DE SURF',
    'Veio a série. *Em qual onda você entra?*',
    sea() + LB(21.4, 7.9, '1ª', W_, .7) + '<path d="M3,6.3 Q8,5.7 13,3.9 Q18,5.5 22.6,6.1" fill="none" stroke="#fff" stroke-width=".12" stroke-dasharray=".3 .25" opacity=".8"/>' + LB(21.4, 5.5, '2ª', W_, .7)
      + '<path d="M3,3.9 Q8,3.4 13,1.8 Q18,3.2 22.6,3.7" fill="none" stroke="#fff" stroke-width=".1" stroke-dasharray=".3 .25" opacity=".6"/>' + LB(21.4, 3.1, '3ª', W_, .7) + surfer(7.0, 11.6, 'VOCÊ', SURF),
    ['A primeira onda', 'A segunda ou a terceira'], 1, 'B: *deixa a primeira passar.*',
    sea() + '<path d="M3,6.3 Q8,5.7 13,3.9 Q18,5.5 22.6,6.1" fill="none" stroke="#6CCFF6" stroke-width=".18"/>' + LB(18.6, 4.6, 'MELHOR ONDA', SURF, .62) + surfer(11.5, 2.4, 'VOCÊ', SURF) + X(13.0, 7.3, t0=None),
    'A primeira onda da série costuma ser a menor. E quem entra nela pode <b>ficar no caminho das outras</b> que vêm atrás.',
    'Ler a série *vale mais que remar muito.*'),
 'D-S62': lambda: story('D-S62', 'run', 'ENQUETE · DICA DE CORRIDA',
    'Treinou forte ontem. *Hoje você:*',
    week([(6.0, 'forte', 'ONTEM: FORTE'), (0.6, 'off', 'HOJE?'), (0, 'off', ''), (0, 'off', ''), (0, 'off', ''), (0, 'off', ''), (0, 'off', '')], acc=RUN),
    ['Treina forte de novo', 'Corre leve ou descansa'], 1, 'B: *leve ou descanso.*',
    week([(6.0, 'forte', 'FORTE'), (3.4, 'leve', 'LEVE'), (0, 'off', 'DESCANSO'), (6.0, 'forte', 'FORTE'), (3.4, 'leve', 'LEVE'), (0, 'off', ''), (0, 'off', '')], acc=RUN),
    'Depois de um dia forte, o normal é <b>um dia leve ou de folga</b>. O corpo costuma evoluir no descanso entre um treino forte e outro.',
    'Treino leve *também é treino.*'),
 'D-S63': lambda: story('D-S63', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Ele está bem atrás da linha de base. *Você joga:*',
    you(-1.1, 5.5) + P(25.5, 5.5, 'ADV.', W_) + LB(23.0, 3.9, 'LÁ ATRÁS', W_, .65),
    ['Funda, de novo', 'Uma curtinha'], 1, 'B: *a curta.*',
    you(-1.1, 5.5) + P(25.5, 5.5, 'ADV.', W_) + AR([(-.4, 5.5), (14.0, 4.2)], LIME, dashed=True) + LB(14.4, 3.3, 'CURTA', LIME, .7)
      + AR([(24.8, 6.0), (16.2, 5.0)], W_, dashed=True, w=.12) + LB(21.0, 7.2, 'CORRE MUITO', W_, .62),
    'Com ele lá atrás, <b>a curta costuma funcionar</b>: a bola morre antes de ele chegar. Com ele em cima da linha, é presente.',
    'Variar a altura e o ritmo *também é tática.*'),
 'D-S64': lambda: story('D-S64', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Perdeu dois games seguidos. *Você:*',
    you(-1.1, 5.5) + adv(25.0, 5.5) + X(24.0, 0.6) + X(11.7, 3.0) + X(24.2, 10.4) + LB(12.0, 9.0, 'ERROS', RED, .7),
    ['Muda tudo e arrisca mais', 'Volta pro básico'], 1, 'B: *volta pro básico.*',
    you(-1.1, 5.5) + adv(25.0, 5.5) + Z(18.3, 3.4, 5.4, 4.2, GREEN, 'FUNDO E NO MEIO', lsize=.6) + AR([(-.4, 5.5), (21.0, 5.5)], LIME),
    '<b>Primeiro saque dentro, bola funda no meio</b> e uma mudança de cada vez. Arriscar tudo de uma vez costuma aumentar o erro.',
    'Cabeça fria *também ganha ponto.*'),
 'D-S65': lambda: story('D-S65', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Break point a seu favor. *Você:*',
    you(-1.1, 5.5) + adv(25.0, 5.5) + AR([(-.4, 5.5), (23.0, 1.5)], LIME, dashed=True) + LB(20.0, 0.95, 'NA LINHA?', LIME, .65),
    ['Arrisca a linha', 'Bola dentro, com margem'], 1, 'B: *bola dentro.*',
    you(-1.1, 5.5) + adv(25.0, 5.5) + f'<rect x="{C.NET + 1}" y="{C.SGL + 1}" width="{C.L - C.NET - 2}" height="{C.W - 2 * C.SGL - 2}" rx=".3" fill="{GREEN}" fill-opacity=".2" stroke="{GREEN}" stroke-width=".1" stroke-dasharray=".3 .2"/>'
      + LB(17.8, 5.75, 'COM MARGEM', GREEN, .7) + AR([(-.4, 5.5), (21.0, 4.0)], LIME),
    'No ponto importante, <b>quem erra menos costuma ganhar</b>. Coloque a bola em jogo e deixe ele ter que acertar.',
    'O ponto importante *se joga com margem.*'),
 'D-S66': lambda: story('D-S66', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Chegou na quadra. *Você:*',
    you(-1.1, 5.5) + adv(25.0, 5.5) + LB(11.9, 9.0, 'PRIMEIRO PONTO?', W_, .7),
    ['Já começa valendo', 'Bate bola 5 minutos antes'], 1, 'B: *bate bola antes.*',
    you(-1.1, 5.5) + adv(25.0, 5.5) + AR([(-.4, 5.2), (21.5, 5.6)], LIME) + AR([(24.4, 6.0), (.8, 5.8)], W_, dashed=True) + LB(11.9, 3.4, 'BATE-BOLA NO MEIO', LIME, .7),
    'Os primeiros games costumam sair melhores quando <b>você já achou o tempo da bola</b> antes de valer ponto. Começa no meio, devagar, e vai abrindo.',
    'Entrar no ritmo *também é tática.*'),
}

# ======================= CARROSSÉIS =======================
CA = {
 'D-C25': lambda: carousel('D-C25', 'racket', [
   dict(kind='capa', title='Os 3 saques e quando usar cada um.', fs=100, subtop=480, sub='Um diagrama por saque. Salve pro próximo jogo.', d=srv_players() + saques()),
   dict(kind='diag', tag='NO T', title='Pelo meio, onde a *rede é mais baixa.*', d=srv_players() + saques(('T',)),
        body='Passa pela parte mais baixa da rede e <b>tira o ângulo da devolução</b>. Bom pra começar o ponto na frente.'),
   dict(kind='diag', tag='NO CORPO', title='Na direção *de quem devolve.*', d=srv_players() + saques(('CORPO',)),
        body='A bola vem em cima dele e <b>tira o espaço pra armar o golpe</b>. Bom contra quem devolve forte quando tem espaço.'),
   dict(kind='diag', tag='ABERTO', title='Puxa ele *pra fora da quadra.*', d=srv_players() + saques(('ABERTO',)) + Z(18.3, 5.6, 5.4, 4.0, GREEN, 'QUADRA ABERTA', lsize=.62),
        body='Ele sai pela lateral e <b>abre espaço pra sua próxima bola</b>, no lado oposto.'),
   dict(kind='texto', tag='QUANDO VARIAR', big='1·2·3', title='Repetiu e ele acertou? *Troque.*',
        body='Quem repete o saque fica previsível. <b>Variar o lugar costuma render mais do que só bater mais forte.</b>'),
   dict(kind='texto', tag='2º SAQUE', big='2º', title='Segurança *antes de velocidade.*',
        body='Com efeito, a bola passa alta sobre a rede e desce dentro. <b>Escolha o lugar, não a força.</b>'),
   dict(kind='fecho', title='Mire em 3 lugares, não em 1.', fs=104, qtop=600, q='E você: qual é o seu saque de confiança? Conta nos comentários.'),
 ]),
 'D-C26': lambda: carousel('D-C26', 'surf', [
   dict(kind='capa', title='Quem tem a vez na onda?', fs=140, subtop=470, sub='5 regras do pico. Salve e mande pro seu grupo do surf.', d=sea() + surfer(12.3, 5.0, 'A', SURF) + surfer(18.6, 6.4, 'B', W_)),
   dict(kind='diag', tag='1 · PREFERÊNCIA', title='Quem está *mais perto do pico.*', d=sea() + surfer(12.3, 5.0, 'A', SURF) + surfer(18.6, 6.4, 'B', W_) + AR([(13.4, 6.9), (21.0, 8.9)], W_, dashed=True) + LB(17.5, 10.9, 'A ONDA QUEBRA PRA CÁ', W_, .6) + LB(12.3, 2.6, 'A VEZ É DO A', SURF, .7),
        body='A vez é de quem está <b>mais perto de onde a onda começa a quebrar</b>. O resto espera a próxima.'),
   dict(kind='diag', tag='2 · NÃO RABEIE', title='Tem alguém na onda? *Ela é dele.*', tagc=RED, d=sea() + AR([(13.0, 7.1), (20.6, 9.2)], SURF) + surfer(13.0, 7.1, 'A', SURF) + surfer(18.4, 7.2, 'B', W_) + X(18.4, 8.6),
        body='Entrar na frente de quem já está surfando, mais perto do pico, é a <b>rabeada</b>. Atrapalha os dois e pode machucar.'),
   dict(kind='diag', tag='3 · NÃO FURE A FILA', title='Furar a fila *pra ganhar a vez.*', tagc=RED, d=sea() + surfer(11.0, 4.6, '', W_) + surfer(13.0, 4.3, '', W_) + surfer(15.0, 4.7, '', W_) + AR([(19.5, 6.0), (13.2, 5.6)], RED, dashed=True, curve=(16.5, 7.4)) + X(14.0, 6.4) + LB(19.5, 5.2, 'FURANDO A FILA', RED, .6),
        body='Quem chegou depois espera a vez. <b>Remar em volta de quem está esperando</b> pra pegar a próxima não vale.'),
   dict(kind='diag', tag='4 · VOLTE PELO CANAL', title='Pra voltar, *onde não quebra.*', d=sea() + AR([(26.2, 11.8), (26.2, 3.0)], SURF) + LB(26.2, 2.4, 'VOLTA', SURF, .6) + AR([(14.0, 11.8), (14.0, 7.4)], RED, dashed=True, head=False) + X(14.0, 7.4) + LB(16.4, 11.6, 'PELO MEIO', RED, .6),
        body='Use o <b>canal</b>, onde a onda não quebra. Remar pelo meio da onda atrapalha quem está surfando e cansa mais.'),
   dict(kind='diag', tag='5 · SEGURE A PRANCHA', title='Veio a série? *Não solte.*', d=sea() + surfer(13.0, 8.6, 'VOCÊ', SURF) + surfer(13.0, 11.4, 'OUTRO', W_, below=True) + Z(11.6, 9.4, 2.8, 1.2, RED, '', lsize=.5),
        body='Passe por baixo da onda <b>segurando a prancha</b>. Solta, ela pode machucar outro surfista.'),
   dict(kind='fecho', title='Menos ondas, mas as suas.', fs=124, qtop=520, prox='surf', q='Qual dessas regras mais falta no seu pico? Conta nos comentários.'),
 ]),
 'D-C27': lambda: carousel('D-C27', 'racket', [
   dict(kind='capa', title='Devolução de saque: onde ficar?', fs=100, subtop=480, sub='Um diagrama por situação. Salve pro próximo jogo.',
        d=P(24.8, 4.8, 'ADV.', W_) + AR([(24.1, 4.8), (7.0, 8.8)], W_) + you(-0.9, 8.0)),
   dict(kind='diag', tag='SAQUE FORTE', title='Um passo *atrás da linha.*', d=P(24.8, 4.8, 'ADV.', W_) + AR([(24.1, 4.8), (6.6, 8.4)], W_) + LB(17.0, 7.8, 'RÁPIDO', W_, .65) + Z(-2.4, 6.4, 2.2, 2.6, GREEN, 'AQUI', lsize=.55) + you(-1.3, 7.6),
        body='Contra saque forte, ficar <b>um pouco atrás da linha</b> costuma dar mais tempo pra preparar o golpe.'),
   dict(kind='diag', tag='SAQUE FRACO', title='Entre *na quadra.*', d=P(24.8, 4.8, 'ADV.', W_) + AR([(24.1, 4.8), (8.6, 7.2)], W_, dashed=True) + LB(17.0, 7.4, 'LENTO', W_, .65) + Z(0.2, 6.2, 3.0, 2.8, GREEN, 'AQUI', lsize=.55) + you(1.6, 7.6),
        body='No segundo saque ou no saque lento, <b>um passo pra dentro</b> tira tempo de quem sacou e deixa você atacar.'),
   dict(kind='diag', tag='NA LARGURA', title='No meio dos *dois saques.*', d=P(24.8, 4.8, 'ADV.', W_) + AR([(24.1, 4.8), (6.2, 5.8)], W_, dashed=True) + LB(8.6, 5.1, 'NO T', W_, .6) + AR([(24.1, 4.8), (6.2, 9.3)], W_, dashed=True) + LB(8.6, 10.4, 'ABERTO', W_, .6) + you(-0.9, 7.6) + LB(2.6, 8.9, 'NO MEIO', GREEN, .6),
        body='Fique <b>no meio entre o saque no T e o aberto</b>. Assim você alcança os dois sem adivinhar.'),
   dict(kind='diag', tag='PRA ONDE DEVOLVER', title='Fundo *e no meio.*', d=P(24.8, 4.8, 'ADV.', W_) + Z(18.3, 3.4, 5.4, 4.2, GREEN, 'FUNDO E NO MEIO', lsize=.6) + AR([(-.4, 7.6), (21.0, 5.6)], LIME) + you(-0.9, 7.6),
        body='Na dúvida, <b>devolva fundo e no meio</b>: tira o ângulo de quem sacou e coloca a bola em jogo.'),
   dict(kind='diag', tag='ERRO COMUM', tagc=RED, title='Querer o winner *na devolução.*', d=P(24.8, 4.8, 'ADV.', W_) + AR([(-.4, 7.6), (23.8, 10.4)], RED) + X(23.8, 10.4) + AR([(-.4, 7.6), (11.6, 1.6)], RED, head=False) + X(11.6, 1.6) + you(-0.9, 7.6),
        body='A devolução começa o ponto, não termina. <b>Bola dentro primeiro</b>, ataque depois.'),
   dict(kind='fecho', title='Devolver bem já é meio caminho.', fs=104, qtop=600, q='E você: devolve atrás ou em cima da linha? Conta nos comentários.'),
 ]),
 'D-C28': lambda: carousel('D-C28', 'racket', [
   dict(kind='capa', title='Duplas: onde ficar e quem pega a bola.', fs=100, subtop=480, sub='Um diagrama por situação. Manda pro seu parceiro de dupla.',
        d=P(-0.9, 7.6, 'VOCÊ', LIME) + P(8.6, 3.2, 'PARCEIRO', LIME) + P(24.8, 3.2, 'ADV.', W_) + P(15.2, 7.6, 'ADV.', W_)),
   dict(kind='diag', tag='NO SAQUE', title='Um no fundo, *um na rede.*', d=P(-0.9, 7.6, 'SACA', LIME) + P(8.6, 3.2, 'NA REDE', LIME) + AR([(-.3, 7.6), (17.6, 2.6)], LIME, dashed=True) + P(24.8, 3.2, 'ADV.', W_) + P(15.2, 7.6, 'ADV.', W_),
        body='Quem saca fica no fundo e o parceiro fica <b>na rede, do outro lado</b>. É a formação mais comum no tênis amador.'),
   dict(kind='diag', tag='JUNTOS', title='Andem *como uma corda.*', d=P(4.0, 3.6, 'A', LIME) + P(4.0, 8.0, 'B', LIME) + '<line x1="4.6" y1="3.6" x2="4.6" y2="8.0" stroke="#DDF247" stroke-width=".12" stroke-dasharray=".3 .2"/>' + AR([(5.6, 3.0), (5.6, 1.0)], GREEN, w=.16) + AR([(5.6, 7.4), (5.6, 5.4)], GREEN, w=.16) + LB(8.6, 2.4, 'A BOLA FOI PRA CÁ', GREEN, .62),
        body='Pensem como se estivessem <b>ligados por uma corda</b>: a bola foi pra um lado, os dois andam pra esse lado. Sem buraco no meio.'),
   dict(kind='diag', tag='A BOLA DO MEIO', title='Combine *antes do jogo.*', d=P(4.0, 3.2, 'A', LIME) + P(4.0, 8.0, 'B', LIME) + AR([(23.0, 5.6), (5.4, 5.6)], W_, dashed=True) + LB(10.0, 6.8, 'QUEM PEGA?', W_, .7) + LB(4.0, 1.4, 'FOREHAND NO MEIO', GREEN, .55),
        body='Uma regra comum: <b>pega quem está com o forehand no meio</b>. O que importa é combinar antes, pra ninguém ficar olhando o outro.'),
   dict(kind='texto', tag='FALA!', big='MINHA!', bigfs=150, title='Quem vai, *avisa.*',
        body='"Minha!", "Sua!", "Troca!". Uma palavra antes da bola chegar evita as duas raquetes no mesmo lugar e a bola passando no meio.'),
   dict(kind='diag', tag='ERRO COMUM', tagc=RED, title='Ficar no meio *da quadra.*', d=Z(1.4, C.SGL - 1.37, 4.0, C.W, RED, 'TERRA DE NINGUÉM', lsize=.55, lpos=(3.4, 5.7)) + P(3.4, 3.4, 'A', LIME) + P(3.4, 7.6, 'B', LIME) + AR([(23.0, 6.0), (3.0, 9.2)], W_, dashed=True) + LB(13.0, 9.0, 'BOLA NO PÉ', W_, .62),
        body='Entre a linha de saque e a de fundo, a bola costuma <b>cair no pé</b>. Ou rede, ou fundo: escolham e vão juntos.'),
   dict(kind='fecho', title='Dupla boa joga junto.', fs=118, qtop=560, q='E você: joga mais simples ou duplas? Conta nos comentários.'),
 ]),
 'D-C29': lambda: carousel('D-C29', 'run', [
   dict(kind='capa', title='Prova: largue mais devagar.', fs=120, subtop=470, sub='O erro mais comum dos primeiros quilômetros.',
        d=pace([([300, 305, 312, 320, 328, 336, 342, 348, 352, 356], RED, 'LARGOU RÁPIDO'), ([322, 321, 320, 320, 319, 318, 317, 316, 314, 310], GREEN, 'LARGOU NO RITMO')])),
   dict(kind='diag', tag='A LARGADA ENGANA', tagc=RUN, title='Adrenalina *acelera.*', d=pace([([300, 305, 312, 320, 328, 336, 342, 348, 352, 356], RED, 'LARGOU RÁPIDO')]),
        body='Com a multidão e a empolgação, os primeiros quilômetros <b>costumam sair mais rápidos</b> do que o ritmo que você treinou.'),
   dict(kind='diag', tag='ERRO COMUM', tagc=RED, title='A conta *chega no fim.*', d=pace([([300, 305, 312, 320, 328, 336, 342, 348, 352, 356], RED, 'PERDEU NO FIM')]),
        body='Quem sai acima do ritmo costuma <b>perder no fim mais tempo</b> do que ganhou no começo.'),
   dict(kind='diag', tag='O QUE FAZER', tagc=GREEN, title='Ritmo igual, *ou terminando melhor.*', d=pace([([322, 321, 320, 320, 319, 318, 317, 316, 314, 310], GREEN, 'TERMINOU MAIS FORTE')]),
        body='Ritmo constante ou o fim <b>um pouco mais rápido que o começo</b> costuma render o melhor tempo e a prova mais gostosa.'),
   dict(kind='texto', tag='1º QUILÔMETRO', big='1º KM', bigfs=150, title='Segure *no ritmo de treino.*',
        body='No primeiro quilômetro, corra no ritmo que você treinou, não no da emoção. <b>Confira o relógio cedo</b> e ajuste nos primeiros km.'),
   dict(kind='texto', tag='DEPOIS DA METADE', big='½', title='Sobrou perna? *Aí acelera.*',
        body='Da metade pra frente, se estiver bem, aumente aos poucos. Ultrapassar no fim <b>é melhor do que ser ultrapassado</b>.'),
   dict(kind='fecho', title='Prova boa se ganha no fim.', fs=116, qtop=560, prox='treino', q='E você: costuma largar rápido demais? Conta nos comentários.'),
 ]),
}

# ======================= REELS =======================
def r31(only=None):  # T3 · contra quem joga melhor
    S1, S2, S3, S4, T = 2.8, 7.4, 11.8, 15.2, 18.3
    base0 = you(-1.1, 5.0, t0=.5) + adv(25.0, 5.5, t0=.65)
    sc = [
     (S1, S2, 'O QUE ELE QUER', W_, ['Ele gosta', 'de *ritmo.*'], 'Bola <b>rápida e reta</b>, na altura certa, é a que ele mais gosta de bater.', S1 + 1.6,
      you(-1.1, 5.0) + adv(25.0, 5.5)
      + AR([(-.4, 4.8), (21.5, 6.4)], W_, t0=S1 + .2, dur=.45) + BL([(-.4, 4.8), (21.5, 6.4)], S1 + .2, .45)
      + AR([(24.4, 6.0), (.6, 4.0)], W_, t0=S1 + .8, dur=.45) + BL([(24.4, 6.0), (.6, 4.0)], S1 + .8, .45)
      + AR([(-.4, 4.2), (21.8, 3.6)], W_, t0=S1 + 1.4, dur=.45) + BL([(-.4, 4.2), (21.8, 3.6)], S1 + 1.4, .45)
      + LB(11.9, 10.4, 'BOLA RÁPIDA E RETA = RITMO DELE', W_, .7, t0=S1 + 1.9)),
     (S2, S3, 'O QUE FAZER', GREEN, ['Tire o *ritmo*', '*dele.*'], 'Varie <b>altura e velocidade</b> e jogue <b>fundo, no meio</b>. Ele vai ter que criar o ponto.', S2 + 1.8,
      you(-1.1, 5.0) + adv(25.0, 5.5) + Z(18.3, 3.4, 5.4, 4.2, GREEN, 'FUNDO E NO MEIO', t0=S2 + .3, lsize=.66)
      + AR([(-.4, 5.0), (21.0, 5.4)], LIME, t0=S2 + .7, dur=.9) + BL([(-.4, 5.0), (21.0, 5.4)], S2 + .7, .9, r=.38) + LB(9.0, 4.3, 'ALTA E FUNDA', LIME, .7, t0=S2 + 1.2)
      + AR([(-.4, 5.4), (20.6, 6.3)], LIME, dashed=True, t0=S2 + 2.2, dur=.6) + LB(9.0, 7.4, 'MAIS LENTA', LIME, .7, t0=S2 + 2.6)),
     (S3, S4, 'ERRO COMUM', RED, ['Arriscar a linha', '*cedo demais.*'], 'Faça ele <b>jogar mais uma bola</b>. Contra quem joga melhor, o erro costuma vir de quem força.', S3 + 1.4,
      you(-1.1, 5.0) + adv(25.0, 5.5)
      + AR([(-.4, 5.0), (22.5, 0.5)], RED, t0=S3 + .3, dur=.5) + BL([(-.4, 5.0), (22.5, 0.5)], S3 + .3, .5) + X(22.5, 0.5, t0=S3 + .8) + LB(18.0, 2.9, 'FORA', RED, .75, t0=S3 + .9)),
    ]
    return reel('D-R31', 'racket', (['Ele joga', '*melhor que você?*'], 112), base0, sc, ['Arrisca ou', '*espera a bola?*'], T, '1000', 0, only)

def r33(only=None):  # T4 · contra quem joga menos
    S1, S2, S3, S4, T = 2.8, 7.2, 12.0, 15.4, 18.5
    base0 = you(-1.1, 5.0, t0=.5) + adv(25.0, 5.5, t0=.65)
    sc = [
     (S1, S2, 'ERRO COMUM', RED, ['Querer ganhar', '*com uma bola só.*'], 'É assim que muito jogo ganho vira perdido: <b>erro seu, ponto dele.</b>', S1 + 1.8,
      you(-1.1, 5.0) + adv(25.0, 5.5)
      + AR([(-.4, 5.0), (23.6, 10.0)], RED, t0=S1 + .2, dur=.45) + X(23.6, 10.0, t0=S1 + .65) + LB(20.0, 10.6, 'FORA', RED, .7, t0=S1 + .7)
      + AR([(-.4, 5.6), (11.6, 1.8)], RED, t0=S1 + 1.0, dur=.4, head=False) + X(11.6, 1.8, t0=S1 + 1.4) + LB(7.0, 1.05, 'NA REDE', RED, .7, t0=S1 + 1.5)
      + AR([(-.4, 5.2), (24.2, 1.0)], RED, t0=S1 + 1.8, dur=.45) + X(24.2, 1.0, t0=S1 + 2.25)),
     (S2, S3, 'O QUE FAZER', GREEN, ['Jogue os', '*seus padrões.*'], '<b>Pressione cedo</b>, mova ele de um lado pro outro e termine quando a quadra abrir.', S2 + 2.4,
      you(-1.1, 5.0)
      + AR([(-.4, 5.0), (21.6, 8.6)], LIME, t0=S2 + .2, dur=.55) + LB(15.0, 9.0, '1', LIME, .9, t0=S2 + .7)
      + P(0, 0, 'ADV.', W_, moves=[(S2, 25.0, 5.5), (S2 + .8, 24.6, 9.0), (S2 + 1.6, 24.6, 9.0), (S2 + 2.4, 24.2, 2.4)])
      + AR([(-.4, 5.0), (21.4, 2.2)], LIME, t0=S2 + 1.3, dur=.55) + LB(15.0, 1.05, '2', LIME, .9, t0=S2 + 1.8)
      + Z(18.3, 5.6, 5.4, 4.0, GREEN, 'ABRIU', t0=S2 + 2.6, lsize=.7)
      + AR([(-.4, 5.0), (20.8, 7.8)], LIME, t0=S2 + 3.0, dur=.5) + BL([(-.4, 5.0), (20.8, 7.8)], S2 + 3.0, .5) + LB(10.0, 8.0, '3 · TERMINA', LIME, .75, t0=S2 + 3.5)),
     (S3, S4, 'DICA', LIME, ['Mire', '*dentro da quadra.*'], 'Deixe <b>um metro de margem</b> das linhas. Ele é quem vai ter que acertar várias seguidas.', S3 + 1.2,
      you(-1.1, 5.0) + adv(25.0, 5.5)
      + f'<rect x="{C.NET + 1}" y="{C.SGL + 1}" width="{C.L - C.NET - 2}" height="{C.W - 2 * C.SGL - 2}" rx=".3" fill="{GREEN}" fill-opacity=".2" stroke="{GREEN}" stroke-width=".1" stroke-dasharray=".3 .2" style="animation:fade .4s {S3 + .3:.2f}s both"/>'
      + LB(17.8, 5.75, 'ALVO: 1 M PRA DENTRO', GREEN, .7, t0=S3 + .6)),
    ]
    return reel('D-R33', 'racket', (['Ele joga', '*menos que você?*'], 112), base0, sc, ['Já perdeu', '*jogo ganho?*'], T, '859', 40, only)

def r32(only=None):  # RUN · primeira corrida do ano: como dividir a semana
    S1, S2, S3, S4, T = 2.8, 7.2, 11.6, 15.0, 18.2
    leve = [(0, 'off', 'DESCANSO'), (4.2, 'leve', 'LEVE'), (0, 'off', ''), (5.4, 'forte', 'FORTE'), (0, 'off', ''), (4.2, 'leve', 'LEVE'), (7.2, 'leve', 'LONGO LEVE')]
    erro = [(0, 'off', ''), (6.4, 'erro', 'FORTE'), (0, 'off', ''), (6.8, 'erro', 'FORTE'), (0, 'off', ''), (6.4, 'erro', 'FORTE'), (7.6, 'erro', 'FORTE')]
    sc = [
     (S1, S2, 'COMECE LEVE', GREEN, ['Ritmo de', '*conversa.*'], 'Se dá pra <b>falar frases inteiras</b> correndo, o ritmo é leve. É esse.', S1 + 1.6,
      scale(3, S1 + .3, S1 + 1.3, frm=8, acc=RUN) + f'<text x="9.6" y="3.6" text-anchor="middle" font-family="JB" font-weight="700" font-size=".8" fill="#3DDC84" style="animation:fade .3s {S1 + 1.4:.2f}s both">DÁ PRA CONVERSAR</text>'),
     (S2, S3, 'A SEMANA', RUN, ['A maior parte', '*leve.*'], 'Muitos planos usam a regra <b>80/20</b>: perto de 80% do tempo leve e o resto forte.', S2 + 1.6,
      week(leve, S2 + .2, acc=RUN)),
     (S3, S4, 'ERRO COMUM', RED, ['Todo treino', '*no limite.*'], 'Correr forte todo dia cansa e <b>costuma travar a evolução</b>: falta descanso pro corpo assimilar.', S3 + 1.2,
      week(erro, S3 + .2, acc=RUN)),
    ]
    base0 = scale(None, acc=RUN)
    return reel('D-R32', 'run', (['Primeira corrida', '*do ano?*'], 128), base0, sc, ['Qual é o plano', '*pra 2027?*'], T, '830', 55, only, label='DICA DE CORRIDA')

def r34(only=None):  # T7 · lob: defesa ou ataque
    S1, S2, S3, S4, T = 2.8, 7.4, 11.8, 15.2, 18.4
    base0 = you(-1.1, 5.5, t0=.5) + adv(25.0, 5.5, t0=.65)
    sc = [
     (S1, S2, 'DEFESA', GREEN, ['Esticado?', '*Alto e fundo.*'], 'O lob alto e fundo <b>te dá tempo de voltar</b> pro meio da quadra.', S1 + 1.8,
      P(13.4, 5.0, 'ADV.', W_) + AR([(-.2, 10.0), (22.2, 5.2)], LIME, dashed=True, t0=S1 + .3, dur=1.0) + BL([(-.2, 10.0), (22.2, 5.2)], S1 + .3, 1.0, r=.42)
      + LB(16.0, 7.6, 'ALTO E FUNDO', LIME, .72, t0=S1 + 1.1)
      + P(0, 0, 'VOCÊ', LIME, moves=[(S1, -0.6, 10.3), (S1 + 1.3, -0.6, 10.3), (S1 + 2.4, -1.0, 5.6)]) + LB(2.6, 8.2, 'VOLTA PRO MEIO', GREEN, .62, t0=S1 + 2.2)),
     (S2, S3, 'ATAQUE', LIME, ['Ele colou na rede?', '*Por cima.*'], 'Lob mais baixo e rápido, <b>por cima do lado do backhand</b> dele.', S2 + 1.8,
      you(-1.0, 5.5) + P(0, 0, 'ADV.', W_, moves=[(S2, 25.0, 5.5), (S2 + .8, 12.8, 5.4)])
      + AR([(-.3, 5.5), (22.0, 8.6)], LIME, t0=S2 + 1.0, dur=.7) + BL([(-.3, 5.5), (22.0, 8.6)], S2 + 1.0, .7, r=.38) + LB(18.0, 10.4, 'POR CIMA DO BACKHAND', LIME, .62, t0=S2 + 1.6)),
     (S3, S4, 'ERRO COMUM', RED, ['Lob curto', '*é smash dele.*'], 'Na dúvida, mire mais fundo: <b>a margem do lob é a profundidade</b>.', S3 + 1.6,
      you(-1.0, 5.5) + P(0, 0, 'ADV.', W_, moves=[(S3, 12.8, 5.4), (S3 + .7, 15.0, 5.0)])
      + AR([(-.3, 5.5), (15.0, 5.0)], RED, dashed=True, t0=S3 + .2, dur=.6) + LB(9.0, 4.2, 'CURTO', RED, .7, t0=S3 + .7)
      + AR([(15.0, 5.0), (1.8, 9.0)], W_, t0=S3 + 1.0, dur=.35) + BL([(15.0, 5.0), (1.8, 9.0)], S3 + 1.0, .35) + LB(7.0, 9.9, 'SMASH', RED, .75, t0=S3 + 1.3)),
    ]
    return reel('D-R34', 'racket', (['Lob:', '*defesa ou ataque?*'], 120), base0, sc, ['Você usa', '*o lob?*'], T, '676', 0, only)

def wind(dirx, t0=None, n=5):
    """setas de vento na quadra (dirx=+1: das suas costas pro adversário)."""
    out = ''
    for k in range(n):
        y = 1.6 + k * 2.0; x0, x1 = (2.0, 8.0) if dirx > 0 else (22.0, 16.0)
        x0 += (k % 2) * 6 * dirx; x1 += (k % 2) * 6 * dirx
        out += AR([(x0, y), (x1, y)], '#9FD8FF', dashed=True, w=.1, t0=(t0 + k * .08) if t0 is not None else None, dur=.5)
    return out

def r35(only=None):  # jogando com vento
    S1, S2, S3, S4, T = 2.8, 7.4, 11.8, 15.2, 18.4
    base0 = you(-1.1, 5.5, t0=.5) + adv(25.0, 5.5, t0=.65)
    sc = [
     (S1, S2, 'VENTO A FAVOR', '#9FD8FF', ['Vento nas costas?', '*Mais spin.*'], 'A bola costuma <b>passar do fundo</b>. Mais efeito e menos força seguram ela dentro.', S1 + 1.9,
      you(-1.1, 5.5) + adv(25.0, 5.5) + wind(+1, S1 + .1) + LB(5.0, 0.95, 'VENTO', '#9FD8FF', .65, t0=S1 + .3)
      + AR([(-.4, 5.5), (25.2, 4.0)], RED, t0=S1 + .8, dur=.5) + X(25.2, 4.0, t0=S1 + 1.3) + LB(22.0, 2.9, 'FORA', RED, .65, t0=S1 + 1.3)
      + AR([(-.4, 5.5), (21.0, 6.6)], LIME, t0=S1 + 1.8, dur=.6) + LB(14.0, 7.8, 'COM SPIN', LIME, .7, t0=S1 + 2.3)),
     (S2, S3, 'VENTO CONTRA', '#9FD8FF', ['Vento contra?', '*Mire mais fundo.*'], 'A bola <b>encurta e morre antes</b>. Bata mais firme e mire mais longe.', S2 + 1.9,
      you(-1.1, 5.5) + adv(25.0, 5.5) + wind(-1, S2 + .1) + LB(19.0, 0.95, 'VENTO', '#9FD8FF', .65, t0=S2 + .3)
      + AR([(-.4, 5.5), (15.0, 4.6)], RED, t0=S2 + .8, dur=.5) + LB(15.0, 3.6, 'CURTA', RED, .65, t0=S2 + 1.3)
      + AR([(-.4, 5.5), (21.8, 6.4)], LIME, t0=S2 + 1.8, dur=.6) + LB(14.0, 7.6, 'MAIS FUNDO', LIME, .7, t0=S2 + 2.3)),
     (S3, S4, 'DICA', LIME, ['Contra o vento:', '*lob e curta.*'], 'O vento contra <b>segura o lob dentro</b> e faz a curta parar mais rápido.', S3 + 1.6,
      you(-1.1, 5.5) + P(13.4, 5.0, 'ADV.', W_) + wind(-1, S3 + .1)
      + AR([(-.4, 5.5), (21.6, 4.2)], LIME, dashed=True, t0=S3 + .6, dur=.8) + LB(16.5, 3.0, 'LOB', LIME, .7, t0=S3 + 1.2)),
    ]
    return reel('D-R35', 'racket', (['Ventou?', '*Muda o jogo.*'], 128), base0, sc, ['O vento te', '*atrapalha?*'], T, '783', 20, only)

RE = {'D-R35': r35, 'D-R31': r31, 'D-R32': r32, 'D-R33': r33, 'D-R34': r34}

if __name__ == '__main__':
    what = sys.argv[1]; ids = sys.argv[2].split(',') if len(sys.argv) > 2 else None
    reg = {'stories': ST, 'carrosseis': CA, 'reels': RE}[what]
    for k, f in reg.items():
        if ids and k not in ids: continue
        f(); print('ok', k, flush=True)

"""S09, rodada 2 (17/12): substitutos das 4 peças reprovadas sem comentário na Mesa (D-S68, D-S69, D-C31, D-S72), com temas novos.
D-S74 RUN (qui 07/01): subida, segure o esforço e não o ritmo · D-S75 RACKET (sex 08/01): ele subiu na rede, baixa nos pés
D-C35 RACKET carrossel (sex 08/01): ele subiu na rede, 4 saídas · D-S76 SURF (seg 11/01): no drop, olhe pra onde vai.
Uso: python3 s09b.py [IDs]"""
import sys
import court as C
from court import player as P, arrow as AR, zone as Z, xmark as X, label as LB
from kit import story, carousel, sea, frame, VW, VH, PEAK, GREEN, RED, LIME, INK
from s08 import you, adv, surfer, SURF, RUN, W_

# ---------- RUN: perfil da subida ----------
def hill(stage):
    g = f'<rect width="{VW}" height="{VH}" fill="#141414"/>'
    g += f'<path d="M1,11.6 L8,11.6 L20,5.6 L28,5.6 L28,{VH} L1,{VH} Z" fill="#1E1E1C"/><path d="M1,11.6 L8,11.6 L20,5.6 L28,5.6" fill="none" stroke="#6E6A64" stroke-width=".14" stroke-linecap="round"/>'
    g += LB(14.6, 7.6, 'SUBIDA', '#8E8A85', .7) + f'<text x="1.2" y="13.9" font-family="JB" font-weight="700" font-size=".6" fill="#8E8A85" letter-spacing=".04em">PERFIL DO PERCURSO</text>'
    if stage == 0:
        return g + P(7.0, 11.0, 'VOCÊ', RUN) + LB(14.0, 4.6, '?', W_, 1.6)
    # resposta: passada curta, mesmo esforço, olhar à frente
    g += ''.join(f'<line x1="{x:.2f}" y1="{11.6 - (x - 8) * .5 + .25:.2f}" x2="{x + .55:.2f}" y2="{11.6 - (x + .55 - 8) * .5 + .25:.2f}" stroke="{GREEN}" stroke-width=".16" stroke-linecap="round"/>' for x in (10.0, 11.1, 12.2, 13.3, 14.4))
    g += LB(12.4, 11.3, 'PASSADA MAIS CURTA', GREEN, .62) + P(15.6, 7.1, 'VOCÊ', RUN) + AR([(16.6, 6.4), (19.2, 5.1)], SURF, w=.14, dashed=True) + LB(21.2, 4.4, 'OLHAR À FRENTE', SURF, .6)
    g += Z(1.6, 1.0, 9.6, 2.2, GREEN, 'MESMO ESFORÇO', lsize=.62) + Z(1.6, 3.6, 9.6, 2.2, RED, 'MESMO RITMO', lsize=.62) + X(12.0, 4.7)
    return g

# ---------- RACKET: ele na rede ----------
NETADV = lambda y=5.5, **k: P(14.2, y, 'ADV.', W_, **k)
# ---------- SURF: drop ----------
def drop(stage):
    g = sea()
    if stage == 0:
        return g + surfer(PEAK[0], PEAK[1] + .9, 'VOCÊ', SURF, below=True) + LB(19.0, 10.6, 'OLHA PRA ONDE?', W_, .7)
    return (g + surfer(PEAK[0], PEAK[1] + .9, 'VOCÊ', SURF, below=True) + AR([(14.0, 6.9), (20.6, 8.3)], SURF) + LB(20.0, 6.6, 'PRA ONDE VAI', SURF, .66)
            + AR([(13.0, 7.6), (13.0, 10.2)], RED, dashed=True, head=False) + X(13.0, 10.4) + LB(10.2, 11.6, 'PRA BAIXO', RED, .62))

ST = {
 'D-S74': lambda: story('D-S74', 'run', 'ENQUETE · DICA DE CORRIDA',
    'Chegou a subida. *Você:*', hill(0),
    ['Segura o mesmo ritmo, custe o que custar', 'Segura o esforço: passada curta, ritmo cai'], 1, 'B: *segure o esforço.*', hill(1),
    'Na subida, <b>o esforço fica igual e o ritmo cai um pouco</b>: passada mais curta, braços ajudando, olhar uns metros à frente. O ritmo volta no plano.',
    'No feed, 12h30: *aquecimento em 4 passos.*'),
 'D-S75': lambda: story('D-S75', 'racket', 'ENQUETE · TÁTICA EM 30 SEGUNDOS',
    'Ele subiu na rede. *Você:*',
    you(-1.1, 5.5) + NETADV() + AR([(24.4, 5.5), (15.0, 5.5)], W_, dashed=True, head=False) + LB(19.6, 4.4, 'ELE SUBIU', W_, .7),
    ['Tenta passar na força', 'Joga baixa, nos pés dele'], 1, 'B: *baixa, nos pés.*',
    you(-1.1, 5.5) + NETADV() + AR([(-.4, 5.6), (13.2, 6.3)], LIME) + LB(6.8, 7.4, 'BAIXA, NOS PÉS', LIME, .7)
      + AR([(13.6, 6.0), (6.0, 4.4)], GREEN, dashed=True, w=.14) + LB(9.2, 3.5, 'VOLEIO PRA CIMA', GREEN, .62) + AR([(5.4, 4.6), (22.4, 9.6)], LIME, dashed=True) + LB(17.0, 10.6, 'AÍ A PASSADA', LIME, .66),
    'Bola baixa <b>obriga um voleio pra cima</b>, sem força. A segunda bola é a sua: passada ou lob.',
    'No feed, 12h30: *ele subiu na rede: 4 saídas.*'),
 'D-S76': lambda: story('D-S76', 'surf', 'ENQUETE · DICA DE SURF',
    'No drop, você olha *pra onde?*', drop(0),
    ['Pra base da onda', 'Pra onde quer ir'], 1, 'B: *pra onde quer ir.*', drop(1),
    'O corpo vai <b>pra onde o olhar vai</b>. Olhando pra baixo, o peso cai na frente. Olhe pra parede, na direção da linha.',
    'No feed, 12h30: *como passar a arrebentação.*'),
}

CA = {
 'D-C35': lambda: carousel('D-C35', 'racket', [
   dict(kind='capa', title='Ele subiu na rede: 4 saídas.', fs=112, subtop=470, sub='Um diagrama por saída. Salve pro próximo jogo.',
        d=you(-1.1, 5.5) + NETADV() + AR([(24.4, 5.5), (15.0, 5.5)], W_, dashed=True, head=False) + LB(19.6, 4.4, 'ELE SUBIU', W_, .7)),
   dict(kind='diag', tag='1 · BAIXA NOS PÉS', title='Primeiro, *baixa nos pés.*',
        d=you(-1.1, 5.5) + NETADV() + AR([(-.4, 5.6), (13.2, 6.3)], LIME) + LB(6.8, 7.4, 'BAIXA, NOS PÉS', LIME, .7) + AR([(13.6, 6.0), (6.0, 4.4)], GREEN, dashed=True, w=.14) + LB(9.2, 3.5, 'VOLEIO PRA CIMA', GREEN, .62),
        body='Bola baixa <b>obriga um voleio pra cima</b>, sem força. A próxima bola é a sua.'),
   dict(kind='diag', tag='2 · CRUZADA CURTA', title='Cruzada *com ângulo.*',
        d=you(-1.1, 2.4) + NETADV() + AR([(-.4, 2.6), (15.4, 10.4)], LIME) + LB(8.6, 8.4, 'CURTA E CRUZADA', LIME, .7) + Z(12.4, 9.4, 3.4, 1.4, GREEN, '', lsize=.5),
        body='Cruzada curta <b>abre ângulo</b>: ele precisa correr pro lado e bater baixo. Funciona melhor quando você está dentro da quadra.'),
   dict(kind='diag', tag='3 · LOB', title='Ele colou na rede? *Lob.*',
        d=you(-1.1, 5.5) + P(12.9, 5.5, 'ADV.', W_) + AR([(-.4, 5.3), (22.6, 5.2)], LIME, curve=(11.0, 1.4)) + LB(11.0, 2.4, 'ALTO E FUNDO', LIME, .7) + AR([(13.4, 5.9), (21.6, 6.0)], W_, dashed=True, w=.12) + LB(17.6, 7.2, 'ELE VOLTA', W_, .6),
        body='Quando ele está em cima da rede, a bola <b>alta e funda</b> passa por cima. Ele tem que correr pra trás, e você toma a rede.'),
   dict(kind='diag', tag='4 · PARALELA', title='Ele cobre a cruzada? *Paralela.*',
        d=you(-1.1, 2.4) + P(14.2, 8.2, 'ADV.', W_, below=True) + AR([(-.4, 2.4), (22.8, 2.6)], LIME) + LB(11.0, 1.2, 'PARALELA', LIME, .7) + Z(13.0, 6.6, 2.6, 3.4, W_, 'COBRE A CRUZADA', lsize=.5, lpos=(18.4, 10.4)),
        body='Se ele se adianta pro lado da cruzada, <b>a paralela fica aberta</b>. Pede bola boa: é a saída de menor margem.'),
   dict(kind='diag', tag='ERRO COMUM', tagc=RED, title='Passar *na força.*',
        d=you(-1.1, 5.5) + NETADV() + AR([(-.4, 5.4), (13.6, 5.2)], RED, head=False) + X(13.6, 5.2) + LB(6.6, 4.3, 'FORTE, NA ALTURA DA CINTURA', RED, .62) + AR([(14.6, 5.0), (22.0, 1.2)], W_, dashed=True) + LB(19.4, -0.6, 'WINNER DELE', W_, .62),
        body='Bola forte na altura da cintura dele é <b>voleio fácil</b>. Primeiro baixa, depois a passada.'),
   dict(kind='fecho', title='Passada se prepara, não se força.', fs=104, qtop=600, q='E você: passa ou dá lob? Conta nos comentários.'),
 ]),
}

if __name__ == '__main__':
    ids = sys.argv[1:] or None
    for k, f in list(ST.items()) + list(CA.items()):
        if ids and k not in ids: continue
        f(); print('ok', k, flush=True)

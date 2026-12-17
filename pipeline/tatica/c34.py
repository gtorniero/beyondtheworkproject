"""D-C34 (seg 21/12, 12h30, RACKET): substituto do D-R35 (reprovado na Mesa em 17/12). Tática em carrossel: voleio, 4 regras."""
import court as C
from court import player as P, arrow as AR, zone as Z, xmark as X, label as LB
from kit import carousel, GREEN, RED, LIME
from s08 import adv, W_
net = lambda x=9.6, y=5.5, **k: P(x, y, 'VOCÊ', LIME, **k)
carousel('D-C34', 'racket', [
  dict(kind='capa', title='Voleio: 4 regras pra não errar na rede.', fs=96, subtop=490, sub='Um diagrama por regra. Salve pro próximo jogo.',
       d=net() + adv(24.6, 3.0) + AR([(24.0, 3.2), (10.4, 5.2)], W_, dashed=True) + AR([(10.4, 5.4), (22.0, 9.0)], LIME)),
  dict(kind='diag', tag='1 · NA FRENTE', title='Bata a bola *na frente do corpo.*',
       d=net() + adv(24.6, 3.0) + Z(10.2, 3.9, 1.5, 3.2, GREEN, '', lsize=.6) + LB(11.0, 3.4, 'AQUI', GREEN, .7) + AR([(24.0, 3.2), (11.0, 5.4)], W_, dashed=True),
       body='Encontre a bola <b>antes de ela chegar no corpo</b>. Atrasado, o voleio sai fraco ou vai na rede.'),
  dict(kind='diag', tag='2 · GOLPE CURTO', title='Bloqueie, *não bata.*',
       d=net() + adv(24.6, 3.0) + AR([(24.0, 3.2), (10.4, 5.2)], W_, dashed=True) + AR([(8.4, 5.5), (10.0, 5.5)], GREEN, w=.16) + LB(9.2, 7.4, 'MOVIMENTO CURTO', GREEN, .62),
       body='Voleio é <b>bloqueio com direção</b>, sem balanço grande. A velocidade da bola dele faz o resto.'),
  dict(kind='diag', tag='3 · PRA ONDE', title='Fundo, ou *no ângulo.*',
       d=net() + adv(24.6, 3.0) + AR([(10.2, 5.5), (22.6, 9.2)], LIME) + LB(20.0, 10.3, 'FUNDO', LIME, .7) + AR([(10.2, 5.2), (15.8, 1.0)], LIME, dashed=True) + LB(16.6, 2.6, 'ÂNGULO', LIME, .7),
       body='Bola alta e perto da rede: <b>ângulo</b>. Bola baixa ou longe da rede: <b>fundo</b>, e espere a próxima.'),
  dict(kind='texto', tag='4 · PRONTIDÃO', big='SPLIT', bigfs=200, title='Um pulinho *quando ele bate.*',
       body='Um passo de prontidão bem na hora em que ele bate deixa você <b>pronto pra ir pros dois lados</b>.'),
  dict(kind='diag', tag='ERRO COMUM', tagc=RED, title='Voleio baixo *com força.*',
       d=P(7.6, 5.5, 'VOCÊ', LIME) + adv(24.6, 3.0) + AR([(24.0, 3.2), (8.2, 6.2)], W_, dashed=True) + LB(15.0, 6.8, 'BOLA BAIXA', W_, .62)
         + AR([(8.2, 5.8), (11.7, 5.0)], RED, head=False) + X(11.7, 5.0) + LB(11.7, 3.6, 'NA REDE', RED, .7),
       body='Bola abaixo da rede não dá pra atacar: <b>levante, coloque fundo</b> e feche a rede na próxima.'),
  dict(kind='fecho', title='Na rede, menos é mais.', fs=120, qtop=560, q='E você: gosta de subir na rede? Conta nos comentários.'),
])
print('ok D-C34')

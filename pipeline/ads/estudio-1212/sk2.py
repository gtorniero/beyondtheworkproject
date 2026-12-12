"""SPORT DNA · lote conversão 12/12 (pedido do Gui: "mais ads com mais copy chamativo, pra conversão"). Usa o motor sk.py."""
import sys, asyncio
import sk
from sk import lime, dark, LIME, SKY, INK
def hi(t): return f'<span style="background:{INK};color:{LIME};padding:0 14px;border-radius:10px;box-decoration-break:clone;-webkit-box-decoration-break:clone">{t}</span>'
sk.ADS = [
 dict(id='ADC-RK-27', st=lime, kick='TESTE DE 3 MIN', h=f'Você está jogando {hi("contra")} a sua raquete.',
      sub='Peso, cabeça, corda e tensão errados viram bola na rede. Em 3 minutos você vê o que está errado. Prévia grátis.',
      tiles=[('183', 'raquetes com specs medidas'), ('379', 'casos de especialistas'), ('670', 'avaliações'), ('3 min', 'para ver a sua', 84)],
      cta='Ver o que está errado', foot='prévia grátis'),
 dict(id='ADC-RK-28', st=dark, scr='racket_troca.jpg', kick='SUA ATUAL × A NOVA', fs=104,
      h=f'Sua raquete: 83%. <span style="color:{LIME}">A ideal: 94%.</span>',
      big='+11', bfs=200, bsub='pontos de DNA Score entre a raquete de um jogador e a recomendada para ele no teste.',
      cta='Ver a nota da minha raquete', foot='prévia grátis antes de pagar'),
 dict(id='ADC-RK-29', st=dark, photo='869_11.jpg', pos='45% center', kick='ANTES DA LOJA', fs=118,
      h=f'A loja quer vender. <span style="color:{LIME}">O teste quer acertar.</span>',
      sub='Antes de ouvir o vendedor, ouça os números: 183 raquetes medidas e 379 casos de especialistas.',
      cta='Fazer o teste antes da loja', foot='prévia grátis antes de pagar'),
 dict(id='ADC-RK-30', st=lime, kick='ANTES DE COMPRAR', fs=100, h=f'Raquete errada é o {hi("erro mais caro")} do seu tênis.',
      sub='Modelo, cabeça, grip, corda, espessura e tensão: uma escolha errada anula as outras certas.',
      tiles=[('279.990', 'combinações possíveis', 66), ('8.418', 'comparações por teste', 66), ('183', 'raquetes medidas', 66), ('Grátis', 'a prévia, antes de pagar', 66)],
      cta='Não errar a minha', foot='3 minutos'),
 dict(id='ADC-RK-31', st=dark, scr='racket_radar.jpg', kick='PERFIL DE JOGO', fs=100,
      h=f'Potência, controle, spin. <span style="color:{LIME}">Qual é o seu jogo?</span>',
      chips=['Potência', 'Controle', 'Spin', 'Conforto'],
      sub='O teste desenha o seu perfil de jogo e acha a raquete que encaixa nele.',
      cta='Ver o meu perfil agora', foot='prévia grátis antes de pagar'),
 dict(id='ADC-RK-32', st=lime, kick='VOCÊ ESCOLHE', fs=100, h=f'R$ 24,99 {hi("ou")} mil reais numa raquete errada.',
      sub='A prévia é grátis. O relatório completo sai por R$ 24,99, pagamento único.',
      tiles=[('183', 'raquetes com specs medidas'), ('379', 'casos de especialistas'), ('670', 'avaliações'), ('R$ 24,99', 'relatório completo, pagamento único', 64)],
      cta='Escolher certo', foot='prévia grátis'),
 dict(id='ADC-SF-19', st=dark, acc=SKY, logo='surfdna-logo-fundo-escuro.svg', site='sportdna.com.br/surf', scr='surf_cards.jpg', kick='SEU DNA', fs=108,
      h=f'Qual é o seu <span style="color:{SKY}">DNA de surf?</span>',
      big='96%', bfs=150, bsub='de match com a prancha ideal num teste real. E o seu?',
      cta='Descobrir o meu DNA', foot='prévia grátis · 3 minutos · sem cadastro'),
 dict(id='ADC-SF-20', st=dark, acc=SKY, logo='surfdna-logo-fundo-escuro.svg', site='sportdna.com.br/surf', scr='surf_res.jpg', kick='CONTA SIMPLES', fs=92,
      h=f'Prancha nova: R$&nbsp;1.500 a R$&nbsp;4.000. <span style="color:{SKY}">Acertar: R$&nbsp;19,99.</span>',
      big='R$&nbsp;19,99', bfs=92, bsub='o relatório completo, pagamento único. A prévia é grátis.',
      cta='Acertar a minha prancha', foot='3 minutos · sem cadastro'),
]
if __name__ == '__main__': asyncio.run(sk.main(sys.argv[1:] or None))

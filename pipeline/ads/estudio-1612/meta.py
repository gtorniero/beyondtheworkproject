"""Copy do lote RACKET v2 (Gui, 16/12): motes de performance ("Joga tênis? Descubra a raquete que mais combina com o seu jogo e melhore
sua performance") e de custo ("Raquete custa R$ 2.000. Errar custa caro."). Nada de "manter ou trocar"; não é só para quem tem dor.
Fórmula de 4 linhas do Growth: gancho / por quê / o que recebe em 3 min / risco zero + preço. 183 raquetes como credibilidade."""
CRED = 'São 183 raquetes medidas, comparadas com o seu jogo.'
L4 = 'Prévia grátis, sem cadastro. Relatório completo por R$ 24,99, uma vez só.'
L3 = 'Em 3 minutos o RACKET DNA analisa a sua raquete, mostra o seu DNA de jogo e calcula as 10 raquetes que mais combinam com você.'
COPY = {
 'joga tênis': ('Joga tênis? Descubra a raquete que mais combina com o seu jogo. 🎾', 'Peso, cabeça e equilíbrio na medida do seu jeito de jogar ajudam você a render mais.', 'Descubra a raquete do seu jogo'),
 'performance': ('Quer jogar melhor? Comece pela raquete certa. 🎾', 'A raquete certa tira mais de cada golpe: potência, controle e conforto.', 'Melhore o seu jogo'),
 'custa caro': ('Raquete custa R$ 2.000. Errar custa caro. 🎾', 'Antes de comprar, veja qual raquete combina com o seu jogo.', 'Teste antes de comprar'),
 'não erre': ('Não erre na sua próxima raquete. 🎾', 'Escolher pelo nome ou pela vitrine é chute. O teste usa o seu jogo.', 'Não erre na raquete'),
 'melhor raquete': ('A melhor raquete pro seu jogo. Em 3 minutos. 🎾', 'O teste compara o seu perfil de jogo com 183 raquetes medidas.', 'A melhor raquete pro seu jogo'),
 'render mais': ('Seu jogo pode render mais. A raquete certa ajuda. 🎾', 'Potência, controle e conforto na medida do seu jogo.', 'Jogue com a raquete certa'),
}
def texto(dor):
    l1, l2, _ = COPY[dor]
    return f'{l1}\n{l2}\n{L3}\n{L4} {CRED}'
def titulo(dor): return COPY[dor][2]

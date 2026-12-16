"""Copy do lote RACKET dor (16/12). Fórmula do Growth: dor / por quê / o que recebe em 3 min / risco zero + preço. 183 raquetes só como credibilidade."""
CRED = 'São 183 raquetes medidas, comparadas com o seu jogo.'
L4 = 'Prévia grátis, sem cadastro. Relatório completo por R$ 24,99, uma vez só.'
L3 = 'Em 3 minutos o RACKET DNA mostra se a sua raquete combina com você e quais são as 3 que mais encaixam no seu jogo, com o DNA Score de cada uma.'
COPY = {
 'cotovelo': ('Meu cotovelo dói depois de todo jogo. 🎾', 'Pode ser a raquete: peso e rigidez errados cobram no braço.', 'Raquete que poupa o braço'),
 '3º set': ('Perdi o 3º set com o braço cansado. 🎾', 'Raquete pesada demais pro seu jogo cobra no fim da partida.', 'A raquete do seu jogo'),
 'mil reais': ('Gastei mil reais e errei a raquete. 🎾', 'Escolhi pelo nome, não pelo meu jogo.', 'Não erre a próxima raquete'),
 'loja': ('A loja quis me vender a raquete da vez. 🎾', 'O vendedor não viu o seu jogo. O teste vê.', 'Faça o teste antes da loja'),
 'raquete do amigo': ('Comprei a raquete do meu amigo. Não era pra mim. 🎾', 'Ela foi feita pro peso, pro braço e pro jogo dele.', 'Ache a sua raquete'),
 'subir de nível': ('Subi de nível. Minha raquete ficou pra trás. 🎾', 'O que te ajudava no começo agora segura o seu jogo.', 'A raquete do seu nível'),
}
def texto(dor):
    l1, l2, _ = COPY[dor]
    return f'{l1}\n{l2}\n{L3}\n{L4} {CRED}'
def titulo(dor): return COPY[dor][2]

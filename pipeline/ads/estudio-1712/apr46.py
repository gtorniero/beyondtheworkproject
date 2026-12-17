"""17/12: RK-45/46/47 P/S aprovados na Mesa (DB conferido) → ads/aprovados/sportdna + INDEX + prompt de subida pro agente de anúncios."""
import re, subprocess, importlib.util
from pathlib import Path
H = Path(__file__).resolve().parent; S = H.parent / 'social'
BASE = 'https://github.com/gtorniero/beyondtheworkproject/tree/social/ads/aprovados/sportdna/'
def load(n):
    spec = importlib.util.spec_from_file_location(n, H / f'{n}.py'); m = importlib.util.module_from_spec(spec)
    src = (H / f'{n}.py').read_text(); src = src[:src.index('ent = []')]  # só as constantes
    exec(compile(src, n, 'exec'), m.__dict__); return m
f45, f46 = load('fin45'), load('fin46')
ADS = []
for var in ('P', 'S'):
    v = f'ADC-RK-45-{var}-v1'
    ADS.append(dict(v=v, par='RK-45', nome='A quadra decide', tipo='ESTÁTICO', tit=f45.TIT, url=f45.url(v, var), txt=f45.BASE + '\n' + f45.FECHO[var],
                    arqs=[(f'{v}_feed-4x5.png', 'Feed'), (f'{v}_stories-reels-9x16.png', 'Stories e Reels'), (f'{v}_feed-1x1.png', 'Feed quadrado, se pedir'), (f'{v}_busca-audience-1.91x1.png', 'Audience Network / horizontal')]))
for ad in ('RK-46', 'RK-47'):
    a = f46.AD[ad]
    for var in ('P', 'S'):
        v = f'ADC-{ad}-{var}-v1'
        ADS.append(dict(v=v, par=ad, nome=a['nome'], tipo=f'VÍDEO {a["dur"]:.0f} s', tit=a['tit'], url=f46.url(ad, var, v), txt=a['base'] + '\n' + f46.FECHO[var],
                        arqs=[(f'{v}_video-feed-4x5.mp4', 'Feed'), (f'{v}_reels-stories-9x16.mp4', 'Stories e Reels'), (f'{v}_video-feed-coluna-1x1.mp4', 'Feed quadrado, se pedir'), (f'{v}_video-instream-16x9.mp4', 'In-stream horizontal'),
                              (f'{v}_capa-4x5.jpg', 'capa do Feed'), (f'{v}_capa-9x16.jpg', 'capa de Stories e Reels')]))
idx = S / 'ads/aprovados/INDEX.md'; I = idx.read_text()
for a in ADS:
    src, dst = S / 'ads/em-aprovacao/sportdna' / a['v'], S / 'ads/aprovados/sportdna' / a['v']
    if src.exists(): subprocess.run(['git', '-C', str(S), 'mv', str(src), str(dst)], check=True)
    L = dst / 'LEIA-ME.md'; t = L.read_text()
    t = re.sub(r'aguardando aprovação na Mesa', 'APROVADO pelo Gui na Mesa em 17/12', t, count=1); L.write_text(t)
    row = f'| sportdna | {a["v"][:-3]} | v1 | atual | {a["v"]} · {a["nome"]} ({"com preço" if "-P-" in a["v"] else "sem preço"}) | {BASE}{a["v"]} |'
    if a['v'] not in I: I = I.rstrip('\n') + '\n' + row + '\n'
idx.write_text(I)
P = ['''# PROMPT · SUBIR OS ADS RACKET "COMPRA DO RELATÓRIO" NA META (17/12/2026)

Você é o meu agente de anúncios na Meta (Gerenciador de Anúncios). Os 6 anúncios abaixo foram APROVADOS por mim (Gui) na Mesa de Aprovação em 17/12. São o briefing "compra do relatório" (16/12): 3 conceitos, cada um em par P (com preço) × S (sem preço). Os dois anúncios de um par são iguais, muda só a linha de preço (na arte e no fim do texto).

## Como testar (leitura para o gestor)
1. **Campanha:** RACKET DNA | Compra | Escolher raquete (a que já existe). **Um par por vez**, contra o ADC-RK-20-A, que segue como controle.
2. **Ordem sugerida:** par 1 (RK-45, estático) → par 2 (RK-46, vídeo 15 s) → par 3 (RK-47, vídeo 12 s). Só passe pro próximo par quando o anterior tiver lido.
3. **Meta:** CPA até **R$ 15,62** por compra do relatório (R$ 24,99; ROAS 1,6). Meta do mês: R$ 5 mil = 201 vendas.
4. **Orçamento e status:** [PREENCHER: R$ por dia] · status [PREENCHER: ativo / pausado]. Não aumente verba sozinho.
5. **Posicionamentos:** cada anúncio usa um tipo de mídia só. Nunca misture imagem e vídeo no mesmo anúncio. Feed com o 4:5; Stories e Reels com o 9:16; 1:1 e horizontal só se a plataforma pedir.
6. **Nome do anúncio = ID da versão** (ex.: `ADC-RK-45-P-v1`). Texto, título e URL exatamente como abaixo. Botão: **Saiba mais**.
7. **Rótulo de IA:** NÃO em todos (telas reais do site, quadra de banco de imagens, música sem voz). Nunca escreva "feito por IA", "exemplo", "simulação" ou "fictício".
8. Me mande no fim a lista do que subiu (ID, conjunto, status) e o que ficou de fora e por quê.

## Os 6 anúncios
''']
for a in ADS:
    P.append(f'''
### {a['v']} · {a['tipo']} · {a['nome']} ({"COM preço" if "-P-" in a['v'] else "SEM preço"})
- Pasta: {BASE}{a['v']}
- Arquivos: ''' + '; '.join(f'`{f}` ({w})' for f, w in a['arqs']) + f'''
- Título: {a['tit']}
- Botão: Saiba mais
- URL (não mexer, já tem UTM): {a['url']}
- Rótulo de IA: NÃO
- Texto principal:
```
{a['txt']}
```
''')
(S / 'ads/PROMPT-GPT-SUBIR-ADS-RELATORIO-1712.md').write_text(''.join(P))
print(len(ADS), 'ads movidos')

"""17/12: os 5 ADs dos briefs do Growth aprovados na Mesa (DB conferido) → ads/aprovados + INDEX + prompt de subida."""
import re, subprocess
from pathlib import Path
H = Path(__file__).resolve().parent; S = H.parent / 'social'
BASE = 'https://github.com/gtorniero/beyondtheworkproject/tree/social/ads/aprovados/sportdna/'
src = (H / 'fin17.py').read_text(); ns = {'__file__': str(H / 'fin17.py')}; exec(src[:src.index('ent = []')], ns); A = ns['A']
I = (S / 'ads/aprovados/INDEX.md').read_text()
for a in A:
    v = a['v']; s_, d_ = S / 'ads/em-aprovacao/sportdna' / v, S / 'ads/aprovados/sportdna' / v
    if s_.exists(): subprocess.run(['git', '-C', str(S), 'mv', str(s_), str(d_)], check=True)
    L = d_ / 'LEIA-ME.md'; L.write_text(L.read_text().replace('aguardando aprovação na Mesa', 'APROVADO pelo Gui na Mesa em 17/12', 1))
    if v not in I: I = I.rstrip('\n') + f'\n| sportdna | {v[:-3]} | {v[-2:]} | atual | {v} · {a["nome"]} | {BASE}{v} |\n'
(S / 'ads/aprovados/INDEX.md').write_text(I)
P = ['''# PROMPT · SUBIR OS ADS DOS BRIEFS DO GROWTH NA META (17/12/2026)

Você é o meu agente de anúncios na Meta. Os 5 anúncios abaixo foram APROVADOS por mim (Gui) na Mesa em 17/12 (briefs B1–B4 da revisão semanal do Growth).

## Como montar
1. **RK-20-D e RK-20-E (vídeo 9:16):** no conjunto onde o ADC-RK-20-A-v1 já roda na campanha "RACKET DNA | Compra | Escolher raquete", como variações de gancho dele. Só Stories e Reels (só existe o 9:16).
2. **RK-20-F (estático 1:1):** mesmo conjunto, posicionamento Feed, pra comparar Feed contra Reels.
3. **RK-02-v3:** substitui o ADC-RK-02-v2 no conjunto "RACKET | Brasil 18+ | Site Purchase | Piloto" (o v2 mostra preço antigo, R$ 19,99). Mantenha o v2 pausado.
4. **SF-13-v3:** no lugar do SF-13-v2, quando o SURF voltar a ter verba.
5. **Orçamento e status:** [PREENCHER: R$ por dia] · status [PREENCHER: ativo / pausado]. Não aumente verba sozinho.
6. Nome do anúncio = ID da versão. Texto, título e URL exatamente como abaixo. Botão: Saiba mais. Rótulo de IA: NÃO.
7. Me mande no fim a lista do que subiu (ID, conjunto, status).

## Os 5 anúncios
''']
for a in A:
    P.append(f'''
### {a['v']} · {a['nome']}
- Pasta: {BASE}{a['v']}
- Arquivos: ''' + '; '.join(f'`{f}` ({w})' for f, w in a['files']) + f'''
- Título: {a['tit']}
- URL (não mexer, já tem UTM): {a['u']}
- Texto principal:
```
{a['txt']}
```
''')
(S / 'ads/PROMPT-GPT-SUBIR-ADS-GROWTH-1712.md').write_text(''.join(P)); print('ok', len(A))

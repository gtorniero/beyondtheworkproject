"""Par 1 (ADC-RK-45 P/S): pastas em ads/em-aprovacao/sportdna, mídia da Mesa e manifesto."""
import json, re, hashlib, shutil
from pathlib import Path
from PIL import Image
H = Path(__file__).resolve().parent; SC = H.parent; S = SC / 'social'; OUT = H / 'out45'; M = SC / 'mesa/media'
RAW = 'https://raw.githubusercontent.com/gtorniero/beyondtheworkproject/social/'
FECHO = {'P': 'Prévia grátis. Relatório completo opcional por R$ 24,99, pagamento único.', 'S': 'Prévia grátis. Relatório completo opcional, pago uma só vez.'}
BASE = ('Duas raquetes podem pesar o mesmo e jogar bem diferente. 🎾 Antes de escolher, compare o que muda no equilíbrio, na cabeça e no seu tipo de jogo. '
        'Em 3 minutos, o RACKET DNA cruza suas respostas com 183 raquetes medidas. Faça o teste sem cadastro.')
TIT = 'Descubra sua próxima raquete'
FMTS = [('feed-4x5', 'Feed 4:5'), ('stories-reels-9x16', 'Stories/Reels 9:16'), ('feed-1x1', 'Quadrado 1:1'), ('busca-audience-1.91x1', 'Horizontal 1,91:1')]
def url(v, var): return f'https://sportdna.com.br/racket/?utm_source=meta&utm_medium=paid_social&utm_campaign=racket_relatorio_1612&utm_term=quadra-decide-{var.lower()}&utm_content={v}'
def h(x): return hashlib.md5(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:10]
NOTE = ('Foto real com direito de uso (quadro do vídeo Mixkit 45495: raquete e bola na quadra, sem logo de marca). O briefing pede duas raquetes de perfil no banco de quadra: '
        'não há essa foto no banco livre que temos; se você tiver a foto (ou quiser uma sessão), troco só a imagem e mantenho o resto. '
        'Recorte real da prévia grátis do site ("O que ela traz para você"), sem dados pessoais. 183 raquetes = número do próprio site. Sem preço antigo, sem IA, sem marca d\'água.')
ent = []; UP = []
for var in ('P', 'S'):
    v = f'ADC-RK-45-{var}-v1'; d = S / 'ads/em-aprovacao/sportdna' / v; d.mkdir(parents=True, exist_ok=True)
    for suf, _ in FMTS: shutil.copy(OUT / f'{v}_{suf}.png', d)
    txt = BASE + '\n' + FECHO[var]
    (d / 'LEIA-ME.md').write_text(f'''# {v} · RACKET · A quadra decide ({'com preço' if var == 'P' else 'sem preço'})

Versão: {v} · SPORT DNA · aguardando aprovação na Mesa (briefing de produção 16/12 · compra do relatório · par 1 de 3). Par {'S' if var == 'P' else 'P'}: ADC-RK-45-{'S' if var == 'P' else 'P'}-v1 (muda só a linha de preço).

- **Campanha sugerida:** RACKET DNA | Compra | Escolher raquete (testar o par contra o RK-20-A, na verba vigente)
- **Formato:** estático · Feed 4:5, Stories/Reels 9:16, quadrado 1:1 e horizontal 1,91:1
- **Título:** {TIT}
- **CTA na arte:** "Fazer o teste grátis →" · Botão do anúncio: Saiba mais
- **URL final:** {url(v, var)}

## Texto principal

{txt}

## Notas

{NOTE}

## Arquivos

''' + '\n'.join(f'- `{v}_{suf}.png`: {lab}' for suf, lab in FMTS) + '\n\nNada foi enviado à conta de anúncios.\n')
    imgs = []
    for suf, lab in FMTS:
        im = Image.open(OUT / f'{v}_{suf}.png').convert('RGB'); w = 720 if im.width <= 1080 else 800
        im.resize((w, int(im.height * w / im.width))).save(M / f'{v}-{suf}.jpg', quality=86); UP.append(f'{v}-{suf}.jpg')
        imgs.append({'src': f'{v}-{suf}.jpg', 'label': lab, 'w': '100%'})
    x = dict(id=f'ADC-RK-45-{var}', brand='SPORT DNA', lote='relatorio-1612', title=f'RACKET · estático · A quadra decide · {"COM preço (P)" if var == "P" else "SEM preço (S)"}', version=v, v=1,
             formato='Estático 4:5, 9:16, 1:1 e 1,91:1.', objetivo='Compra do relatório (meta R$ 5 mil = 201 vendas a R$ 24,99). CPA alvo até R$ 15,62 (ROAS 1,6).',
             publico='O da campanha atual de Compra.', hipotese='Pergunta clara + prova técnica visível (183 raquetes medidas) + demonstração da prévia real. Par P × S: muda só a linha de preço.',
             copy=txt, titulo=TIT, cta='Na arte: "Fazer o teste grátis →". Botão do anúncio: Saiba mais.', url=url(v, var),
             direitos=['Foto: quadro do vídeo Mixkit 45495 (licença livre Mixkit). Tela real do site. Sem pessoa, sem marca de terceiros, sem IA.'], notes=NOTE,
             producao='pronto para revisão', mudou='Peça nova (17/12), briefing de produção 16/12: par 1 de 3.', fmt='adaptacao', media=[f'{v}-feed-4x5.jpg'], cover=f'{v}-feed-4x5.jpg',
             previews=[i['src'] for i in imgs], duration=None, imgs=imgs, arquivos=[{'label': 'LEIA-ME', 'path': f'{RAW}ads/em-aprovacao/sportdna/{v}/LEIA-ME.md'}])
    x['hash'] = h(x); ent.append(x)
RX = r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
p = SC / 'mesa/index.html'; s = p.read_text(); D = json.loads(re.search(RX, s, re.S).group(2))
D['ads'] = [a for a in D['ads'] if not a['id'].startswith('ADC-RK-45')] + ent
D['adsLote'] = ['17/12 · Briefing de produção 16/12 (compra do relatório): 3 conceitos × P/S. Par 1 (RK-45, "A quadra decide") pronto para aprovar. A e B iguais, muda só a linha de preço.',
                'Pendência do par 1: a foto pedida (duas raquetes de perfil no banco) não existe no banco livre; usei um quadro real do Mixkit. Se você tiver a foto, troco só a imagem.',
                'Pares 2 (RK-46, "No corredor da loja") e 3 (RK-47, "A raquete que já está na bolsa") vêm a seguir. Eles precisam de tomadas com pessoa real e voz humana (mão com duas raquetes, zíper da bolsa, modelo na garganta do quadro, narração): vou marcar cada tomada pendente.']
s = re.sub(RX, lambda m: m.group(1) + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + m.group(3), s, flags=re.S)
p.write_text(s); json.dump({f'media/{u}': f'mesa/media/{u}' for u in UP}, open(H / 'files45.json', 'w')); print(len(D['ads']), 'ads')

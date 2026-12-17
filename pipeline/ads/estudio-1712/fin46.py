"""Pares 2 e 3 (ADC-RK-46 e ADC-RK-47, P/S): pastas em ads/em-aprovacao/sportdna, mídia da Mesa e manifesto. Montados sem pessoa (Gui, 17/12)."""
import json, re, hashlib, shutil, subprocess
from pathlib import Path
from PIL import Image
H = Path(__file__).resolve().parent; SC = H.parent; S = SC / 'social'; OUT = H / 'out46'; M = SC / 'mesa/media'
RAW = 'https://raw.githubusercontent.com/gtorniero/beyondtheworkproject/social/'
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
FECHO = {'P': 'Prévia grátis. Relatório completo opcional por R$ 24,99, pagamento único.', 'S': 'Prévia grátis. Relatório completo opcional, pago uma só vez.'}
FMTS = [('reels-stories-9x16', 'Reels/Stories 9:16'), ('video-feed-4x5', 'Feed 4:5'), ('video-feed-coluna-1x1', 'Quadrado 1:1'), ('video-instream-16x9', 'Horizontal 16:9')]
AD = {
 'RK-46': dict(nome='No corredor da loja', term='corredor-loja', dur=15.0, tit='Faça o teste antes da loja',
   base='Não compre a próxima raquete só pelo desconto. 🎾 Conte como você joga e veja a prévia do seu perfil antes de decidir. Leva cerca de 3 minutos e dispensa cadastro.',
   roteiro='0–2 s quadro real de raquete e bola (Mixkit) + "Qual raquete você levaria?" · 2–5 s jogada no fundo e quadra vista de cima (Mixkit) + "Você joga no fundo ou sobe pra rede?" · '
           '5–11 s telas reais do teste ("Como você joga hoje?" → "Qual a sua raquete atual?", com toque) e da prévia grátis + "O RACKET DNA compara seu perfil com 183 raquetes medidas." · 11–15 s fechamento escuro + CTA + linha de preço.',
   pend='Montado sem pessoa, como você pediu. Tomada pendente (quando houver gravação própria): mão alternando duas raquetes no corredor da loja (0–2 s); com ela a legenda volta a ser a do briefing, "Entre essas duas, qual você levaria?". '
        'Sem as duas raquetes na tela, troquei por "Qual raquete você levaria?". Sem voz: legendas grandes e música Mixkit (Basketball Training), inédita nos nossos vídeos.',
   mus='Mixkit "Basketball Training" (Arulo)', clips='Mixkit 45495, 869 e 880'),
 'RK-47': dict(nome='A raquete que já está na bolsa', term='raquete-bolsa', dur=12.0, tit='Avalie a raquete que você já usa',
   base='Antes de comprar outra raquete, teste a sua. 🎾 Escolha o modelo que está na sua bolsa, responda como joga e veja o que ela traz pro seu jogo na prévia gratuita do RACKET DNA. Sem cadastro.',
   roteiro='0–2 s bola parada na quadra (Mixkit) + "E se você já tiver a raquete certa?" · 2–5 s tela real "Qual a sua raquete atual?" com toque e o modelo marcado + "Comece pela que você já usa." · '
           '5–9 s prévia grátis real com destaque em "O que ela traz para você" + "Veja o que ela traz pro seu jogo." · 9–12 s fechamento escuro + CTA; a linha de preço entra aos 8 s.',
   pend='Montado sem pessoa, como você pediu. Tomadas pendentes (gravação própria): zíper da bolsa abrindo (0–2 s) e o modelo escrito na garganta do quadro (2–5 s). '
        'Texto ajustado ao que a prévia grátis mostra: o briefing dizia "Antes de trocar de raquete" e "confira a compatibilidade"; a compatibilidade (veredito) só aparece no relatório pago e "trocar" bate na sua regra do RACKET. '
        'Ficou "Antes de comprar outra raquete, teste a sua" e "veja o que ela traz pro seu jogo na prévia gratuita". Música Mixkit (Motivating Mornings), inédita.',
   mus='Mixkit "Motivating Mornings" (Ahjay Stelino)', clips='Mixkit 14057'),
}
def url(ad, var, v): return f'https://sportdna.com.br/racket/?utm_source=meta&utm_medium=paid_social&utm_campaign=racket_relatorio_1612&utm_term={AD[ad]["term"]}-{var.lower()}&utm_content={v}'
def h(x): return hashlib.md5(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:10]
def dur(p, st): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', st, '-show_entries', 'stream=duration', '-of', 'csv=p=0', str(p)]).decode().split()[0])
ent = []; UP = []
for ad, a in AD.items():
    for var in ('P', 'S'):
        v = f'ADC-{ad}-{var}-v1'; d = S / 'ads/em-aprovacao/sportdna' / v; d.mkdir(parents=True, exist_ok=True)
        for suf, _ in FMTS:
            f = OUT / f'{v}_{suf}.mp4'; dv, da = dur(f, 'v:0'), dur(f, 'a:0')
            assert abs(dv - a['dur']) < .1 and abs(da - a['dur']) < .1, (f, dv, da)
            shutil.copy(f, d)
        for c in ('9x16', '4x5'): shutil.copy(OUT / f'{v}_capa-{c}.jpg', d)
        txt = a['base'] + '\n' + FECHO[var]; other = 'S' if var == 'P' else 'P'
        (d / 'LEIA-ME.md').write_text(f'''# {v} · RACKET · {a['nome']} ({'com preço' if var == 'P' else 'sem preço'})

Versão: {v} · SPORT DNA · aguardando aprovação na Mesa (briefing de produção 16/12 · compra do relatório · par {2 if ad == 'RK-46' else 3} de 3). Par {other}: ADC-{ad}-{other}-v1 (muda só a linha de preço, na arte e no fim do texto).

- **Campanha sugerida:** RACKET DNA | Compra | Escolher raquete (testar um par por vez contra o RK-20-A, na verba vigente; CPA alvo até R$ 15,62)
- **Formato:** vídeo {a['dur']:.0f} s · 9:16, 4:5, 1:1 e 16:9 · capas separadas (9:16 e 4:5)
- **Título:** {a['tit']}
- **CTA na arte:** "Fazer o teste grátis →" · Botão do anúncio: Saiba mais
- **URL final:** {url(ad, var, v)}

## Texto principal

{txt}

## Roteiro montado

{a['roteiro']}

## Notas

{a['pend']}

Cenas de quadra: {a['clips']} (licença livre Mixkit). Telas: captura real do teste e da prévia grátis em sportdna.com.br/racket, nomes de marca borrados, sem dados pessoais, sem preço na tela além da linha de fechamento. Música: {a['mus']}, do início ao fim (áudio conferido: {a['dur']:.1f} s de vídeo e de som em todos os formatos). Sem voz, sem IA.

## Arquivos

''' + '\n'.join(f'- `{v}_{suf}.mp4`: {lab}' for suf, lab in FMTS) + f'\n- `{v}_capa-9x16.jpg` e `{v}_capa-4x5.jpg`: capas.\n\nNada foi enviado à conta de anúncios.\n')
        ff('-i', OUT / f'{v}_reels-stories-9x16.mp4', '-vf', 'scale=720:-2', '-c:v', 'libx264', '-crf', '24', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', M / f'{v}.mp4')
        Image.open(OUT / f'{v}_capa-9x16.jpg').convert('RGB').resize((720, 1280)).save(M / f'{v}-capa.jpg', quality=86); UP += [f'{v}.mp4', f'{v}-capa.jpg']
        x = dict(id=f'ADC-{ad}-{var}', brand='SPORT DNA', lote='relatorio-1612', title=f'RACKET · vídeo {a["dur"]:.0f} s · {a["nome"]} · {"COM preço (P)" if var == "P" else "SEM preço (S)"}', version=v, v=1,
                 formato=f'Vídeo {a["dur"]:.0f} s · 9:16 (na Mesa), 4:5, 1:1 e 16:9 no repo · música Mixkit, sem voz.',
                 objetivo='Compra do relatório (meta R$ 5 mil = 201 vendas a R$ 24,99). CPA alvo até R$ 15,62 (ROAS 1,6).', publico='O da campanha atual de Compra.',
                 hipotese='Pergunta de decisão + demonstração real do teste e da prévia grátis. Par P × S: muda só a linha de preço.',
                 copy=txt, titulo=a['tit'], cta='Na arte: "Fazer o teste grátis →". Botão do anúncio: Saiba mais.', url=url(ad, var, v),
                 direitos=[f'Cenas: {a["clips"]} (licença livre Mixkit). Telas reais do site. Música: {a["mus"]}. Sem voz, sem IA.'], notes=a['pend'],
                 producao='pronto para revisão', mudou='Peça nova (17/12), briefing de produção 16/12, montada sem pessoa.', fmt='reel', media=[f'{v}.mp4'], cover=f'{v}-capa.jpg',
                 duration=a['dur'], arquivos=[{'label': 'LEIA-ME', 'path': f'{RAW}ads/em-aprovacao/sportdna/{v}/LEIA-ME.md'}])
        x['hash'] = h(x); ent.append(x)
RX = r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
p = SC / 'mesa/index.html'; s = p.read_text(); D = json.loads(re.search(RX, s, re.S).group(2))
D['ads'] = [a for a in D['ads'] if not a['id'].startswith(('ADC-RK-46', 'ADC-RK-47'))] + ent
D['adsLote'] = ['17/12 · Briefing de produção 16/12 (compra do relatório): 3 conceitos × P/S = 6 ads. A e B iguais, muda só a linha de preço (na arte e no fim do texto).',
                'Par 1 (RK-45, estático "A quadra decide"). Par 2 (RK-46, vídeo 15 s "No corredor da loja"). Par 3 (RK-47, vídeo 12 s "A raquete que já está na bolsa"). Pares 2 e 3 montados sem pessoa: quadra Mixkit + telas reais + legendas grandes.',
                'Pendências: foto das duas raquetes no banco (RK-45); tomadas com mão/zíper/garganta do quadro (RK-46/47), se um dia houver gravação. RK-47 com texto ajustado: a prévia grátis não mostra compatibilidade e "trocar" fica fora.']
s = re.sub(RX, lambda m: m.group(1) + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + m.group(3), s, flags=re.S)
p.write_text(s); json.dump({f'media/{u}': f'mesa/media/{u}' for u in UP}, open(H / 'files46.json', 'w')); print(len(D['ads']), 'ads')

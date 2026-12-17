"""Briefs do Growth (17/12): pastas em ads/em-aprovacao/sportdna, mídia da Mesa (só formato principal) e manifesto."""
import json, re, hashlib, shutil, subprocess
from pathlib import Path
from PIL import Image
H = Path(__file__).resolve().parent; SC = H.parent; S = SC / 'social'; OUT = H / 'out17'; M = SC / 'mesa/media'
RAW = 'https://raw.githubusercontent.com/gtorniero/beyondtheworkproject/social/'
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
def h(x): return hashlib.md5(json.dumps(x, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:10]
def url(base, camp, term, v): return f'https://sportdna.com.br/{base}/?utm_source=meta&utm_medium=paid_social&utm_campaign={camp}&utm_term={term}&utm_content={v}'
CORPO = ('Peso, cabeça, corda e tensão mudam o seu jogo, e uma escolha errada anula as outras. Em 3 minutos, o RACKET DNA cruza as suas respostas com 183 raquetes medidas '
         'e mostra o seu DNA de jogo e as 10 raquetes do seu perfil.\nPrévia grátis, sem cadastro. Relatório completo por R$ 24,99, pagamento único.')
NOTA_10 = ('O brief falava em "as 3 raquetes do seu jogo". A prévia e o relatório de hoje entregam as 10 raquetes do perfil (entre 183, com o match de cada uma), '
           'por isso o texto e a tela dizem 10. Tela real da prévia nova (DNA de jogo) e do ranking do relatório (nomes borrados).')
A = [
 dict(id='ADC-RK-20-D', v='ADC-RK-20-D-v1', brief='B1a', nome='R$ 2.000 numa raquete errada?', fmt='reel', dur=15.0,
      files=[('ADC-RK-20-D-v1_reels-stories-9x16.mp4', 'Reels e Stories 9:16 (15 s, música Mixkit do início ao fim, sem voz)'), ('ADC-RK-20-D-v1_capa-9x16.jpg', 'capa')],
      tit='Não erre na raquete', txt='R$ 2.000 numa raquete errada? 🎾\n' + CORPO, u=url('racket', 'racket_var_1712', 'raquete-errada', 'ADC-RK-20-D-v1'),
      notes='Variação só de gancho do RK-20-A (melhor gancho: 37% assistem 25%). Corpo atualizado para a prévia nova: o RK-20-A ainda mostra a prévia antiga (DNA Score 94%, "as 3 raquetes"). ' + NOTA_10
            + ' Quadra: Mixkit 869 e 880. Música: Mixkit "I Do!" (inédita nos ads).'),
 dict(id='ADC-RK-20-E', v='ADC-RK-20-E-v1', brief='B1b', nome='Teste antes de comprar', fmt='reel', dur=15.0,
      files=[('ADC-RK-20-E-v1_reels-stories-9x16.mp4', 'Reels e Stories 9:16 (15 s, música Mixkit do início ao fim, sem voz)'), ('ADC-RK-20-E-v1_capa-9x16.jpg', 'capa')],
      tit='Teste antes de comprar', txt='Teste antes de comprar. 🎾\n' + CORPO, u=url('racket', 'racket_var_1712', 'teste-antes', 'ADC-RK-20-E-v1'),
      notes='Par do D, muda só o gancho. ' + NOTA_10 + ' Quadra: Mixkit 45496 e 879 (troquei um clipe que mostrava logo de marca na camiseta). Música: Mixkit "Minimal Techno 01" (inédita).'),
 dict(id='ADC-RK-20-F', v='ADC-RK-20-F-v1', brief='B2', nome='Não compre antes do teste (estático 1:1)', fmt='adaptacao',
      files=[('ADC-RK-20-F-v1_feed-1x1.png', 'Feed 1:1 (formato principal)')],
      tit='Não compre antes do teste', txt='Não compre sua raquete antes do teste. 🎾\n' + CORPO, u=url('racket', 'racket_var_1712', 'nao-compre-1x1', 'ADC-RK-20-F-v1'),
      notes='Mesmo mote do RK-20-A, em estático 1:1 pra testar Feed contra Reels. Telas reais: DNA de jogo (prévia grátis) e ranking das 10 (relatório). ' + NOTA_10),
 dict(id='ADC-RK-02', v='ADC-RK-02-v3', brief='B3', nome='A raquete certa para o seu jogo e para o seu braço (números de hoje)', fmt='reel', dur=6.0,
      files=[('ADC-RK-02-v3_video-stories-reels-9x16.mp4', 'Reels e Stories 9:16 (motion de 6 s, mudo, como o v2)'), ('ADC-RK-02-v3_stories-reels-9x16.png', 'estático 9:16 (último quadro)'), ('ADC-RK-02-v3_capa-9x16.jpg', 'capa')],
      tit='As 10 raquetes do seu perfil',
      txt=('Qual raquete combina com o seu jogo e com o seu braço? 🎾\nComprar pela vitrine é chute: peso, cabeça, corda e tensão mudam tudo. '
           'O RACKET DNA cruza as suas respostas com 183 raquetes medidas e 379 casos de especialistas e mostra as 10 raquetes do seu perfil.\n'
           'Prévia grátis antes de pagar. Relatório completo por R$ 24,99, pagamento único.'),
      u=url('racket', 'racket_teste_braco', 'jogo-braco', 'ADC-RK-02-v3'),
      notes=('O brief pedia só copy nova sobre o mesmo vídeo, mas o vídeo do v2 (o que está no ar) ainda mostra R$ 19,99, "670 avaliações" e "5 MIN". '
             'Hoje o site diz R$ 24,99, 776 avaliações e 3 minutos. Refiz o motion igual, só com os números de hoje, pra arte não contradizer o texto. '
             'Título: o brief pedia "As 3 raquetes do seu jogo"; virou "As 10 raquetes do seu perfil" (o relatório de hoje entrega 10).')),
 dict(id='ADC-SF-13', v='ADC-SF-13-v3', brief='B4', nome='Sua prancha tem o volume certo? + oferta', fmt='reel', dur=12.0,
      files=[('ADC-SF-13-v3_reels-stories-9x16.mp4', 'Reels e Stories 9:16 (12 s, mesma música do v2)'), ('ADC-SF-13-v3_capa-9x16.jpg', 'capa')],
      tit='O seu volume certo',
      txt=('Sua prancha tem o volume certo? 🏄\nO volume ajuda a decidir se você rema e entra na onda. Em 3 minutos, o SURF DNA calcula o seu pelo seu peso, nível e mar.\n'
           'Prévia grátis, sem cadastro. Relatório completo por R$ 19,99, pagamento único.'),
      u=url('surf', 'sf_volume', 'volume-oferta', 'ADC-SF-13-v3'),
      notes=('O SF-13-v2 aprovado (13/12) com a oferta "Relatório R$ 19,99" na última cena (aparece aos 6 s e fica até o fim) e no texto. Preço conferido hoje em sportdna.com.br/surf ("Acertar custa R$ 19,99"). '
             'O brief sugeria o ID SF-13-v2, que já existe; virou v3. Também desfoquei a legendinha do site sob a ilustração da prancha, que fala em IA.')),
]
ent = []; UP = []
for a in A:
    d = S / 'ads/em-aprovacao/sportdna' / a['v']; d.mkdir(parents=True, exist_ok=True)
    for f, _ in a['files']: shutil.copy(OUT / f, d)
    (d / 'LEIA-ME.md').write_text(f'''# {a['v']} · {'SURF' if 'SF' in a['id'] else 'RACKET'} · {a['nome']}

Versão: {a['v']} · SPORT DNA · aguardando aprovação na Mesa (brief {a['brief']} do Growth, revisão semanal de 17/12). Só o formato principal vai pra Mesa; as outras dimensões saem depois da aprovação.

- **Título:** {a['tit']}
- **Botão do anúncio:** Saiba mais
- **URL final:** {a['u']}
- **Rótulo de IA:** NÃO (sem voz, sem pessoa gerada)

## Texto principal

{a['txt']}

## Notas

{a['notes']}

## Arquivos

''' + '\n'.join(f'- `{f}`: {w}' for f, w in a['files']) + '\n\nNada foi enviado à conta de anúncios.\n')
    v = a['v']
    if a['fmt'] == 'reel':
        mp4 = [f for f, _ in a['files'] if f.endswith('.mp4')][0]; cap = [f for f, _ in a['files'] if 'capa' in f][0]
        ff('-i', OUT / mp4, '-vf', 'scale=720:-2', '-c:v', 'libx264', '-crf', 24, *(['-c:a', 'aac', '-b:a', '128k'] if 'RK-02' not in v else ['-an']), '-movflags', '+faststart', M / f'{v}.mp4')
        Image.open(OUT / cap).convert('RGB').resize((720, 1280)).save(M / f'{v}-capa.jpg', quality=86); UP += [f'{v}.mp4', f'{v}-capa.jpg']
        e = dict(fmt='reel', media=[f'{v}.mp4'], cover=f'{v}-capa.jpg', duration=a['dur'])
        formato = f"Vídeo 9:16 · {a['dur']:.0f} s" + (' · mudo' if 'RK-02' in v else ' · música Mixkit, sem voz')
    else:
        Image.open(OUT / a['files'][0][0]).convert('RGB').resize((900, 900)).save(M / f'{v}-1x1.jpg', quality=88); UP.append(f'{v}-1x1.jpg')
        imgs = [{'src': f'{v}-1x1.jpg', 'label': 'Feed 1:1', 'w': '100%'}]
        e = dict(fmt='adaptacao', media=[f'{v}-1x1.jpg'], cover=f'{v}-1x1.jpg', previews=[f'{v}-1x1.jpg'], duration=None, imgs=imgs)
        formato = 'Estático 1:1 (formato principal).'
    x = dict(id=a['v'][:-3], brand='SPORT DNA', lote='growth-1712', title=f"{'SURF' if 'SF' in v else 'RACKET'} · {a['nome']}", version=v, v=int(v[-1]), formato=formato,
             objetivo='Compra do relatório (RACKET R$ 24,99; SURF R$ 19,99). CPA alvo até R$ 15,62 no RACKET.', publico='O do conjunto atual da campanha.',
             hipotese={'B1a': 'Gancho de custo sobre o corpo do RK-20-A.', 'B1b': 'Gancho de ordem ("antes de comprar") sobre o corpo do RK-20-A.', 'B2': 'Mesmo mote em estático, Feed contra Reels.',
                       'B3': 'Melhor CPA (RK-02-v2) com texto na fórmula dor → motivo → entrega → preço.', 'B4': 'Teste mais barato do SURF (SF-13) com a oferta explícita.'}[a['brief']],
             copy=a['txt'], titulo=a['tit'], cta='Botão do anúncio: Saiba mais.', url=a['u'], direitos=['Telas reais do site; quadra e música de banco Mixkit; sem voz; sem IA.'],
             notes=a['notes'], producao='pronto para revisão', mudou=f"Brief {a['brief']} do Growth (17/12).", arquivos=[{'label': 'LEIA-ME', 'path': f"{RAW}ads/em-aprovacao/sportdna/{v}/LEIA-ME.md"}], **e)
    x['hash'] = h(x); ent.append(x)
RX = r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
p = SC / 'mesa/index.html'; s = p.read_text(); D = json.loads(re.search(RX, s, re.S).group(2))
ids = {x['id'] for x in ent}
D['ads'] = [a for a in D['ads'] if a['id'] not in ids] + ent
D['adsLote'] = ['17/12 · Briefs do Growth (revisão semanal): 2 ganchos novos do RK-20-A (D e E), o mesmo mote em estático 1:1 (F), o RK-02 com texto novo e o SF-13 com a oferta.',
                'O RK-20-A e o RK-02-v2 ainda mostram a prévia antiga e o preço antigo (R$ 19,99, "as 3 raquetes"). As versões novas usam o que o site mostra hoje: R$ 24,99 e as 10 raquetes do perfil.',
                'Os RK-45/46/47 já foram aprovados e estão com o Growth.']
s = re.sub(RX, lambda m: m.group(1) + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + m.group(3), s, flags=re.S)
p.write_text(s); json.dump({f'media/{u}': f'mesa/media/{u}' for u in UP}, open(H / 'files17.json', 'w')); print(len(ent), 'ads', UP)

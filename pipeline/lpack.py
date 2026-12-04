"""Lançamento Retrozap (09/12) + RACKET (brief Growth 04/12): pack RZ-LANCAMENTO (orgânico), ads/em-aprovacao (ADs) e entradas da Mesa.
Uso: python3 lpack.py <mesa_index.html base>  → grava work/mesa/index.html e work/lanc/files.json"""
import json, re, csv, io, hashlib, subprocess, shutil, sys
from pathlib import Path
from PIL import Image
L = Path(__file__).resolve().parent; W = L.parent; S = W.parent / 'social'; OUT = L / 'out'; MED = W / 'mesa' / 'media'
PK = S / 'packs' / 'RZ-LANCAMENTO'; RAW = 'https://raw.githubusercontent.com/gtorniero/beyondtheworkproject/social'
H5 = lambda p: hashlib.md5(Path(p).read_bytes()).hexdigest()[:10]
DOW = {7: 'seg', 8: 'ter', 9: 'qua', 10: 'qui', 11: 'sex', 12: 'sáb', 13: 'dom'}
BAN = re.compile(r'exemplo|simula|fict[ií]c|wrapped|spotify|feito por ia', re.I)
CTAG = '\n\nFaça a do seu grupo: link na bio.\n#retrozap #retrospectiva2026 #grupodeamigos #whatsapp'
# ---------------- ORGÂNICO ----------------
ORG = [
 dict(id='R-T1', d=7, h='18h', f='story', t='Teaser: quarta tem novidade no seu grupo (faltam 2 dias)', serie='rz-lanc-teaser', files=['R-T1.png'],
      cap='(story, sem legenda; adesivo de lembrete/contagem regressiva para qua 09/12, 12h)',
      obs='Teaser 1/2. Pré-lançamento: o ritmo é 1 story por dia. Se for o único story do dia, entra no lugar do R-S29, senão vai depois dele.'),
 dict(id='R-T2', d=8, h='18h', f='story', t='Teaser: seu grupo vai ganhar troféu (amanhã)', serie='rz-lanc-teaser', files=['R-T2.png'],
      cap='(story, sem legenda; enquete "Quem leva o Tagarela no seu grupo?" e adesivo de contagem regressiva)', obs='Teaser 2/2.'),
 dict(id='R-L1', d=9, h='19h45', f='reel', t='Lançamento: a retrospectiva do seu grupo chegou (tela real)', serie='rz-lanc-tela', files=['R-L1.mp4'],
      cap='Chegou: a retrospectiva do seu grupo de WhatsApp. 🏆\nExporta a conversa, cada um leva um troféu e o grupo inteiro vê o ano de vocês em números, com ranking contra o Brasil.\n\nManda no grupo e marca quem vai levar o Tagarela 👇\nO 1º grupo é grátis: link na bio.\n#retrozap #retrospectiva2026 #grupodeamigos #whatsapp #lancamento',
      obs='DIA DO LANÇAMENTO. Tela real do produto (grupo de demonstração do site), vídeo real "como exportar", cards reais. Sem voz. Música Mixkit 1063. Ocupa o reel do dia: o R-R19 (S05) vai para 14/12.'),
 dict(id='R-L2', d=9, h='12h30', f='carrossel', t='Lançamento: como funciona em 3 passos + o que você recebe', serie='rz-lanc-3passos', files=[f'R-L2-{i}.png' for i in range(1, 7)],
      cap='Como fazer a retrospectiva do seu grupo, em 3 passos. 🏆\n1. Exporte a conversa do grupo (sem mídia).\n2. Abra o retrozap.com.br e escolha o arquivo.\n3. Revele os troféus, um por um.\n\nVocê recebe o quadro de troféus, o ranking contra o Brasil, as mais faladas e os números do ano, tudo em card pra mandar no grupo.\n\n🔖 Salva pra fazer no fim do ano.\nO 1º grupo é grátis: link na bio.\n#retrozap #retrospectiva2026 #grupodeamigos #whatsapp',
      obs='Carrossel 4:5 com telas reais. Último card é o CTA.'),
 dict(id='R-LS1', d=9, h='12h', f='story', t='Lançamento · story 1/4: chegou', serie='rz-lanc-stories', files=['R-LS1.png'], cap='(story 1 de 4, sem legenda)', obs='Sequência do lançamento: 1 → 2 → 3 → 4. Substitui o R-S31 (S05) neste dia; o teto é de 4 stories.'),
 dict(id='R-LS2', d=9, h='12h', f='story', t='Lançamento · story 2/4: quem é o Tagarela do seu?', serie='rz-lanc-stories', files=['R-LS2.png'], cap='(story 2 de 4; adesivo de pergunta "Quem é o Tagarela do seu grupo?")', obs='Card real do quadro de troféus.'),
 dict(id='R-LS3', d=9, h='12h', f='story', t='Lançamento · story 3/4: promo (escolha A com preço ou B sem preço)', serie='rz-lanc-stories', files=['R-LS3-A.png', 'R-LS3-B.png'],
      cap='(story 3 de 4, sem legenda. Gui escolhe A ou B)', obs='A: "R$ 8,99 até 31/12" (pedido do Growth). B: sem preço ("O 1º grupo é grátis"), pela regra de orgânico sem preço (comentário do R-C12). Publicar só a escolhida.'),
 dict(id='R-LS4', d=9, h='12h', f='story', t='Lançamento · story 4/4: faça a do seu grupo (link)', serie='rz-lanc-stories', files=['R-LS4.png'], cap='(story 4 de 4; adesivo de link retrozap.com.br no espaço tracejado)', obs='O espaço tracejado é para o adesivo de link.'),
 dict(id='R-L3', d=10, h='19h45', f='reel', t='Casal: quem manda mais te amo? (tela real)', serie='rz-lanc-tela', files=['R-L3.mp4'],
      cap='Quem manda mais "te amo" aí? 💌\nNa retrospectiva de casal, cada um vira troféu, com placar: coração, bom dia, mensagem por mensagem.\n\nManda pro seu amor e confiram 👇\nLink na bio.\n#casal #namorados #retrozap #retrospectiva2026',
      obs='Tela real (casal de demonstração do site). Sem preço. Música Mixkit 644.'),
 dict(id='R-LS5', d=10, h='18h', f='story', t='Story: quem é o fantasma do seu grupo?', serie='rz-lanc-stories', files=['R-LS5.png'], cap='(story; adesivo de pergunta)', obs='Entra depois da sequência do S05 do dia (teto de 4).'),
 dict(id='R-L4', d=11, h='19h45', f='reel', t='O fantasma do grupo (cards reais)', serie='rz-lanc-tela', files=['R-L4.mp4'],
      cap='Quem é o fantasma do seu grupo? 👻\nVisualiza tudo, não responde nada. Agora tem troféu pra isso.\n\nMarca o fantasma aqui 👇' + CTAG,
      obs='Ocupa o reel do dia: o R-R20 (S05) precisa de outra data.'),
 dict(id='R-LS6', d=11, h='18h', f='story', t='Story: quem manda mais te amo aí?', serie='rz-lanc-stories', files=['R-LS6.png'], cap='(story; adesivo de enquete)', obs=''),
 dict(id='R-L5', d=12, h='19h45', f='reel', t='Seu grupo contra o Brasil (ranking)', serie='rz-lanc-tela', files=['R-L5.mp4'],
      cap='Seu grupo ganha do Brasil? 🇧🇷\nRisada, áudio, madrugada: o Retrozap compara o seu grupo com os outros grupos do Brasil.\n\nManda no grupo e vê se vocês entram no top 👇' + CTAG, obs=''),
 dict(id='R-LS7', d=12, h='18h', f='story', t='Story: seu grupo ganha do Brasil?', serie='rz-lanc-stories', files=['R-LS7.png'], cap='(story; adesivo de enquete)', obs=''),
 dict(id='R-L6', d=13, h='19h45', f='reel', t='Retrospectiva musical × a do grupo', serie='rz-lanc-tela', files=['R-L6.mp4'],
      cap='Você já viu a sua retrospectiva musical. 🎧\nE o que o seu grupo falou em 2026? Troféu pra cada um e as mais faladas do ano.' + CTAG,
      obs='Gancho da retrospectiva musical, sem citar marca nem logo de app de música. Ocupa o reel do dia: o R-R21 (S05) precisa de outra data.'),
 dict(id='R-LS8', d=13, h='18h', f='story', t='Story: agora a retrospectiva do grupo', serie='rz-lanc-stories', files=['R-LS8.png'], cap='(story; adesivo de link)', obs=''),
]
# ---------------- ADS ----------------
U = 'utm_source=meta&utm_medium=paid_social'
RZD = ['Tela real do produto (grupo/casal de demonstração do site), cards reais exportados do app. Sem voz, sem rosto, sem pessoa gerada por IA.', 'Nenhum dado real de usuário. Sem nome nem logo de app de música.']
RKD = ['Telas reais do teste em sportdna.com.br/racket (o selo de preço do relatório foi coberto). Nas cores da página do RACKET.', 'Sem voz. Sem preço no criativo. Sem marca paga.']
ADS = [
 dict(id='ADC-RZ-33', br='retrozap', camp='rz_lanc_musical', term='musical', files=['ADC-RZ-33.mp4', 'ADC-RZ-33-1x1.png'], d=RZD, titulo='E a retrospectiva do seu grupo?',
      title='Lançamento · conceito 1: retrospectiva musical × do grupo', cta='Na arte: "Teste agora". Botão do anúncio: Saiba mais.', casal=False,
      copy='Sua retrospectiva musical já saiu. E a do seu grupo? 🏆\nO Retrozap transforma a conversa do grupo em troféus, ranking contra o Brasil e cards pra mandar no grupo.\nO 1º grupo é grátis.',
      nota='O brief pedia "Seu Spotify já contou". Troquei por "Sua retrospectiva musical já saiu", porque o mesmo brief proíbe nome ou logo do Spotify na arte.'),
 dict(id='ADC-RZ-34', br='retrozap', camp='rz_lanc_promo', term='899', files=['ADC-RZ-34.mp4', 'ADC-RZ-34-1x1.png'], d=RZD, titulo='R$ 8,99 até 31/12',
      title='Lançamento · conceito 2: R$ 8,99 até 31/12, o grupo inteiro', cta='Na arte: "Teste agora". Botão do anúncio: Saiba mais.', casal=False,
      copy='A retrospectiva do grupo inteiro por R$ 8,99, até 31/12. 🏆\nTroféu pra cada um, ranking contra o Brasil e os números do ano. De R$ 13,99, no Pix ou no cartão.\nO 1º grupo é grátis.',
      nota='O preço só aparece no fim do vídeo (o Gui pediu, em 18/11, que o preço não abrisse o anúncio).'),
 dict(id='ADC-RZ-35', br='retrozap', camp='rz_lanc_casal', term='jantar', files=['ADC-RZ-35.mp4', 'ADC-RZ-35-1x1.png'], d=RZD, titulo='Quem paga o jantar em 2026?',
      title='Lançamento · conceito 3: casal, quem paga o jantar em 2026?', cta='Na arte: "Teste o de vocês". Botão do anúncio: Saiba mais.', casal=True,
      copy='Quem paga o jantar em 2026? 🍝\nO recibo do amor, o placar e o mapa astral do WhatsApp de vocês dois.\nRetrospectiva de casal por R$ 8,99, até 31/12.',
      nota='Preço da promo no fim do vídeo e no rodapé do 1:1, como pedido no brief.'),
 dict(id='ADC-RZ-03-D', br='retrozap', camp='rz_casal_estatico', term='bomdia', files=['ADC-RZ-03-D.mp4'], d=RZD, titulo='Quem dá bom dia primeiro?',
      title='Casal · variação de gancho do RZ-03 (o que vendeu): quem dá bom dia primeiro?', cta='Na arte: "Teste agora". Botão do anúncio: Saiba mais.', casal=True,
      copy='Quem dá bom dia primeiro no casal de vocês? ☀️\nCoração, bom dia, mensagem: tudo vira troféu, com placar.\nTeste o de vocês.', nota='Sem preço, como no RZ-03 (o CTR caiu com preço).'),
 dict(id='ADC-RZ-03-E', br='retrozap', camp='rz_casal_estatico', term='falamais', files=['ADC-RZ-03-E.mp4'], d=RZD, titulo='Quem fala mais no casal?',
      title='Casal · variação de gancho do RZ-03: quem fala mais no casal?', cta='Na arte: "Teste agora". Botão do anúncio: Saiba mais.', casal=True,
      copy='Quem fala mais no casal de vocês? 💬\nMensagem por mensagem, um contra o outro, e o mapa astral do WhatsApp de vocês dois.\nTeste o de vocês.', nota='Sem preço.'),
 dict(id='ADC-RK-19-A', br='sportdna', camp='rk_hexagono', term='6lados', files=['ADC-RK-19-A.mp4'], d=RKD, titulo='Seu jogo tem 6 lados',
      title='RACKET · RK-19 hexágono · gancho A: seu jogo tem 6 lados', cta='Na arte: "Teste o seu agora". Botão do anúncio: Saiba mais.', rk=True,
      copy='Seu jogo tem 6 lados. 🎾\nPotência, controle, spin, conforto, manobra e estabilidade: o RACKET DNA desenha o seu hexágono e mostra a raquete ideal pra ele.\nPrévia grátis.', nota=''),
 dict(id='ADC-RK-19-B', br='sportdna', camp='rk_hexagono', term='atrapalha', files=['ADC-RK-19-B.mp4'], d=RKD, titulo='Qual lado a raquete atrapalha?',
      title='RACKET · RK-19 hexágono · gancho B: qual lado a raquete atrapalha?', cta='Na arte: "Teste o seu agora". Botão do anúncio: Saiba mais.', rk=True,
      copy='Qual lado do seu jogo a sua raquete atrapalha? 🎾\nO RACKET DNA compara a sua atual com a ideal para o seu perfil de jogo.\nAvalie a sua grátis.', nota=''),
 dict(id='ADC-RK-19-C', br='sportdna', camp='rk_hexagono', term='3min', files=['ADC-RK-19-C.mp4'], d=RKD, titulo='Seu hexágono em 3 minutos',
      title='RACKET · RK-19 hexágono · gancho C: seu hexágono em 3 minutos', cta='Na arte: "Teste o seu agora". Botão do anúncio: Saiba mais.', rk=True,
      copy='Seu hexágono de jogo em 3 minutos. 🎾\nResponda sobre o seu jogo e o seu braço e veja o seu perfil, com a raquete ideal.\nPrévia grátis, sem cadastro.', nota=''),
 dict(id='ADC-RK-02-NT-A', br='sportdna', camp='rk_natal', term='descubra', files=['ADC-RK-02-NT-A-v1_feed-1x1.png'], d=RKD, titulo='Vai dar raquete de Natal?',
      title='RACKET · RK-02 Natal · oferta A: descubra a certa antes', cta='Na arte: "Teste o seu agora". Botão do anúncio: Saiba mais.', rk=True,
      copy='Vai dar raquete de Natal? Descubra a certa antes. 🎄🎾\nFaça o teste com quem vai ganhar: o RACKET DNA mostra as raquetes que combinam com o jogo dele.\nPrévia grátis.', nota='Natal liberado desde 01/12.'),
 dict(id='ADC-RK-02-NT-B', br='sportdna', camp='rk_natal', term='presente', files=['ADC-RK-02-NT-B-v1_feed-1x1.png'], d=RKD, titulo='O teste que acerta o presente',
      title='RACKET · RK-02 Natal · oferta B: o teste que acerta o presente', cta='Na arte: "Teste o seu agora". Botão do anúncio: Saiba mais.', rk=True,
      copy='O teste que acerta o presente. 🎁🎾\nCorpo, braço e jogo de quem vai ganhar, cruzados com 183 raquetes medidas.\nPrévia grátis.', nota='Natal liberado desde 01/12.'),
 dict(id='ADC-RK-06-PAIS', br='sportdna', camp='rk_idolo', term='pais', files=['ADC-RK-06-PAIS.mp4'], d=RKD, titulo='A raquete do ídolo serve pro seu filho?',
      title='RACKET · RK-06 raquete do ídolo · público: pais de jogador júnior', cta='Na arte: "Teste o seu agora". Botão do anúncio: Saiba mais.', rk=True,
      copy='Seu filho quer a raquete do ídolo? 🎾\nPesada demais, o golpe atrasa. Faça o teste com ele e veja as raquetes que combinam com o jogo dele.\nPrévia grátis.', nota=''),
 dict(id='ADC-RK-06-INI', br='sportdna', camp='rk_idolo', term='iniciante', files=['ADC-RK-06-INI.mp4'], d=RKD, titulo='Começando no tênis?',
      title='RACKET · RK-06 raquete do ídolo · público: iniciante adulto', cta='Na arte: "Teste o seu agora". Botão do anúncio: Saiba mais.', rk=True,
      copy='Começando no tênis? Não copie a raquete do ídolo. 🎾\nA dele é para outro jogo. O RACKET DNA acha a do seu nível.\nPrévia grátis.', nota=''),
]

def dur(p): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)]))
def mesa_media(src, nm):
    src = Path(src); UP.append('media/' + nm)
    if src.suffix == '.mp4':
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(src), '-vf', 'scale=720:-2', '-c:v', 'libx264', '-crf', '24', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', str(MED / nm)], check=True)
        cp = nm.replace('.mp4', '-capa.jpg'); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '0.4', '-i', str(MED / nm), '-frames:v', '1', str(MED / cp)], check=True); UP.append('media/' + cp); return cp
    Image.open(src).convert('RGB').save(MED / nm, quality=88); return nm

UP = []
if __name__ == '__main__':
    base = Path(sys.argv[1]); s = base.read_text(); RX = r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
    m = re.search(RX, s, re.S); D = json.loads(m.group(2))
    # ---- pack orgânico
    for sub in ('reels', 'carrosseis', 'stories'): (PK / 'retrozap' / sub).mkdir(parents=True, exist_ok=True)
    rows = []; st = []; leg = ['RETROZAP · LANÇAMENTO (07 a 13/12/2026) · aguardando aprovação na Mesa', 'Reels 1080×1920, 30 fps, H.264, com música de banco (Mixkit). Sem voz. Carrossel 1080×1350. Stories 1080×1920.', '']
    SUB = {'reel': 'reels', 'carrossel': 'carrosseis', 'story': 'stories'}
    DAYKEY = {d: str(d - 7) for d in range(7, 14)}  # Mesa S05: 1 = 08/12 ... 7 = 14/12; 0 = 07/12
    for o in ORG:
        assert not BAN.search(o['cap'] + o['t']), o['id']
        if o['id'] not in ('R-LS3',): assert 'R$' not in o['cap'], o['id']
        sub = SUB[o['f']]; dst = PK / 'retrozap' / sub; v = f"LZ-{o['id']}-v1"
        for f in o['files']: shutil.copy(OUT / f, dst / f)
        data = f"{o['d']:02d}/12/2026 ({DOW[o['d']]})"
        rows.append(dict(data=data, hora=o['h'], marca='Retrozap', formato=o['f'], peca=o['id'], versao=v, como='postar.py', arquivos=', '.join(o['files']),
                         links=' '.join(f'{RAW}/packs/RZ-LANCAMENTO/retrozap/{sub}/{f}' for f in o['files']), adesivo='', titulo=o['t'], serie=o['serie'], observacao=o['obs']))
        st.append(dict(peca=o['id'], marca='Retrozap', formato=o['f'], dia=f"{DOW[o['d']]} {o['d']:02d}/12", hora=o['h'], versao=v, liberado=False, status_mesa='aguardando aprovação na Mesa'))
        leg += [f"{v} · {DOW[o['d']]} {o['d']:02d}/12 · {o['h']} · {o['f'].upper()} · {o['t']}", 'Arquivos: ' + ', '.join(o['files']), '', 'LEGENDA', o['cap'], '', 'Notas: ' + (o['obs'] or '-'), '', '-' * 60, '']
        # Mesa
        e = dict(id=o['id'], brand='Retrozap', fmt=o['f'], day=int(DAYKEY[o['d']]), dia=f"{DOW[o['d']]} {o['d']:02d}/12", slot=o['h'], title=o['t'],
                 kind={'story': 'story'}.get(o['f'], 'lancamento'), caption=o['cap'], notes=o['obs'], version=v, v=1, sticker='', mudou='Peça nova: lançamento do Retrozap (brief do Growth, 04/12).',
                 hash=H5(OUT / o['files'][0]))
        if o['f'] == 'reel':
            nm = f"LZ-{o['id']}.mp4"; cp = mesa_media(OUT / o['files'][0], nm)
            e.update(media=[nm], poster=cp, cover=cp, cover45=cp, duration=round(dur(OUT / o['files'][0]), 1))
        else:
            nms = [mesa_media(OUT / f, f"LZ-{Path(f).stem}.jpg") for f in o['files']]
            e.update(media=nms, previews=nms, duration=None)
            if o['f'] == 'story': e['frames'] = len(nms)
        D['pieces'] = [x for x in D['pieces'] if x['id'] != o['id']]; D['pieces'].append(e)
    hdr = list(rows[0].keys())
    w = io.StringIO(); cw = csv.DictWriter(w, fieldnames=hdr, lineterminator='\n'); cw.writeheader(); cw.writerows(rows); (PK / 'agenda.csv').write_text(w.getvalue())
    (PK / 'STATUS.json').write_text(json.dumps(dict(pack='RZ-LANCAMENTO', liberadas=0, total=len(st), pecas=st), ensure_ascii=False, indent=1))
    (PK / 'retrozap' / 'LEGENDAS.txt').write_text('\n'.join(leg))
    (PK / 'LEIA-ME.md').write_text('# RZ-LANCAMENTO · Retrozap, lançamento em qua 09/12\n\nPeças orgânicas de 07 a 13/12 (brief do Growth, 04/12). Telas reais do produto, cards reais, sem voz, música de banco. '
                                   'Nada sai antes da aprovação do Gui na Mesa (liberado=false).\n\nConflitos com o S05 (o teto é 1 reel por dia e 4 stories por dia): o R-L1, de 09/12, ocupa o reel do dia, e o R-R19 vai para 14/12; o R-L4 (11/12) e o R-L6 (13/12) caem nos dias do R-R20 e do R-R21, que precisam de nova data; a sequência de stories do lançamento substitui o R-S31 em 09/12.\n')
    D['days'].setdefault('0', 'Dia 0 · seg 07/12 · teaser Retrozap')
    # ---- ADS
    lote = []
    for a in reversed(ADS):
        assert not BAN.search(a['copy'] + a['title']), a['id']
        v = a['id'] + '-v1'; dst = S / 'ads' / 'em-aprovacao' / a['br'] / v; dst.mkdir(parents=True, exist_ok=True)
        host = 'sportdna.com.br/racket/' if a['br'] == 'sportdna' else 'retrozap.com.br/'
        url = f"https://{host}?{'m=casal&' if a.get('casal') else ''}{U}&utm_campaign={a['camp']}&utm_term={a['term']}&utm_content={v}"
        arq = []; mm = []; imgs = []
        for f in a['files']:
            p = OUT / f
            if p.suffix == '.mp4':
                nf = f'{v}_reels-stories-9x16.mp4'; shutil.copy(p, dst / nf); arq.append(f'- `{nf}`: vídeo 9:16, {dur(p):.0f} s, música de banco, sem voz.')
                nm = f'{v}.mp4'; cp = mesa_media(p, nm); mm.append(nm)
            else:
                nf = f'{v}_feed-1x1.png'; shutil.copy(p, dst / nf); arq.append(f'- `{nf}`: estático 1:1.')
                nm = mesa_media(p, f'{v}-1x1.jpg'); mm.append(nm); imgs.append(dict(src=nm, label='Estático 1:1 (feed)', w='100%'))
        (dst / 'LEIA-ME.md').write_text(f"# {a['id']} · {a['title']}\n\nVersão: {v} · aguardando aprovação na Mesa · brief do Growth (04/12)\n\n- **CTA:** {a['cta']}\n- **URL final:** {url}\n"
                                        + (f"- **Nota:** {a['nota']}\n" if a['nota'] else '') + f"\n## Copy\n\n{a['copy']}\n\nTítulo: {a['titulo']}\n\n## Arquivos\n\n" + '\n'.join(arq)
                                        + "\n\nSem voz de IA, sem rosto ou pessoa gerada por IA: não precisa do rótulo de IA da Meta.\n\nNada foi enviado à conta de anúncios.\n")
        vid = [x for x in mm if x.endswith('.mp4')]
        e = dict(id=a['id'], brand='SPORT DNA' if a['br'] == 'sportdna' else 'Retrozap', lote='brief-0412', title=a['title'], version=v, v=1,
                 objetivo=('Vender o relatório RACKET DNA a partir da prévia grátis.' if a['br'] == 'sportdna' else ('Vender a retrospectiva de casal (lançamento).' if a.get('casal') else 'Lançamento: retrospectivas de grupo (1º grátis) e venda a R$ 8,99 até 31/12.')),
                 publico=('Pais de jogador júnior.' if 'PAIS' in a['id'] else 'Iniciantes adultos no tênis.' if 'INI' in a['id'] else 'Tenistas amadores de 25 a 55 anos.' if a['br'] == 'sportdna' else 'Casais de 20 a 40 anos.' if a.get('casal') else 'Grupos de amigos e família, 18 a 45 anos.'),
                 hipotese='Brief do Growth (04/12): ' + a['title'], copy=a['copy'], titulo=a['titulo'], cta=a['cta'], url=url, direitos=a['d'], notes=a['nota'], producao='pronto para revisão',
                 mudou='Peça nova (brief do Growth, 04/12).', arquivos=[dict(label='LEIA-ME', path=f"{RAW}/ads/em-aprovacao/{a['br']}/{v}/LEIA-ME.md")], hash=H5(OUT / a['files'][0]))
        if vid:
            e.update(fmt='reel', media=vid, cover=vid[0].replace('.mp4', '-capa.jpg'), duration=round(dur(OUT / a['files'][0]), 1),
                     formato='Vídeo 9:16 · música de banco' + (' + estático 1:1' if imgs else '') + '. Outras dimensões depois da aprovação.')
            if imgs: e['imgs'] = imgs
        else:
            e.update(fmt='adaptacao', media=[imgs[0]['src']], cover=imgs[0]['src'], previews=[imgs[0]['src']], imgs=imgs, duration=None, formato='Estático 1:1 (formato principal). Outras dimensões depois da aprovação.')
        D['ads'] = [x for x in D['ads'] if x['id'] != a['id']]; D['ads'].insert(0, e)
    D['adsLote'] = ['04/12 · Brief do Growth. LANÇAMENTO RETROZAP (qua 09/12): conceito 1 "retrospectiva musical × do grupo", 2 "R$ 8,99 até 31/12" (preço no fim), 3 casal "quem paga o jantar em 2026?" com preço; RZ-03-D/E (casal, sem preço). '
                    'RACKET: RK-19 hexágono A/B/C, RK-02 Natal A/B (1:1), RK-06 ídolo para pais de júnior e iniciante adulto. Só o formato principal.'] + D.get('adsLote', [])
    D['rodada'] = D.get('rodada', 0) + 1
    js = json.dumps(D, ensure_ascii=False).replace('</', '<\\/'); s = s[:m.start(2)] + js + s[m.end(2):]; (W / 'mesa' / 'index.html').write_text(s)
    (L / 'files.json').write_text(json.dumps({x: 'work/mesa/' + x for x in UP})); print('ok', len(UP), 'pieces', len(D['pieces']), 'ads', len(D['ads']))

"""SPORT DNA · Pack Semanal 03. Archivo ExtraBold / DM Sans / JetBrains Mono; Syne só em números de destaque e logos.
Marca-mãe ~90% preto, branco e off-white; cor do esporte como acento (RACKET #DDF247, SURF #6CCFF6, RUN #FF8A3D).
Números só do site no ar (sportdna.com.br, conferidos no repositório gtorniero/sportdna em 03/11/2026)."""
import common as C
from common import TL, at, doc, add

AS = C.A / 'sportdna'
FONTS = (C.font_face('Archivo', 'Archivo-800.woff2', '800') + C.font_face('DM Sans', 'DMSans-var.woff2', '400 700') +
         C.font_face('JetBrains Mono', 'JBMono-var.woff2', '400 700') + C.font_face('Syne', 'Syne-800.woff2', '800'))

CSS = """
:root{--ink:#0A0A0A;--off:#F4F4F2;--off2:#EAEAE7;--line:#2E2E2C;--lineL:#DCDCD7;--muted:#A3A3A0;--mutedL:#5C5C58;--surface:#1A1A1A;
--racket:#DDF247;--surf:#6CCFF6;--run:#FF8A3D;--petrol:#0E4D64;
--ease-pop:cubic-bezier(.2,.75,.15,1);--ease-rise:cubic-bezier(.2,.75,.15,1);--ease-grow:cubic-bezier(.2,.75,.15,1);--ease-slideL:cubic-bezier(.2,.75,.15,1);--ease-slideR:cubic-bezier(.2,.75,.15,1);--ease-fade:linear;--ease-wipe:cubic-bezier(.2,.75,.15,1)}
@keyframes pop{0%{opacity:0;transform:scale(.92)}100%{opacity:1;transform:scale(1)}}
@keyframes rise{0%{opacity:0;transform:translateY(30px)}100%{opacity:1;transform:none}}
.page{background:var(--ink);color:#fff;font-family:'DM Sans',sans-serif;font-weight:400}
.page.light{background:var(--off);color:var(--ink)}
.t{font-family:Archivo,sans-serif;font-weight:800;letter-spacing:-.025em;line-height:.98}
.n{font-family:Syne,sans-serif;font-weight:800;letter-spacing:-.03em;line-height:.9;white-space:nowrap}
.m{font-family:'JetBrains Mono',monospace;font-weight:500;letter-spacing:.02em}
.chip{display:inline-block;font-family:'JetBrains Mono',monospace;font-size:28px;padding:10px 20px;border:2px solid currentColor;border-radius:999px}
.rule{height:2px;background:var(--line)} .light .rule{background:var(--lineL)}
.lbl{font-family:'JetBrains Mono',monospace;font-size:28px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)} .light .lbl{color:var(--mutedL)}
@property --n{syntax:'<integer>';inherits:false;initial-value:0}
.cnt{counter-reset:c var(--n)}.cnt::after{content:counter(c)}
@keyframes typing{0%{opacity:0}15%,85%{opacity:1}100%{opacity:0}}
"""

def logo(name, w):
    return C.svg_sized(AS / f'{name}.svg', w=w)

def page(body, w=1080, h=1350, cls=''):
    return f'<section class="page {cls}" style="width:{w}px;height:{h}px">{body}</section>'

def cover_from_feed(feed_body, bg):
    return doc('capa', FONTS, CSS, f'<section class="page" style="width:1080px;height:1920px;background:{bg}"><div class="abs" style="left:0;top:285px;width:1080px;height:1350px;overflow:hidden">{feed_body}</div></section>', 1080, 1920)

def piece(**kw):
    kw.setdefault('brand', 'SPORT DNA')
    return add(kw)

def chat_user(txt, style=''):
    return f'<div style="display:flex;justify-content:flex-end;{style}"><div style="max-width:78%;background:#2E2E2C;color:#fff;border-radius:34px 34px 8px 34px;padding:24px 30px;font-size:40px;line-height:1.3">{txt}</div></div>'

def chat_ia(txt, style=''):
    return (f'<div style="display:flex;gap:20px;align-items:flex-start;{style}"><div class="m" style="flex:none;width:72px;height:72px;border-radius:50%;background:var(--off);color:var(--ink);display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:700">IA</div>'
            f'<div style="flex:1;font-size:40px;line-height:1.35;color:#fff;padding-top:8px">{txt}</div></div>')

def chat_dots(t0, x, y):
    return ''.join(f'<div class="abs" style="left:{x + i*34}px;top:{y}px;width:20px;height:20px;border-radius:50%;background:var(--muted);opacity:0;animation:typing 1.0s ease-in-out {t0 + i*.15:.2f}s 1 both"></div>' for i in range(3))

def simbolo_animado(size, t0):
    s = C.svg_sized(AS / 'sportdna-simbolo-cor-sem-fundo-escuro.svg', w=size, h=size)
    # os 3 arcos se desenham em sequência, no sentido do relógio; o S fica parado
    import re
    i = [0]
    def rep(m):
        k = i[0]; i[0] += 1
        return m.group(0).replace('stroke-dasharray="40.782 131.947"', f'stroke-dasharray="40.782 131.947" style="animation:arc{k} .7s cubic-bezier(.2,.75,.15,1) {t0 + k*.35:.2f}s 1 both"')
    s = re.sub(r'<circle[^>]*stroke-dasharray="40.782 131.947"[^>]*/>', rep, s)
    return s


import re

def cta_final(t=None, txt='Teste grátis e sem cadastro · sportdna.com.br'):
    return f'<div class="abs m" style="left:90px;top:820px;font-size:36px;{at(t,"fade") if t is not None else ""}">{txt}</div>'

def sim_tag(txt='SIMULAÇÃO · ASSISTENTE DE IA GENÉRICO'):
    return f'<div class="lbl" style="margin-bottom:26px">{txt}</div>'



CSS += """
@keyframes tierIn{0%{opacity:0;transform:translateY(-60px) scale(.9)}100%{opacity:1;transform:none}}
@keyframes knobOn{0%{transform:translateX(0)}100%{transform:translateX(96px)}}
@keyframes knobOff{0%{transform:translateX(96px)}100%{transform:translateX(0)}}
@keyframes trackOn{0%{background:#3A3A38}100%{background:var(--surf)}}
@keyframes trackOff{0%{background:var(--surf)}100%{background:#3A3A38}}
@keyframes strike{0%{transform:scaleX(0)}100%{transform:scaleX(1)}}
.grid-bg{background-image:linear-gradient(rgba(255,255,255,.06) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.06) 2px,transparent 2px);background-size:60px 60px}
.light .grid-bg,.grid-bg.l{background-image:linear-gradient(rgba(0,0,0,.06) 2px,transparent 2px),linear-gradient(90deg,rgba(0,0,0,.06) 2px,transparent 2px)}
"""

# ------------------------------------------------------------------ desenhos técnicos (linha, sem marca)

# =====================================================================================
# S05 · 08–14/12/2026 · cada peça numa cor só (RACKET lima, RUN laranja, SURF azul; marca-mãe em preto e branco)
# Gui, rodada 18: "racket tem que ser 100% com as cores do racket". Sem ilustração de equipamento.
# =====================================================================================
END = {'racket': C.PACKS / 'S04/sportdna/carrosseis/D-C11-5.png', 'run': C.PACKS / 'S04/sportdna/carrosseis/D-C12-6.png',
       'surf': C.PACKS / 'S03/sportdna/carrosseis/D-C9-6.png', 'sport': C.PACKS / 'S04/sportdna/carrosseis/D-C10-6.png'}
COR = {'racket': 'var(--racket)', 'run': 'var(--run)', 'surf': 'var(--surf)', 'sport': '#fff'}
LOGO = {'racket': 'racketdna-logo-fundo-escuro', 'run': 'rundna-logo-fundo-escuro', 'surf': 'surfdna-logo-fundo-escuro', 'sport': 'sportdna-logo-fundo-escuro'}
NOME = {'racket': 'RACKET DNA', 'run': 'RUN DNA', 'surf': 'SURF DNA', 'sport': 'SPORT DNA'}

def SC(tl, a, z):
    return tl.scene(max(0, a - .04), z, fin=False, fout=False)

CSS += """
.big{font-family:Syne,sans-serif;font-weight:800;letter-spacing:-.04em;line-height:.85}
.bar{height:28px;border-radius:14px;background:#2E2E2C;position:relative;overflow:hidden}
.bar i{position:absolute;left:0;top:0;bottom:0;border-radius:14px}
.tagm{display:inline-block;font-family:'JetBrains Mono',monospace;font-weight:700;font-size:30px;letter-spacing:.06em;padding:10px 20px;border-radius:10px}
.bub{max-width:80%;border-radius:30px;padding:20px 28px;font-size:42px;line-height:1.25}
"""

def head(sp, txt, n=None):
    c = COR[sp]
    return (f'<div class="abs m" style="left:80px;top:70px;font-size:26px;letter-spacing:.1em;color:{c}">{NOME[sp]} · {txt}</div>'
            + (f'<div class="abs m" style="right:80px;top:70px;font-size:26px;color:var(--muted)">{n}</div>' if n else ''))

def pe(sp):
    return f'<div class="abs" style="left:80px;top:1240px">{logo(LOGO[sp], 260)}</div>'

# S06/S07: CTA por esporte (texto já aprovado)
CTA_D = {'racket': ('A raquete certa para o seu jogo e <span style="color:var(--racket)">o seu braço.</span>', ['183 raquetes medidas, cruzadas com você', 'Peso, balanço e swingweight pro seu jogo', 'Você vê a prévia antes de pagar'], 'Teste grátis · sem cadastro', 'Fazer o teste grátis →', 'sportdna.com.br/racket'),
         'run': ('O tênis certo para <span style="color:var(--run)">o seu jeito de correr.</span>', ['Drop, espuma e custo por km pro seu perfil', 'Relatório completo grátis', 'Nenhuma marca no comando'], 'Grátis · sem cadastro', 'Descobrir meu tênis →', 'sportdna.com.br/run'),
         'surf': ('A prancha certa para <span style="color:var(--surf)">o seu surf e o seu mar.</span>', ['Tipo, medidas e litragem certos para você', '13 tipos de prancha disputam o seu resultado', 'Você vê a prévia antes de decidir'], 'Prévia grátis · 3 minutos · sem cadastro', 'Descobrir minha prancha →', 'sportdna.com.br/surf')}

# =====================================================================================
# S07 · 22–29/12/2026 · cada peça numa cor só (RACKET lima, RUN laranja, SURF azul)
# Continua o S06 (seg 21/12 = reel): carrossel ter/qui/sáb/seg (12h30), reel qua/sex/dom/ter (19h45).
# Grade: capas dos carrosséis na cor do esporte (claras), capas dos reels em preto, alternando.
# Fora: Dicionário DNA (rodou S05 e S06; D-S43 reprovado), POV do tio (D-R24) e isso ou aquilo (D-R25), ambos reprovados;
# presente de Natal e São Silvestre já saíram no S04 (D-R12, D-C10, D-R14, D-C12).
# Números da marca só os já aprovados (183 raquetes medidas; 13 tipos de prancha).
# =====================================================================================

def pe_p(sp):  # logo preto (página na cor do esporte)
    return f'<div class="abs" style="left:80px;top:1240px">{logo(LOGO[sp].replace("fundo-escuro", "preto"), 260)}</div>'

def capa_cor(sp, tag, titulo, sub, fs=118):
    c = COR[sp]
    return page(f'''<div class="abs" style="inset:0;background:{c}"></div>
      <div class="abs m" style="left:80px;top:70px;font-size:26px;letter-spacing:.1em;color:var(--ink)">{NOME[sp]} · {tag}</div>
      <div class="abs t" style="left:80px;top:170px;width:920px;font-size:{fs}px;color:var(--ink)">{titulo}</div>
      <div class="abs" style="left:80px;top:1060px;width:920px;font-size:42px;font-weight:700;color:var(--ink)">{sub}</div>{pe_p(sp)}''')

def lista_pages(sp, tag, itens, total):
    c = COR[sp]; out = []
    for i, (t, sub) in enumerate(itens):
        out.append(page(f'''<div class="abs grid-bg" style="inset:0"></div>{head(sp, tag, f'{i + 2}/{total}')}
          <div class="abs big" style="left:70px;top:150px;font-size:300px;color:{c}">0{i + 1}</div>
          <div class="abs t" style="left:80px;top:500px;width:920px;font-size:{96 if len(t) < 34 else 84}px">{t}</div>
          <div class="abs" style="left:80px;top:{760 if len(t) < 20 else 860}px;width:900px;font-size:46px;line-height:1.35;color:#D6D6D3">{sub}</div>{pe(sp)}'''))
    return out

def fecho(sp, n, total, titulo, txt, cta):
    c = COR[sp]
    return page(f'''<div class="abs" style="inset:0;background:{c}"></div>
      <div class="abs m" style="left:80px;top:70px;font-size:26px;letter-spacing:.1em;color:var(--ink)">{NOME[sp]} · {n}/{total}</div>
      <div class="abs t" style="left:80px;top:150px;width:920px;font-size:100px;color:var(--ink)">{titulo}</div>
      <div class="abs" style="left:80px;top:580px;width:900px;font-size:48px;font-weight:700;line-height:1.35;color:var(--ink)">{txt}</div>
      <div class="abs" style="left:80px;top:1020px;width:920px;font-size:40px;font-weight:700;color:var(--ink)">{cta}</div>{pe_p(sp)}''')

# -------------------------------------------------------------------------------------
# D-C20 · Carrossel RACKET (ter 22/12) · Raquete nas férias: 4 cuidados no calor
# -------------------------------------------------------------------------------------
FERIAS_R = [('Não deixa no carro.', 'Porta-malas no sol de verão esquenta demais, e o calor faz a corda perder tensão mais rápido.'),
            ('Viaja na raqueteira.', 'Protege do sol, da areia e das batidas no caminho.'),
            ('Troca o overgrip.', 'Com o suor do verão ele gasta mais rápido, e a mão começa a escorregar.'),
            ('Praia? Limpa depois.', 'Pano úmido no aro e no cabo pra tirar areia e maresia, e seca na sombra.')]

def d_c20():
    pages = [capa_cor('racket', 'FÉRIAS', 'Raquete nas férias: 4 cuidados no calor.', 'Vai levar na viagem? Arrasta →', 120)]
    pages += lista_pages('racket', 'FÉRIAS', FERIAS_R, 6)
    pages.append(fecho('racket', 6, 6, 'Cuidar é metade.', 'A outra metade é ter a raquete certa: o RACKET DNA cruza peso, balanço e swingweight com o seu jogo em 183 raquetes medidas.', '🔖 Salva e manda pra quem vai levar a raquete na viagem.'))
    pages.append(C.endcard(END['racket']))
    piece(id='D-C20', fmt='carrossel', day=1, slot='12h30', title='RACKET: raquete nas férias, 4 cuidados no calor', kind='utilidade', w=1080, h=1350,
          html=doc('D-C20', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('Raquete nas férias: 4 cuidados no calor. 🎾☀️\n'
                   'Não deixa no carro (o calor faz a corda perder tensão mais rápido), viaja na raqueteira, troca o overgrip e, se teve praia, limpa a areia e a maresia.\n\n'
                   '🔖 Salva e manda pra quem vai levar a raquete na viagem.\n'
                   'O RACKET DNA acha a raquete certa pro seu jogo. Teste grátis: link na bio.\n#tenis #raquete #racketdna #beachtennis #ferias'),
          notes='100% nas cores do RACKET (lima, preto e branco), sem desenho de raquete. Cuidados gerais de conservação, sem promessa de desempenho. Tema novo (férias e calor; corda e tensão só como cuidado). 183 raquetes = número já aprovado. Card final = CTA RACKET aprovado (D-C11-5, S04). Capa lima (clara) depois do D-C19 escuro do S06.')

# -------------------------------------------------------------------------------------
# D-R26 · Reel MEME RUN (qua 23/12) · O dia 25 do corredor, hora a hora
# -------------------------------------------------------------------------------------
HORAS = [('24/12 · 23h40', '"Amanhã cedo eu corro 10 km."'), ('25/12 · 6h00', 'Alarme.'), ('25/12 · 6h01', 'Soneca.'),
         ('25/12 · 13h00', 'Almoço com o que sobrou da ceia.'), ('25/12 · 18h30', 'Corre 3 km. Conta como se fossem 10.')]

def d_r26():
    T = 15.0; tl = TL(T); O = 'var(--run)'
    s0 = f'''<div {SC(tl, 0, 2.2)}>
      <div class="abs" style="inset:0;background:var(--ink)"></div>
      <div class="abs t" style="left:90px;top:560px;width:900px;font-size:120px;{at(.05,'rise')}">O dia 25 do corredor, <span style="color:{O}">hora a hora.</span></div>
    </div>'''
    sc = ''
    for k, (h, f) in enumerate(HORAS):
        a, z = 2.2 + k * 1.9, 2.2 + (k + 1) * 1.9
        sc += f'''<div {SC(tl, a, z)}>
          <div class="abs grid-bg" style="inset:0;background-color:{'var(--ink)' if k % 2 == 0 else 'var(--surface)'}"></div>
          <div class="abs n" style="left:90px;top:420px;font-size:120px;color:{O};{at(a + .02,'pop')}">{h.split(' · ')[1]}</div>
          <div class="abs m" style="left:94px;top:370px;font-size:34px;color:var(--muted);{at(a + .02,'fade')}">{h.split(' · ')[0]}</div>
          <div class="abs t" style="left:90px;top:640px;width:900px;font-size:{120 if len(f) < 12 else 96}px;{at(a + .2,'rise')}">{f}</div>
        </div>'''
    e = 2.2 + 5 * 1.9
    s9 = f'''<div {SC(tl, e, T)}>
      <div class="abs" style="inset:0;background:{O}"></div>
      <div class="abs t" style="left:90px;top:380px;width:900px;font-size:104px;color:var(--ink);{at(e + .05,'rise')}">Dia 26 tem de novo.</div>
      <div class="abs" style="left:90px;top:640px;width:900px;font-size:52px;font-weight:700;color:var(--ink);line-height:1.3;{at(e + .4,'fade')}">Com o tênis certo pro seu jeito de correr.</div>
      <div class="abs" style="left:90px;top:900px;{at(e + .7,'pop')}">{logo('rundna-logo-preto', 560)}</div>
      <div class="abs m" style="left:90px;top:1080px;font-size:34px;color:var(--ink);{at(e + 1.0,'fade')}">Relatório completo grátis · sportdna.com.br/run</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{sc}{s9}</section>'
    lista = ''.join(f'<div style="display:flex;gap:30px;align-items:baseline;padding:18px 0;border-bottom:2px solid var(--line)"><span class="n" style="flex:none;font-size:50px;color:{O};width:250px">{h.split(" · ")[1]}</span><span style="font-size:42px;font-weight:700">{f}</span></div>' for h, f in HORAS)
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--ink);color:#fff">
      <div class="abs m" style="left:80px;top:80px;font-size:28px;color:{O}">RUN DNA · 25/12</div>
      <div class="abs t" style="left:80px;top:140px;width:920px;font-size:96px">O dia 25 do corredor, <span style="color:{O}">hora a hora.</span></div>
      <div class="abs" style="left:80px;top:500px;width:920px">{lista}</div></div>'''
    piece(id='D-R26', fmt='reel', day=2, slot='19h45', title='RUN · Meme: o dia 25 do corredor, hora a hora', total=T, poster=.5, kind='meme',
          music='S04/sportdna/reels/D-R12.mp4',
          html=doc('D-R26', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, 'var(--ink)'),
          caption=('O dia 25 do corredor, hora a hora. 🏃🎄\n'
                   '23h40: "amanhã cedo eu corro 10 km." 6h00: alarme. 6h01: soneca. 13h: almoço com o que sobrou da ceia. 18h30: corre 3 km e conta como se fossem 10.\n\n'
                   'Manda pro corredor que vai prometer os 10 km amanhã 👇\n'
                   'O RUN DNA mostra o tênis certo pro seu jeito de correr. Relatório completo grátis: link na bio.\n#corrida #corredores #rundna #natal #meme'),
          notes='Meme em linha do tempo (formato novo para o RUN; não repete o convite no grupo do D-R22 nem expectativa × realidade do D-R19). Sai na véspera da véspera, pra ser enviado antes da ceia. 100% nas cores do RUN. Sem número de desempenho. Capa preta entre a capa lima do D-C20 e a azul do D-C21. Música de banco do D-R12 aprovado (S04), saída suave.')

# -------------------------------------------------------------------------------------
# D-C21 · Carrossel SURF (qui 24/12) · Pico cheio no feriado: 5 regras da água
# -------------------------------------------------------------------------------------
PICO = [('Quem está mais perto de onde a onda quebra tem a vez.', 'É a regra da preferência. Viu alguém mais por dentro remando? A onda é dele.'),
        ('Não rabeia.', 'Se alguém já está de pé na onda, você não entra nela. Nem "só um pouquinho".'),
        ('Voltando, rema por onde não quebra.', 'Contorna a arrebentação pelo canal, longe de quem está surfando.'),
        ('Segura a sua prancha.', 'Prancha solta numa onda vira perigo pra quem está atrás. O leash não é desculpa.'),
        ('Pico novo? Observa antes.', 'Chega na humildade, vê onde quebra e onde o pessoal rema, e espera a sua vez.')]

def d_c21():
    pages = [capa_cor('surf', 'FERIADO', 'Pico cheio no feriado: 5 regras da água.', 'Pra todo mundo sair do mar de bem. Arrasta →', 120)]
    pages += lista_pages('surf', 'FERIADO', PICO, 7)
    pages.append(fecho('surf', 7, 7, 'Mar cheio, cabeça fria.', 'E a prancha certa ajuda a remar melhor e pegar a sua onda: o SURF DNA calcula pelo seu peso, o seu nível e o seu mar.', '🔖 Salva e manda pra quem vai cair na água no feriado.'))
    pages.append(C.endcard(END['surf']))
    piece(id='D-C21', fmt='carrossel', day=3, slot='12h30', title='SURF: pico cheio no feriado, 5 regras da água', kind='utilidade', w=1080, h=1350,
          html=doc('D-C21', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('Pico cheio no feriado: 5 regras da água. 🌊\n'
                   'Quem está mais perto de onde a onda quebra tem a vez, não rabeia, volta remando pelo canal, segura a sua prancha e, em pico novo, observa antes de entrar.\n\n'
                   '🔖 Salva e manda pra quem vai cair na água no feriado (principalmente o primo que nunca surfou).\n'
                   'O SURF DNA calcula a prancha pro seu peso, o seu nível e o seu mar. Link na bio.\n#surf #surfdna #surfista #verao #ferias'),
          notes='100% nas cores do SURF. Regras gerais de convivência no mar (preferência, rabeada, canal, leash), sem número. Sem desenho de prancha. Tema novo (o D-C19 foi previsão do mar e o D-C15 aula de surf). Card final = CTA SURF aprovado (D-C9-6, S03). Capa azul (clara) depois da capa preta do D-R26.')

# -------------------------------------------------------------------------------------
# D-R27 · Reel TREND RACKET (sex 25/12) · Pequenas alegrias de quem joga tênis
# -------------------------------------------------------------------------------------
ALEGRIAS = ['O barulho da lata de bolinha nova abrindo.', 'Overgrip novo no cabo.', 'Quadra livre às 7h da manhã.', 'A bola que pega bem no meio da corda.']

def d_r27():
    T = 15.0; tl = TL(T); R = 'var(--racket)'
    s0 = f'''<div {SC(tl, 0, 2.6)}>
      <div class="abs" style="inset:0;background:var(--ink)"></div>
      <div class="abs m" style="left:90px;top:440px;font-size:34px;color:{R};{at(.05,'fade')}">PEQUENAS ALEGRIAS</div>
      <div class="abs t" style="left:90px;top:510px;width:900px;font-size:120px;{at(.2,'rise')}">de quem joga <span style="color:{R}">tênis.</span></div>
    </div>'''
    sc = ''
    for k, f in enumerate(ALEGRIAS):
        a, z = 2.6 + k * 2.3, 2.6 + (k + 1) * 2.3
        lima = k % 2 == 1
        sc += f'''<div {SC(tl, a, z)}>
          <div class="abs" style="inset:0;background:{R if lima else 'var(--ink)'}"></div>
          <div class="abs big" style="left:80px;top:330px;font-size:220px;color:{'var(--ink)' if lima else R};{at(a + .02,'pop')}">0{k + 1}</div>
          <div class="abs t" style="left:90px;top:640px;width:900px;font-size:{104 if len(f) < 30 else 92}px;color:{'var(--ink)' if lima else '#fff'};{at(a + .2,'rise')}">{f}</div>
        </div>'''
    e = 2.6 + 4 * 2.3
    s9 = f'''<div {SC(tl, e, T)}>
      <div class="abs" style="inset:0;background:var(--ink)"></div>
      <div class="abs t" style="left:90px;top:360px;width:900px;font-size:96px;{at(e + .05,'rise')}">E a raquete que combina <span style="color:{R}">com o seu braço.</span></div>
      <div class="abs" style="left:90px;top:780px;{at(e + .5,'pop')}">{logo(LOGO['racket'], 600)}</div>
      <div class="abs m" style="left:90px;top:990px;font-size:34px;color:{R};{at(e + .9,'fade')}">Teste grátis e sem cadastro · sportdna.com.br/racket</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{sc}{s9}</section>'
    lista = ''.join(f'<div style="display:flex;gap:26px;padding:20px 0;border-bottom:2px solid var(--line)"><span class="m" style="font-size:36px;width:60px;color:{R}">0{k + 1}</span><span style="font-size:44px;font-weight:700">{f}</span></div>' for k, f in enumerate(ALEGRIAS))
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--ink);color:#fff">
      <div class="abs m" style="left:80px;top:80px;font-size:28px;color:{R}">PEQUENAS ALEGRIAS</div>
      <div class="abs t" style="left:80px;top:140px;width:920px;font-size:104px">de quem joga <span style="color:{R}">tênis.</span></div>
      <div class="abs" style="left:80px;top:440px;width:920px">{lista}</div>
      <div class="abs" style="left:80px;top:1200px">{logo(LOGO['racket'], 280)}</div></div>'''
    piece(id='D-R27', fmt='reel', day=4, slot='19h45', title='RACKET · Trend "pequenas alegrias" de quem joga tênis', total=T, poster=.45, kind='trend',
          music='S04/sportdna/reels/D-R15.mp4',
          html=doc('D-R27', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, 'var(--ink)'),
          caption=('Pequenas alegrias de quem joga tênis. 🎾\n'
                   'O barulho da lata de bolinha nova abrindo. Overgrip novo. Quadra livre às 7h. A bola que pega bem no meio da corda.\n\n'
                   'Manda pro seu parceiro de quadra e completa com a sua 👇\n'
                   'E a raquete que combina com o seu braço: teste grátis, link na bio.\n#tenis #raquete #racketdna #beachtennis #natal'),
          notes='Trend "pequenas alegrias" (formato novo para o RACKET), tom leve pro dia de Natal, sem piada de família (o D-R24, POV do tio, foi reprovado). 100% nas cores do RACKET, sem desenho de raquete. Sem número. Capa preta. Música de banco do D-R15 aprovado (S04), saída suave. Motivo de envio: o parceiro completa a lista.')

# -------------------------------------------------------------------------------------
# D-C22 · Carrossel RUN (sáb 26/12) · Correr viajando: 5 regras de férias
# -------------------------------------------------------------------------------------
VIAGEM = [('O tênis vai na mala primeiro.', 'Se sobrar espaço, o resto vai.'),
          ('Corre pra conhecer o lugar.', 'Orla, parque, centro antigo: o treino vira passeio.'),
          ('Treino curto também conta.', '20 minutos nas férias valem mais do que nenhum.'),
          ('Pergunta onde o pessoal corre.', 'Todo lugar tem a rota dos corredores de lá. Mais segura e mais bonita.'),
          ('Areia: só a firme, perto da água.', 'Areia fofa cansa muito mais. Começa com trechos curtos.')]

def d_c22():
    pages = [capa_cor('run', 'FÉRIAS', 'Correr viajando: 5 regras de férias.', 'Pra voltar em janeiro sem recomeçar do zero. Arrasta →', 120)]
    pages += lista_pages('run', 'FÉRIAS', VIAGEM, 7)
    pages.append(fecho('run', 7, 7, 'Na mala, o tênis certo.', 'O RUN DNA mostra o tênis certo pro seu jeito de correr: drop, espuma e custo por km pro seu perfil.', '🔖 Salva e manda pra quem vai viajar com você.'))
    pages.append(C.endcard(END['run']))
    piece(id='D-C22', fmt='carrossel', day=5, slot='12h30', title='RUN: correr viajando, 5 regras de férias', kind='utilidade', w=1080, h=1350,
          html=doc('D-C22', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('Correr viajando: 5 regras de férias. 🏃🧳\n'
                   'O tênis vai na mala primeiro, a corrida vira passeio, treino curto também conta, pergunta onde o pessoal de lá corre e, na praia, só areia firme.\n\n'
                   '🔖 Salva e manda pra quem vai viajar com você.\n'
                   'O RUN DNA mostra o tênis certo pro seu jeito de correr. Relatório completo grátis: link na bio.\n#corrida #corredores #rundna #ferias #viagem'),
          notes='100% nas cores do RUN. Orientações gerais, sem promessa de saúde ou desempenho e sem número clínico ("20 minutos" é só exemplo de treino curto). Não repete o D-C18 (calor) nem a São Silvestre do S04. "Drop, espuma e custo por km pro seu perfil" = texto aprovado do CTA RUN. Card final = CTA RUN aprovado (D-C12-6, S04). Capa laranja (clara) depois da capa preta do D-R27.')

# -------------------------------------------------------------------------------------
# D-R28 · Reel MEME SURF (dom 27/12) · Perguntas que o surfista ouve na casa de praia
# -------------------------------------------------------------------------------------
PERG = [('Tia', '"Pega onda grande?"'), ('Vó', '"E tubarão, meu filho?"'), ('Primo', '"Me ensina amanhã? Rapidinho."'), ('Tio', '"Essa prancha aí é de isopor?"')]

def d_r28():
    T = 15.0; tl = TL(T); S = 'var(--surf)'
    s0 = f'''<div {SC(tl, 0, 2.6)}>
      <div class="abs" style="inset:0;background:var(--ink)"></div>
      <div class="abs t" style="left:90px;top:520px;width:900px;font-size:110px;{at(.05,'rise')}">Perguntas que o surfista ouve <span style="color:{S}">na casa de praia.</span></div>
    </div>'''
    sc = ''
    for k, (q, f) in enumerate(PERG):
        a, z = 2.6 + k * 2.3, 2.6 + (k + 1) * 2.3
        sc += f'''<div {SC(tl, a, z)}>
          <div class="abs grid-bg" style="inset:0;background-color:{'var(--ink)' if k % 2 == 0 else 'var(--surface)'}"></div>
          <div class="abs" style="left:90px;top:460px;{at(a + .02,'fade')}"><span class="tagm" style="background:{S};color:var(--ink);font-size:40px">{q.upper()}</span></div>
          <div class="abs t" style="left:90px;top:580px;width:900px;font-size:{112 if len(f) < 26 else 96}px;{at(a + .15,'rise')}">{f}</div>
        </div>'''
    e = 2.6 + 4 * 2.3
    s9 = f'''<div {SC(tl, e, T)}>
      <div class="abs" style="inset:0;background:var(--ink)"></div>
      <div class="abs t" style="left:90px;top:340px;width:900px;font-size:92px;{at(e + .05,'rise')}">A pergunta que importa: <span style="color:{S}">a sua prancha é a certa?</span></div>
      <div class="abs" style="left:90px;top:820px;{at(e + .5,'pop')}">{logo(LOGO['surf'], 600)}</div>
      <div class="abs m" style="left:90px;top:1030px;width:900px;font-size:34px;color:{S};{at(e + .9,'fade')}">Pelo seu peso, o seu nível e o seu mar · sportdna.com.br/surf</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{sc}{s9}</section>'
    lista = ''.join(f'<div style="padding:18px 0;border-bottom:2px solid var(--line)"><span class="m" style="font-size:26px;color:{S}">{q.upper()}</span><div style="font-size:46px;font-weight:700;margin-top:6px">{f}</div></div>' for q, f in PERG)
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--ink);color:#fff">
      <div class="abs t" style="left:80px;top:80px;width:920px;font-size:88px">Perguntas que o surfista ouve <span style="color:{S}">na casa de praia.</span></div>
      <div class="abs" style="left:80px;top:420px;width:920px">{lista}</div>
      <div class="abs" style="left:80px;top:1200px">{logo(LOGO['surf'], 280)}</div></div>'''
    piece(id='D-R28', fmt='reel', day=6, slot='19h45', title='SURF · Meme: perguntas que o surfista ouve na casa de praia', total=T, poster=.45, kind='meme',
          music='S04/sportdna/reels/D-R14.mp4',
          html=doc('D-R28', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, 'var(--ink)'),
          caption=('Perguntas que o surfista ouve na casa de praia. 🌊\n'
                   '"Pega onda grande?" "E tubarão, meu filho?" "Me ensina amanhã? Rapidinho." "Essa prancha aí é de isopor?"\n'
                   'A pergunta que importa: a sua prancha é a certa?\n\n'
                   'Manda pro surfista da família e conta qual você mais ouve 👇\n'
                   'O SURF DNA calcula a prancha pro seu peso, o seu nível e o seu mar. Link na bio.\n#surf #surfdna #surfista #verao #meme'),
          notes='Meme de identidade (casa de praia nas festas), não repete o grupo do surf às 5h12 (D-R21) nem o "me diga sem dizer" (D-R23). 100% nas cores do SURF, sem desenho de prancha. Nomes genéricos (tia, vó), sem número. Capa preta. Música de banco do D-R14 aprovado (S04), saída suave.')

# -------------------------------------------------------------------------------------
# D-C23 · Carrossel RACKET (seg 28/12) · Seu 2026 na quadra: preenche e manda pro parceiro
# -------------------------------------------------------------------------------------
CAMPOS = [('Jogos no ano', 'Partidas que você lembra. As que perdeu também contam.'),
          ('Melhor golpe', 'Aquele que você pede pra repetir no vídeo.'),
          ('A derrota que doeu', 'Placar, adversário e a desculpa (se teve).'),
          ('Parceiro(a) de quadra do ano', 'Marca nos stories quando postar.'),
          ('Meta pra 2027', 'Uma só. Escrita é mais fácil de cumprir.')]

def d_c23():
    R = 'var(--racket)'
    pages = [capa_cor('racket', 'RETROSPECTIVA', 'Seu 2026 na quadra.', 'Preenche, posta nos stories e marca o parceiro. Arrasta →', 150)]
    for i, (t, sub) in enumerate(CAMPOS):
        pages.append(page(f'''<div class="abs grid-bg" style="inset:0"></div>{head('racket', 'MEU 2026', f'{i + 2}/7')}
          <div class="abs big" style="left:70px;top:150px;font-size:220px;color:{R}">0{i + 1}</div>
          <div class="abs t" style="left:80px;top:420px;width:920px;font-size:{100 if len(t) < 20 else 84}px">{t}</div>
          <div class="abs" style="left:80px;top:{660 if len(t) < 20 else 720}px;width:900px;font-size:42px;line-height:1.35;color:var(--muted)">{sub}</div>
          <div class="abs" style="left:80px;top:880px;width:920px;height:220px;border:4px dashed {R};border-radius:26px"></div>
          <div class="abs m" style="left:110px;top:910px;font-size:28px;color:{R}">ESCREVE AQUI ✍️</div>{pe('racket')}'''))
    pages.append(fecho('racket', 7, 7, 'Print, preenche e marca.', 'Posta nos stories com a sua resposta e marca o parceiro de quadra pra ele fazer o dele. E, se a meta de 2027 for trocar de raquete, o RACKET DNA ajuda.', '📲 Manda pro grupo da quadra: cada um faz o seu.'))
    pages.append(C.endcard(END['racket']))
    piece(id='D-C23', fmt='carrossel', day=7, slot='12h30', title='RACKET: seu 2026 na quadra, preenche e manda pro parceiro', kind='engajamento', w=1080, h=1350,
          html=doc('D-C23', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('Seu 2026 na quadra. 🎾 Preenche:\n'
                   'Jogos no ano. Melhor golpe. A derrota que doeu. Parceiro(a) de quadra do ano. Meta pra 2027.\n\n'
                   '📲 Print, posta nos stories com as suas respostas e marca o parceiro pra ele fazer o dele. Ou manda no grupo da quadra.\n'
                   'Se a meta for trocar de raquete, o RACKET DNA ajuda: teste grátis, link na bio.\n#tenis #raquete #racketdna #beachtennis #retrospectiva'),
          notes='Modelo pra preencher (formato novo para o RACKET), fim de ano. 100% nas cores do RACKET, sem desenho de raquete. Sem número da marca. Motivo de envio: cada parceiro faz o seu. Card final = CTA RACKET aprovado (D-C11-5, S04). Capa lima (clara) depois da capa preta do D-R28.')

# -------------------------------------------------------------------------------------
# D-R29 · Reel TREND RUN (ter 29/12) · Metas de 2027 que todo corredor escreve
# -------------------------------------------------------------------------------------
METAS = ['Correr uma maratona.', 'Acordar às 5h. Todo dia.', 'Alongar depois do treino. De verdade.', 'Parar de escolher tênis pela cor.']

def d_r29():
    T = 15.0; tl = TL(T); O = 'var(--run)'
    s0 = f'''<div {SC(tl, 0, 2.4)}>
      <div class="abs" style="inset:0;background:var(--ink)"></div>
      <div class="abs t" style="left:90px;top:540px;width:900px;font-size:116px;{at(.05,'rise')}">Metas de 2027 que <span style="color:{O}">todo corredor</span> escreve.</div>
    </div>'''
    rows = ''
    for k, f in enumerate(METAS):
        t = 2.4 + k * 1.9
        last = k == len(METAS) - 1
        rows += (f'<div style="display:flex;gap:30px;align-items:center;padding:30px 0;border-bottom:2px solid var(--line);{at(t,"slideL")}">'
                 f'<span style="flex:none;width:76px;height:76px;border-radius:14px;border:5px solid {O};display:flex;align-items:center;justify-content:center;font-size:56px;color:{O};font-weight:800"><span style="{at(t + 1.2 if not last else t + .5,"pop")}">{"" if not last else "✓"}</span></span>'
                 f'<span class="t" style="font-size:{72 if len(f) < 26 else 62}px;{"color:" + O if last else ""}">{f}</span></div>')
    s1 = f'''<div {SC(tl, 2.4, 10.4)}>
      <div class="abs grid-bg" style="inset:0;background-color:var(--ink)"></div>
      <div class="abs m" style="left:90px;top:300px;font-size:34px;color:{O}">METAS 2027</div>
      <div class="abs" style="left:90px;top:380px;width:900px">{rows}</div>
    </div>'''
    e = 10.4
    s9 = f'''<div {SC(tl, e, T)}>
      <div class="abs" style="inset:0;background:{O}"></div>
      <div class="abs t" style="left:90px;top:380px;width:900px;font-size:110px;color:var(--ink);{at(e + .05,'rise')}">Essa dá pra cumprir hoje.</div>
      <div class="abs" style="left:90px;top:760px;{at(e + .5,'pop')}">{logo('rundna-logo-preto', 560)}</div>
      <div class="abs m" style="left:90px;top:940px;width:900px;font-size:34px;color:var(--ink);{at(e + .9,'fade')}">O tênis certo pro seu jeito de correr · Relatório completo grátis · sportdna.com.br/run</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{s1}{s9}</section>'
    lista = ''.join(f'<div style="display:flex;gap:26px;align-items:center;padding:20px 0;border-bottom:2px solid var(--line)"><span style="flex:none;width:56px;height:56px;border-radius:10px;border:4px solid {O};color:{O};font-size:40px;font-weight:800;display:flex;align-items:center;justify-content:center">{"✓" if k == 3 else ""}</span><span style="font-size:44px;font-weight:700;{"color:" + O if k == 3 else ""}">{f}</span></div>' for k, f in enumerate(METAS))
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--ink);color:#fff">
      <div class="abs t" style="left:80px;top:80px;width:920px;font-size:96px">Metas de 2027 que <span style="color:{O}">todo corredor</span> escreve.</div>
      <div class="abs" style="left:80px;top:470px;width:920px">{lista}</div>
      <div class="abs" style="left:80px;top:1200px">{logo(LOGO['run'], 280)}</div></div>'''
    piece(id='D-R29', fmt='reel', day=8, slot='19h45', title='RUN · Trend metas de ano novo: o que todo corredor escreve', total=T, poster=.62, kind='trend',
          music='S05/sportdna/reels/D-R20.mp4',
          html=doc('D-R29', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, 'var(--ink)'),
          caption=('Metas de 2027 que todo corredor escreve. 🏃📝\n'
                   'Correr uma maratona. Acordar às 5h, todo dia. Alongar depois do treino, de verdade. Parar de escolher tênis pela cor.\n'
                   'Essa última dá pra cumprir hoje.\n\n'
                   'Manda pro parceiro de corrida e conta qual da lista é a sua 👇\n'
                   'O RUN DNA mostra o tênis certo pro seu jeito de correr. Relatório completo grátis: link na bio.\n#corrida #corredores #rundna #anonovo #metas'),
          notes='Trend de metas de ano novo em lista com caixas de seleção (formato novo para o RUN). 100% nas cores do RUN. Sem número de desempenho ("maratona" é meta, não promessa). Não repete São Silvestre (S04). Capa preta, fecha a semana. Música de banco do D-R20 aprovado (S05), saída suave.')

# -------------------------------------------------------------------------------------
# Stories (1 sequência de 3 por dia, 12h, sem adesivo): ENQUETE DNA (formato novo; sai o Dicionário DNA)
# Quadro 1: pergunta com as opções desenhadas ("responde no direct"); 2: dica de quem joga/corre/surfa; 3: CTA do esporte (quadro aprovado no S05/S06).
# -------------------------------------------------------------------------------------
ENQ = [(1, 'racket', 'Qual golpe te salva no jogo?', ['Saque', 'Forehand', 'Backhand', 'Voleio'],
        'Treina o golpe mais fraco no começo da sessão, com o braço ainda descansado.'),
       (2, 'run', 'Corrida no feriado: que horas?', ['Antes das 7h', 'No fim da tarde', 'Depois da ceia', 'Só em janeiro'],
        'Marca com alguém. Corrida combinada é corrida que acontece.'),
       (3, 'surf', 'O seu primeiro mar do verão vai ser:', ['A praia de sempre', 'Trip nova', 'Ainda não sei'],
        'Primeiro mar depois de semanas parado? Começa com sessão curta e ondas menores. O ombro agradece.'),
       (4, 'racket', 'Teve raquete no Natal?', ['Ganhei', 'Dei de presente', 'Queria ter ganhado'],
        'Raquete nova? Antes de julgar, joga umas semanas com ela. O braço leva um tempo pra acostumar.'),
       (5, 'run', 'Quantos km você correu em 2026?', ['Menos de 100', '100 a 500', 'Mais de 500', 'Não contei'],
        'Anota o total no bloco de notas. Em dezembro de 2027, você compara.'),
       (6, 'surf', 'Qual prancha você usa hoje?', ['Pranchinha', 'Funboard', 'Longboard', 'Prancha macia'],
        'Prancha certa não é a mais bonita: é a que combina com o seu peso, o seu nível e o seu mar.'),
       (7, 'racket', 'Seu piso preferido:', ['Saibro', 'Quadra rápida', 'Areia'],
        'Cada piso muda o quique: no saibro a bola chega mais devagar e mais alta.'),
       (8, 'run', 'Vai correr no dia 31?', ['Prova de rua', 'Treino sozinho', 'Só a virada', 'Nem pensar'],
        'Correndo no dia 31? Separa tudo na véspera: tênis, meia, água e, se for prova, o número de peito.')]

def d_stories():
    for n, (d, sp, q, opts, dica) in enumerate(ENQ):
        sid = f'D-S{44 + n}'; c = COR[sp]; nm = NOME[sp].split()[0]
        cols = 2 if len(opts) == 4 else 1
        bt = ''.join(f'<div style="border:4px solid {c};border-radius:26px;padding:30px 34px;font-family:Archivo,sans-serif;font-weight:800;font-size:{52 if cols == 2 else 60}px;color:#fff;display:flex;gap:22px;align-items:center"><span class="m" style="font-size:34px;color:{c}">{"ABCD"[i]}</span>{o}</div>' for i, o in enumerate(opts))
        f1 = f'''<section class="page" style="width:1080px;height:1920px">
          <div class="abs lbl" style="left:80px;top:300px">ENQUETE DNA · {nm}</div>
          <div class="abs" style="left:80px;top:360px;width:920px;height:6px;background:{c}"></div>
          <div class="abs t" style="left:80px;top:440px;width:920px;font-size:{112 if len(q) < 26 else 96}px">{q}</div>
          <div class="abs" style="left:80px;top:860px;width:920px;display:grid;grid-template-columns:{'1fr 1fr' if cols == 2 else '1fr'};gap:24px">{bt}</div>
          <div class="abs" style="left:80px;top:1400px;display:inline-block;background:{c};color:var(--ink);border-radius:22px;padding:26px 34px;font-family:Archivo,sans-serif;font-weight:800;font-size:52px">Responde no direct com a letra 💬</div>
          <div class="abs" style="left:80px;top:1580px">{logo(LOGO[sp], 300)}</div></section>'''
        f2 = f'''<section class="page" style="width:1080px;height:1920px">
          <div class="abs lbl" style="left:80px;top:300px">DICA DE QUEM {'JOGA' if sp == 'racket' else 'CORRE' if sp == 'run' else 'SURFA'} · {nm}</div>
          <div class="abs" style="left:80px;top:360px;width:920px;height:6px;background:{c}"></div>
          <div class="abs big" style="left:70px;top:420px;font-size:260px;color:{c}">→</div>
          <div class="abs t" style="left:80px;top:720px;width:920px;font-size:{80 if len(dica) < 80 else 68}px;line-height:1.12">{dica}</div>
          <div class="abs" style="left:80px;top:1400px;font-size:40px;color:var(--muted)">Manda pra quem {'joga' if sp == 'racket' else 'corre' if sp == 'run' else 'surfa'} com você.</div>
          <div class="abs" style="left:80px;top:1480px">{logo(LOGO[sp], 300)}</div></section>'''
        h, items, selo, botao, url = CTA_D[sp]
        f3 = f'''<section class="page" style="width:1080px;height:1920px">
          <div class="abs" style="left:80px;top:300px">{logo(LOGO[sp], 380)}</div>
          <div class="abs t" style="left:80px;top:430px;width:920px;font-size:104px">{h}</div>
          <div class="abs" style="left:80px;top:850px;width:920px;display:grid;gap:26px">{''.join(f'<div style="display:flex;gap:24px;align-items:center;font-size:46px;font-weight:700"><span style="flex:none;width:58px;height:58px;border-radius:50%;background:{c};color:var(--ink);display:flex;align-items:center;justify-content:center;font-size:34px">✓</span>{it}</div>' for it in items)}</div>
          <div class="abs" style="left:80px;top:1290px"><span style="display:inline-block;border:3px solid {c};color:{c};border-radius:14px;padding:10px 22px;font-size:34px;font-weight:700">{selo}</span></div>
          <div class="abs" style="left:80px;top:1390px;width:920px;height:140px;border-radius:30px;background:{c};color:var(--ink);display:flex;align-items:center;justify-content:center"><span class="t" style="font-size:60px">{botao}</span></div>
          <div class="abs m" style="left:0;right:0;top:1570px;text-align:center;font-size:38px">{url}</div></section>'''
        piece(id=sid, fmt='story', day=d, slot='12h', title=f'Enquete DNA: {q} · sequência de 3', w=1080, h=1920, frames=3,
              html=doc(sid, FONTS, CSS, f1 + f2 + f3, 1080, 1920), caption='(story, sem legenda; postar os 3 quadros em sequência, no mesmo horário)', sticker='Sem adesivo: a enquete está desenhada na arte ("responde no direct com a letra").', kind='story',
              notes=f'Formato novo (Enquete DNA) no lugar do Dicionário DNA, que rodou S05 e S06 (D-S43 reprovado). Sequência de 3 sem adesivo: pergunta com opções desenhadas → dica → CTA {NOME[sp]} (mesmo quadro aprovado no S05/S06). Uma cor só ({NOME[sp]}). Sem número da marca.')

def build():
    d_c20(); d_r26(); d_c21(); d_r27(); d_c22(); d_r28(); d_c23(); d_r29(); d_stories()

build()

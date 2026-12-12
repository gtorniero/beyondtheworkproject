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

# =====================================================================================
# S06 · 15–21/12/2026 · cada peça numa cor só (RACKET lima, RUN laranja, SURF azul; marca-mãe em preto e branco)
# Continua o S05 (seg 14/12 = carrossel): reel ter/qui/sáb/seg, carrossel qua/sex/dom. Sem ilustração de equipamento.
# Números da marca só os já aprovados nas peças (183 raquetes medidas; 13 tipos de prancha): o repo do site não estava acessível nesta sessão.
# =====================================================================================
CTA_D = {'racket': ('A raquete certa para o seu jogo e <span style="color:var(--racket)">o seu braço.</span>', ['183 raquetes medidas, cruzadas com você', 'Peso, balanço e swingweight pro seu jogo', 'Você vê a prévia antes de pagar'], 'Teste grátis · sem cadastro', 'Fazer o teste grátis →', 'sportdna.com.br/racket'),
         'run': ('O tênis certo para <span style="color:var(--run)">o seu jeito de correr.</span>', ['Drop, espuma e custo por km pro seu perfil', 'Relatório completo grátis', 'Nenhuma marca no comando'], 'Grátis · sem cadastro', 'Descobrir meu tênis →', 'sportdna.com.br/run'),
         'surf': ('A prancha certa para <span style="color:var(--surf)">o seu surf e o seu mar.</span>', ['Tipo, medidas e litragem certos para você', '13 tipos de prancha disputam o seu resultado', 'Você vê a prévia antes de decidir'], 'Prévia grátis · 3 minutos · sem cadastro', 'Descobrir minha prancha →', 'sportdna.com.br/surf')}

# -------------------------------------------------------------------------------------
# D-R22 · Reel MEME RUN (ter 15/12) · O convite pra correr no dia 25, no grupo da família
# -------------------------------------------------------------------------------------
def d_r22():
    T = 15.0; tl = TL(T); O = 'var(--run)'
    def bub(n, t, tt, me=False):
        al = 'flex-end' if me else 'flex-start'
        bg = O if me else '#1F1F1E'
        fg = 'var(--ink)' if me else '#fff'
        nm = '' if me else f'<div class="m" style="font-size:24px;color:{O};margin-bottom:6px">{n}</div>'
        return f'<div style="display:flex;justify-content:{al};margin:16px 0;{at(tt,"rise",.3)}"><div class="bub" style="background:{bg};color:{fg}">{nm}{t}</div></div>'
    msgs = [bub('', 'alguém topa correr dia 25 às 6h? 🏃', .9, True), bub('Tia Lu', '6h DO DIA 25?', 2.4), bub('Primo', 'kkkkkkkkk', 3.4),
            bub('Vó', 'meu filho, dia 25 é pra dormir', 4.5), bub('Tio', 'corro até a geladeira, serve?', 5.8)]
    s1 = f'''<div {SC(tl, 0, 9.6)}>
      <div class="abs" style="inset:0;background:var(--ink)"></div>
      <div class="abs" style="left:90px;top:260px;width:900px;display:flex;align-items:center;gap:20px;border-bottom:2px solid var(--line);padding-bottom:22px">
        <div style="width:80px;height:80px;border-radius:50%;background:{O}"></div><div><div class="t" style="font-size:44px">família 🎄</div><div class="m" style="font-size:24px;color:var(--muted)">18 participantes</div></div></div>
      <div class="abs" style="left:90px;top:410px;width:900px">{''.join(msgs)}</div>
      <div class="abs m" style="left:90px;top:1300px;font-size:30px;color:var(--muted);{at(7.2,'fade')}">visto por 18 · 0 confirmados</div>
    </div>'''
    s2 = f'''<div {SC(tl, 9.6, T)}>
      <div class="abs" style="inset:0;background:{O}"></div>
      <div class="abs t" style="left:90px;top:380px;width:900px;font-size:118px;color:var(--ink);{at(9.65,'rise')}">Dia 25, 6h: corre sozinho.</div>
      <div class="abs" style="left:90px;top:760px;width:900px;font-size:52px;font-weight:700;color:var(--ink);line-height:1.3;{at(10.5,'fade')}">Mas com o tênis certo pro seu jeito de correr.</div>
      <div class="abs" style="left:90px;top:1060px;{at(11.2,'pop')}">{logo('rundna-logo-preto', 560)}</div>
      <div class="abs m" style="left:90px;top:1240px;font-size:34px;color:var(--ink);{at(11.6,'fade')}">Relatório completo grátis · sportdna.com.br/run</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s1}{s2}</section>'
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:{O};color:var(--ink)">
      <div class="abs t" style="left:80px;top:80px;width:920px;font-size:92px">"Alguém topa correr dia 25 às 6h?"</div>
      <div class="abs" style="left:80px;top:430px;width:920px">
        <div style="margin:14px 0"><div class="bub" style="background:var(--ink);color:#fff;display:inline-block;font-size:46px"><div class="m" style="font-size:24px;color:{O}">Tia Lu</div>6h DO DIA 25?</div></div>
        <div style="margin:14px 0"><div class="bub" style="background:var(--ink);color:#fff;display:inline-block;font-size:46px"><div class="m" style="font-size:24px;color:{O}">Vó</div>meu filho, dia 25 é pra dormir</div></div>
        <div style="margin:14px 0"><div class="bub" style="background:var(--ink);color:#fff;display:inline-block;font-size:46px"><div class="m" style="font-size:24px;color:{O}">Tio</div>corro até a geladeira, serve?</div></div></div>
      <div class="abs" style="left:80px;top:1150px"><span class="tagm" style="background:var(--ink);color:{O}">VISTO POR 18 · 0 CONFIRMADOS</span></div></div>'''
    piece(id='D-R22', fmt='reel', day=1, slot='19h45', title='RUN · Meme: o convite pra correr no dia 25, no grupo da família', total=T, poster=.45, kind='meme',
          music='S05/sportdna/reels/D-R20.mp4',
          html=doc('D-R22', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, O),
          caption=('"Alguém topa correr dia 25 às 6h?" 🏃\n'
                   'Grupo da família: "6h DO DIA 25?", "dia 25 é pra dormir", "corro até a geladeira, serve?". Visto por 18, 0 confirmados.\n\n'
                   'Manda pro corredor da sua família (ou marca quem vai com você) 👇\n'
                   'O RUN DNA mostra o tênis certo pro seu jeito de correr. Relatório completo grátis: link na bio.\n#corrida #corredores #rundna #natal #meme'),
          notes='Meme em conversa de grupo (genérica, sem marca de app, nomes fictícios), sem etiqueta na tela (pedido do Gui de 04/12). Ideia nova (convite do corredor no Natal). 100% nas cores do RUN. "Relatório completo grátis" = texto já aprovado. Música de banco do D-R20 aprovado (S05), saída suave.')

# -------------------------------------------------------------------------------------
# D-C17 · Carrossel RACKET (qua 16/12) · 4 sinais de que a sua raquete não combina com você
# -------------------------------------------------------------------------------------
SINAIS = [('O braço cansa antes do jogo acabar.', 'Raquete pesada demais, ou com swingweight alto, pro seu ritmo de jogo.'),
          ('O golpe chega sempre atrasado.', 'Raquete difícil de acelerar: peso e balanço na cabeça pesam no movimento.'),
          ('A bola sai sem controle.', 'Cabeça grande com corda frouxa pode dar potência sobrando pro seu golpe.'),
          ('Só sai bom no centro exato.', 'Cabeça pequena pro seu nível: o sweet spot fica curto e cobra precisão.')]

def d_c17():
    R = 'var(--racket)'
    pages = [page(f'''<div class="abs grid-bg" style="inset:0"></div>
      {head('racket', 'SINAIS', '1/6')}
      <div class="abs big" style="left:60px;top:130px;font-size:520px;color:{R}">4</div>
      <div class="abs t" style="left:80px;top:620px;width:920px;font-size:100px">sinais de que a sua raquete não combina com você.</div>
      <div class="abs" style="left:80px;top:1080px;font-size:40px;font-weight:700;color:{R}">Arrasta e confere o seu jogo →</div>{pe('racket')}''')]
    for i, (t, sub) in enumerate(SINAIS):
        pages.append(page(f'''<div class="abs grid-bg" style="inset:0"></div>{head('racket', 'SINAIS', f'{i + 2}/6')}
          <div class="abs" style="left:80px;top:170px"><span class="tagm" style="background:{R};color:var(--ink);font-size:40px">SINAL {i + 1}</span></div>
          <div class="abs t" style="left:80px;top:300px;width:920px;font-size:104px">{t}</div>
          <div class="abs rule" style="left:80px;top:{720 if len(t) < 30 else 800}px;width:920px"></div>
          <div class="abs m" style="left:80px;top:{760 if len(t) < 30 else 840}px;font-size:26px;color:var(--muted)">O QUE PODE SER</div>
          <div class="abs" style="left:80px;top:{820 if len(t) < 30 else 900}px;width:900px;font-size:46px;line-height:1.35;color:#D6D6D3">{sub}</div>{pe('racket')}'''))
    pages.append(page(f'''<div class="abs" style="inset:0;background:{R}"></div>
      <div class="abs m" style="left:80px;top:70px;font-size:26px;letter-spacing:.1em;color:var(--ink)">RACKET DNA · 6/6</div>
      <div class="abs t" style="left:80px;top:150px;width:920px;font-size:104px;color:var(--ink)">Nenhum sinal decide sozinho.</div>
      <div class="abs" style="left:80px;top:560px;width:900px;font-size:48px;font-weight:700;line-height:1.35;color:var(--ink)">Peso, balanço, swingweight, cabeça e corda mudam juntos. O RACKET DNA cruza tudo com o seu jogo em 183 raquetes medidas.</div>
      <div class="abs" style="left:80px;top:1000px;font-size:40px;font-weight:700;color:var(--ink)">🔖 Salva e manda pro parceiro de quadra.</div>
      <div class="abs" style="left:80px;top:1240px">{logo('racketdna-logo-preto', 260)}</div>'''))
    pages.append(C.endcard(END['racket']))
    piece(id='D-C17', fmt='carrossel', day=2, slot='12h30', title='RACKET: 4 sinais de que a sua raquete não combina com você', kind='utilidade', w=1080, h=1350,
          html=doc('D-C17', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('4 sinais de que a sua raquete não combina com você. 🎾\n'
                   'O braço cansa antes do jogo acabar, o golpe chega atrasado, a bola sai sem controle ou só sai bom no centro exato.\n'
                   'Nenhum sinal decide sozinho: peso, balanço, swingweight, cabeça e corda mudam juntos.\n\n'
                   '🔖 Salva e manda pro seu parceiro de quadra.\n'
                   'Faça o teste grátis: link na bio.\n#tenis #raquete #racketdna #tenisamador #beachtennis'),
          notes='100% nas cores do RACKET (lima, preto e branco). Sem ilustração de raquete: tipografia e grade. Sem promessa de lesão ou desempenho ("o que pode ser"). 183 raquetes = número já aprovado (D-R15/D-C13). Card final = CTA RACKET aprovado do S04 (D-C11-5). Capa escura entre o laranja do D-R22 e o azul do D-R23 na grade.')

# -------------------------------------------------------------------------------------
# D-R23 · Reel TREND SURF (qui 17/12) · Me diga que você é surfista sem dizer que é surfista
# -------------------------------------------------------------------------------------
def d_r23():
    T = 15.0; tl = TL(T); S = 'var(--surf)'
    frases = ['Sabe a hora da maré de amanhã. Não sabe o aniversário do primo.', 'Olha a previsão antes de olhar as mensagens.',
              'Tem areia no carro desde 2019.', 'Chama qualquer coisa parada de "flat".']
    s0 = f'''<div {SC(tl, 0, 2.6)}>
      <div class="abs" style="inset:0;background:{S}"></div>
      <div class="abs t" style="left:90px;top:500px;width:900px;font-size:112px;color:var(--ink);{at(.05,'rise')}">Me diga que você é surfista sem dizer que é surfista.</div>
    </div>'''
    sc = ''
    for k, f in enumerate(frases):
        a, z = 2.6 + k * 2.3, 2.6 + (k + 1) * 2.3
        sc += f'''<div {SC(tl, a, z)}>
          <div class="abs grid-bg" style="inset:0;background-color:{'var(--ink)' if k % 2 == 0 else 'var(--surface)'}"></div>
          <div class="abs big" style="left:80px;top:330px;font-size:220px;color:{S};{at(a + .02,'pop')}">0{k + 1}</div>
          <div class="abs t" style="left:90px;top:640px;width:900px;font-size:{96 if len(f) < 40 else 84}px;{at(a + .2,'rise')}">{f}</div>
        </div>'''
    e = 2.6 + 4 * 2.3
    s9 = f'''<div {SC(tl, e, T)}>
      <div class="abs" style="inset:0;background:var(--ink)"></div>
      <div class="abs t" style="left:90px;top:360px;width:900px;font-size:96px;{at(e + .05,'rise')}">E sabe quantos litros tem a prancha. <span style="color:{S}">Sabe?</span></div>
      <div class="abs" style="left:90px;top:820px;{at(e + .5,'pop')}">{logo(LOGO['surf'], 600)}</div>
      <div class="abs m" style="left:90px;top:1030px;width:900px;font-size:34px;color:{S};{at(e + .9,'fade')}">Pelo seu peso, o seu nível e o seu mar · sportdna.com.br/surf</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{sc}{s9}</section>'
    lista = ''.join(f'<div style="display:flex;gap:26px;padding:18px 0;border-bottom:2px solid rgba(10,10,10,.25)"><span class="m" style="font-size:36px;width:60px">0{k + 1}</span><span style="font-size:40px;font-weight:700">{f}</span></div>' for k, f in enumerate(frases))
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:{S};color:var(--ink)">
      <div class="abs t" style="left:80px;top:80px;width:920px;font-size:90px">Me diga que você é surfista sem dizer que é surfista.</div>
      <div class="abs" style="left:80px;top:520px;width:920px">{lista}</div>
      <div class="abs" style="left:80px;top:1200px">{logo('surfdna-logo-preto', 280)}</div></div>'''
    piece(id='D-R23', fmt='reel', day=3, slot='19h45', title='SURF · Trend "me diga sem dizer": surfista', total=T, poster=.4, kind='trend',
          music='S05/sportdna/reels/D-R21.mp4',
          html=doc('D-R23', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, S),
          caption=('Me diga que você é surfista sem dizer que é surfista. 🌊\n'
                   'Sabe a hora da maré de amanhã e não sabe o aniversário do primo. Tem areia no carro desde 2019.\n'
                   'E a prancha: sabe quantos litros tem?\n\n'
                   'Manda no grupo do surf e completa com a sua 👇\n'
                   'O SURF DNA calcula a prancha pro seu peso, o seu nível e o seu mar. Link na bio.\n#surf #surfdna #surfista #verao #trend'),
          notes='Trend "me diga sem dizer" (formato novo para a SPORT DNA). 100% nas cores do SURF. Sem desenho de prancha. Frases de identidade, sem número de desempenho. Texto do SURF DNA igual ao aprovado. Música de banco do D-R21 aprovado (S05), saída suave. Motivo de envio: grupo do surf completa a lista.')

# -------------------------------------------------------------------------------------
# D-C18 · Carrossel RUN (sex 18/12) · Correr no calor: 5 ajustes de verão
# -------------------------------------------------------------------------------------
CALOR = [('Sai cedo ou no fim da tarde.', 'Fuja do sol forte do meio do dia. Antes das 8h e depois das 17h o asfalto está mais frio.'),
         ('Água antes, durante e depois.', 'Em treino longo, leva água ou planeja paradas no caminho.'),
         ('Roupa clara e leve.', 'Tecido que seca rápido, boné e protetor solar.'),
         ('Baixa o ritmo.', 'No calor, o mesmo pace cansa mais. Corre pela sensação, não pelo relógio.'),
         ('Tênis que respira.', 'Cabedal ventilado e meia que seca rápido ajudam a evitar bolha.')]

def d_c18():
    O = 'var(--run)'
    pages = [page(f'''<div class="abs grid-bg" style="inset:0"></div>
      {head('run', 'VERÃO', '1/7')}
      <div class="abs t" style="left:80px;top:160px;width:920px;font-size:120px">Correr no calor:</div>
      <div class="abs big" style="left:60px;top:320px;font-size:420px;color:{O}">5</div>
      <div class="abs t" style="left:80px;top:720px;width:920px;font-size:110px;color:{O}">ajustes de verão.</div>
      <div class="abs" style="left:80px;top:1020px;font-size:40px;font-weight:700">O verão começa seg 21/12. Arrasta →</div>{pe('run')}''')]
    for i, (t, sub) in enumerate(CALOR):
        pages.append(page(f'''<div class="abs grid-bg" style="inset:0"></div>{head('run', 'VERÃO', f'{i + 2}/7')}
          <div class="abs big" style="left:70px;top:150px;font-size:300px;color:{O}">0{i + 1}</div>
          <div class="abs t" style="left:80px;top:500px;width:920px;font-size:96px">{t}</div>
          <div class="abs" style="left:80px;top:{740 if len(t) < 22 else 840}px;width:900px;font-size:46px;line-height:1.35;color:#D6D6D3">{sub}</div>{pe('run')}'''))
    pages.append(C.endcard(END['run']))
    piece(id='D-C18', fmt='carrossel', day=4, slot='12h30', title='RUN: correr no calor, 5 ajustes de verão', kind='utilidade', w=1080, h=1350,
          html=doc('D-C18', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('Correr no calor: 5 ajustes de verão. ☀️\n'
                   'Sai cedo ou no fim da tarde, água antes, durante e depois, roupa clara, ritmo mais baixo e tênis que respira.\n\n'
                   '🔖 Salva e manda pro grupo da corrida antes do primeiro longão do verão.\n'
                   'O RUN DNA mostra o tênis certo pro seu jeito de correr. Relatório completo grátis: link na bio.\n#corrida #corredores #rundna #verao #calor'),
          notes='100% nas cores do RUN (laranja, preto e branco). Orientações gerais de bom senso, sem promessa de saúde ou desempenho e sem número clínico. Tema novo (verão começa em 21/12). Card final = CTA RUN aprovado do S04 (D-C12-6). Capa escura com número laranja.')

# -------------------------------------------------------------------------------------
# D-R24 · Reel MEME RACKET (sáb 19/12) · POV: o tio pede a sua raquete emprestada no dia 25
# -------------------------------------------------------------------------------------
def d_r24():
    T = 15.0; tl = TL(T); R = 'var(--racket)'
    falas = [('"Deixa eu dar umas raquetadas."', 'minuto 1'), ('"Essa é pesada, hein."', 'minuto 2'),
             ('"No meu tempo era de madeira."', 'minuto 3'), ('"A corda tá frouxa."', 'não tá')]
    s0 = f'''<div {SC(tl, 0, 2.6)}>
      <div class="abs" style="inset:0;background:{R}"></div>
      <div class="abs" style="left:90px;top:420px;{at(.05,'fade')}"><span class="tagm" style="background:var(--ink);color:{R};font-size:40px">POV</span></div>
      <div class="abs t" style="left:90px;top:540px;width:900px;font-size:110px;color:var(--ink);{at(.25,'rise')}">O tio pede a sua raquete emprestada no dia 25.</div>
    </div>'''
    sc = ''
    for k, (f, lbl) in enumerate(falas):
        a, z = 2.6 + k * 2.3, 2.6 + (k + 1) * 2.3
        sc += f'''<div {SC(tl, a, z)}>
          <div class="abs grid-bg" style="inset:0;background-color:{'var(--ink)' if k % 2 == 0 else 'var(--surface)'}"></div>
          <div class="abs m" style="left:90px;top:400px;font-size:34px;color:{R};{at(a + .02,'fade')}">{lbl.upper()}</div>
          <div class="abs t" style="left:90px;top:480px;width:900px;font-size:{110 if len(f) < 26 else 96}px;{at(a + .15,'rise')}">{f}</div>
        </div>'''
    e = 2.6 + 4 * 2.3
    s9 = f'''<div {SC(tl, e, T)}>
      <div class="abs" style="inset:0;background:var(--ink)"></div>
      <div class="abs t" style="left:90px;top:360px;width:900px;font-size:96px;{at(e + .05,'rise')}">Cada braço pede <span style="color:{R}">uma raquete.</span></div>
      <div class="abs" style="left:90px;top:720px;{at(e + .5,'pop')}">{logo(LOGO['racket'], 600)}</div>
      <div class="abs m" style="left:90px;top:930px;font-size:34px;color:{R};{at(e + .9,'fade')}">Teste grátis e sem cadastro · sportdna.com.br/racket</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{sc}{s9}</section>'
    lista = ''.join(f'<div style="display:flex;justify-content:space-between;gap:20px;padding:20px 0;border-bottom:2px solid rgba(10,10,10,.25)"><span class="t" style="font-size:50px">{f}</span><span class="m" style="font-size:26px;white-space:nowrap;padding-top:14px">{l.upper()}</span></div>' for f, l in falas)
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:{R};color:var(--ink)">
      <div class="abs" style="left:80px;top:80px"><span class="tagm" style="background:var(--ink);color:{R}">POV</span></div>
      <div class="abs t" style="left:80px;top:180px;width:920px;font-size:88px">O tio pede a sua raquete emprestada no dia 25.</div>
      <div class="abs" style="left:80px;top:560px;width:920px">{lista}</div></div>'''
    piece(id='D-R24', fmt='reel', day=5, slot='19h45', title='RACKET · Meme POV: o tio pede a sua raquete emprestada no dia 25', total=T, poster=.5, kind='meme',
          music='S05/sportdna/reels/D-R19.mp4',
          html=doc('D-R24', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, R),
          caption=('POV: o tio pede a sua raquete emprestada no dia 25. 🎾\n'
                   '"Essa é pesada, hein." "No meu tempo era de madeira." "A corda tá frouxa." (Não tá.)\n'
                   'Cada braço pede uma raquete.\n\n'
                   'Manda pro parceiro de quadra e marca o tio 👇\n'
                   'Faça o teste grátis: link na bio.\n#tenis #raquete #racketdna #natal #beachtennis'),
          notes='Meme POV (formato novo para o RACKET), família no Natal. 100% nas cores do RACKET, sem desenho de raquete. Não repete desculpas (D-R8), "raquete do ídolo" nem presente (D-R12). Música de banco do D-R19 aprovado (S05), saída suave.')

# -------------------------------------------------------------------------------------
# D-C19 · Carrossel SURF (dom 20/12) · Previsão do mar: 4 números antes de sair de casa
# -------------------------------------------------------------------------------------
PREV = [('Altura do swell', 'm', 'A altura da ondulação. Mais alto não é melhor: escolhe o mar do seu nível.'),
        ('Período', 's', 'O intervalo entre as ondulações. Período maior costuma trazer onda mais forte e organizada.'),
        ('Vento', 'km/h', 'Terral (da terra pro mar) deixa a onda lisa. Maral (do mar pra terra) bagunça.'),
        ('Maré', 'h', 'Cada pico funciona melhor numa maré. Anota a hora da cheia e da seca.')]

def d_c19():
    S = 'var(--surf)'
    pages = [page(f'''<div class="abs grid-bg" style="inset:0"></div>
      <div class="abs m" style="left:80px;top:70px;font-size:26px;letter-spacing:.1em;color:{S}">SURF DNA · PREVISÃO</div>
      <div class="abs t" style="left:80px;top:150px;width:920px;font-size:110px">4 números antes de sair de casa.</div>
      <div class="abs" style="left:80px;top:520px;width:920px;display:grid;grid-template-columns:1fr 1fr;gap:24px">{''.join(f'<div style="border:4px solid {"var(--surf)" if k else "var(--surf)"};border-radius:22px;padding:30px 32px;height:300px;position:relative;background:{"var(--surf)" if k == 0 else "transparent"};color:{"var(--ink)" if k == 0 else "#fff"}"><div class="m" style="font-size:28px;color:{"var(--ink)" if k == 0 else "var(--surf)"}">{n.upper()}</div><div class="big" style="position:absolute;left:32px;bottom:30px;font-size:150px">?<span class="m" style="font-size:36px;letter-spacing:0"> {u}</span></div></div>' for k, (n, u, _) in enumerate(PREV))}</div>
      {pe('surf')}''')]
    for i, (n, u, txt) in enumerate(PREV):
        pages.append(page(f'''<div class="abs grid-bg" style="inset:0"></div>{head('surf', 'PREVISÃO', f'{i + 2}/6')}
          <div class="abs big" style="left:70px;top:150px;font-size:260px;color:{S}">{i + 1}</div>
          <div class="abs t" style="left:80px;top:440px;width:920px;font-size:104px">{n}</div>
          <div class="abs m" style="left:80px;top:580px;font-size:34px;color:{S}">UNIDADE · {u}</div>
          <div class="abs" style="left:80px;top:680px;width:900px;font-size:48px;line-height:1.35;color:#D6D6D3">{txt}</div>{pe('surf')}'''))
    pages.append(C.endcard(END['surf']))
    piece(id='D-C19', fmt='carrossel', day=6, slot='12h30', title='SURF: previsão do mar, 4 números antes de sair de casa', kind='utilidade', w=1080, h=1350,
          html=doc('D-C19', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('Previsão do mar: 4 números antes de sair de casa. 🌊\n'
                   'Altura do swell, período, vento (terral ou maral) e maré. Com eles, você sabe se vale a pena ir e qual prancha levar.\n\n'
                   '🔖 Salva e manda pra quem vai pegar a primeira onda do verão.\n'
                   'O SURF DNA calcula a prancha pro seu peso, o seu nível e o seu mar. Link na bio.\n#surf #surfdna #previsao #verao #ondas'),
          notes='100% nas cores do SURF (azul, petróleo, preto e off-white). Conceitos gerais de previsão (swell, período, vento terral/maral, maré), sem número de desempenho. Sem desenho de prancha. Card final = CTA SURF aprovado (D-C9-6, S03). Capa escura (o D-R25 ao lado ficou claro) para alternar a grade.')

# -------------------------------------------------------------------------------------
# D-R25 · Reel TREND marca-mãe (seg 21/12) · Começou o verão: isso ou aquilo?
# -------------------------------------------------------------------------------------
def d_r25():
    T = 15.0; tl = TL(T)
    pares = [('Quadra', 'Mar'), ('6h', '18h'), ('Longão', 'Tiro'), ('Saque', 'Devolução')]
    s0 = f'''<div {SC(tl, 0, 2.6)}>
      <div class="abs" style="inset:0;background:var(--off)"></div>
      <div class="abs m" style="left:90px;top:420px;font-size:34px;color:var(--mutedL);{at(.05,'fade')}">SEG 21/12 · 17H50</div>
      <div class="abs t" style="left:90px;top:500px;width:900px;font-size:120px;color:var(--ink);{at(.2,'rise')}">Começou o verão. Isso ou aquilo?</div>
    </div>'''
    sc = ''
    for k, (a1, a2) in enumerate(pares):
        a, z = 2.6 + k * 2.3, 2.6 + (k + 1) * 2.3
        sc += f'''<div {SC(tl, a, z)}>
          <div class="abs" style="left:0;top:0;width:1080px;height:960px;background:var(--ink)"></div>
          <div class="abs" style="left:0;top:960px;width:1080px;height:960px;background:var(--off)"></div>
          <div class="abs big" style="left:0;right:0;top:560px;text-align:center;font-size:{min(200, int(860 / (0.98 * len(a1))))}px;color:#fff;{at(a + .05,'pop')}">{a1}</div>
          <div class="abs" style="left:440px;top:900px;width:200px;height:120px;border-radius:60px;background:#fff;border:4px solid var(--ink);display:flex;align-items:center;justify-content:center;{at(a + .3,'pop')}"><span class="m" style="font-size:44px;color:var(--ink)">ou</span></div>
          <div class="abs big" style="left:0;right:0;top:1120px;text-align:center;font-size:{min(200, int(860 / (0.98 * len(a2))))}px;color:var(--ink);{at(a + .5,'pop')}">{a2}</div>
        </div>'''
    e = 2.6 + 4 * 2.3
    s9 = f'''<div {SC(tl, e, T)}>
      <div class="abs" style="inset:0;background:var(--ink)"></div>
      <div class="abs t" style="left:90px;top:360px;width:900px;font-size:92px;{at(e + .05,'rise')}">Seja qual for, tem um teste pro seu jeito.</div>
      <div class="abs" style="left:90px;top:740px;{at(e + .4,'pop')}">{logo('sportdna-logo-branco', 600)}</div>
      <div class="abs m" style="left:90px;top:960px;font-size:34px;{at(e + .8,'fade')}">RACKET · RUN · SURF · sportdna.com.br</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{sc}{s9}</section>'
    grid = ''.join(f'<div style="display:flex;align-items:center;justify-content:space-between;padding:22px 0;border-bottom:2px solid var(--line)"><span class="big" style="font-size:{min(76, int(400 / (0.98 * len(a))))}px">{a}</span><span class="m" style="font-size:30px;color:var(--muted)">OU</span><span class="big" style="font-size:{min(76, int(400 / (0.98 * len(b))))}px">{b}</span></div>' for a, b in pares)
    grid = grid.replace('var(--line)', 'var(--lineL)')
    cover = f'''<div class="page light" style="width:1080px;height:1350px;background:var(--off);color:var(--ink)">
      <div class="abs m" style="left:80px;top:80px;font-size:28px;color:var(--mutedL)">SEG 21/12 · COMEÇOU O VERÃO</div>
      <div class="abs t" style="left:80px;top:150px;width:920px;font-size:104px">Isso ou aquilo?</div>
      <div class="abs" style="left:80px;top:400px;width:920px">{grid}</div>
      <div class="abs" style="left:80px;top:1200px">{logo('sportdna-logo-fundo-claro', 280)}</div></div>'''
    piece(id='D-R25', fmt='reel', day=7, slot='19h45', title='SPORT DNA · Trend isso ou aquilo: começou o verão', total=T, poster=.4, kind='trend',
          music='S04/sportdna/reels/D-R14.mp4',
          html=doc('D-R25', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, 'var(--off)'),
          caption=('Começou o verão. Isso ou aquilo? ☀️\n'
                   'Quadra ou mar? 6h ou 18h? Longão ou tiro? Saque ou devolução?\n\n'
                   'Responde nos comentários e manda pro seu parceiro de treino responder também 👇\n'
                   'Seja qual for, tem um teste pro seu jeito: RACKET, RUN e SURF. Link na bio.\n#sportdna #verao #tenis #corrida #surf'),
          notes='Trend "isso ou aquilo" na marca-mãe, só preto, branco e off-white (sem misturar as cores dos esportes). Sai no primeiro dia do verão (solstício: seg 21/12, 17h50 em Brasília). Capa clara (off-white) para não empilhar preto sobre o D-C18 na grade. Música de banco do D-R14 aprovado (S04), saída suave. Motivo de envio: o parceiro de treino responde.')

# -------------------------------------------------------------------------------------
# Stories (1 sequência de 3 por dia, 12h, sem adesivo): Dicionário DNA, layout tipográfico aprovado
# -------------------------------------------------------------------------------------
DIC6 = [(1, 'racket', 'Tensão', 'Quanto a corda é esticada na máquina, em quilos ou libras.',
         'Mais tensão, mais controle. Menos tensão, mais potência e conforto. E a corda perde tensão com o tempo, mesmo parada.'),
        (2, 'run', 'Cadência', 'Quantos passos você dá por minuto correndo.',
         'Passada um pouco mais curta e cadência um pouco maior costumam suavizar o impacto. Muda aos poucos.'),
        (3, 'surf', 'Funboard', 'Prancha intermediária entre o longboard e a pranchinha, com bastante volume.',
         'É a ponte de quem saiu da prancha macia e ainda não está pronto pra pranchinha.'),
        (4, 'racket', 'Aro', 'A moldura da raquete, onde a corda é presa. A espessura muda o comportamento.',
         'Aro mais grosso dá mais potência e estabilidade. Mais fino dá mais sensibilidade e controle.'),
        (5, 'run', 'Tênis neutro', 'Tênis sem reforço de estabilidade no lado de dentro do pé.',
         'Serve pra muita gente. O de estabilidade tem reforço pra quem precisa de mais apoio.'),
        (6, 'surf', 'Bico', 'A parte da frente da prancha, também chamada de nose.',
         'Bico largo e arredondado ajuda a remar e equilibrar. Bico fino entra melhor em onda cavada.'),
        (7, 'run', 'Biqueira', 'O espaço na frente do tênis, onde ficam os dedos (toe box).',
         'No calor e em corrida longa o pé incha um pouco: deixa cerca de um dedo de folga na frente.')]

def d_stories():
    for n, (d, sp, termo, defi, prat) in enumerate(DIC6):
        sid = f'D-S{37 + n}'; c = COR[sp]; nm = NOME[sp].split()[0]
        f1 = f'''<section class="page" style="width:1080px;height:1920px">
          <div class="abs lbl" style="left:80px;top:300px">DICIONÁRIO DNA · {nm}</div>
          <div class="abs" style="left:80px;top:360px;width:920px;height:6px;background:{c}"></div>
          <div class="abs t" style="left:80px;top:440px;width:920px;font-size:{170 if len(termo) < 10 else 130}px;color:{c}">{termo}</div>
          <div class="abs t" style="left:80px;top:{760 if len(termo) < 10 else 720}px;width:920px;font-size:64px;line-height:1.15">{defi}</div>
          <div class="abs" style="left:80px;top:1380px;font-size:40px;color:var(--muted)">Salva e manda pro seu parceiro de treino.</div>
          <div class="abs" style="left:80px;top:1480px">{logo(LOGO[sp], 300)}</div></section>'''
        f2 = f'''<section class="page" style="width:1080px;height:1920px">
          <div class="abs lbl" style="left:80px;top:300px">NA PRÁTICA · {nm}</div>
          <div class="abs" style="left:80px;top:360px;width:920px;height:6px;background:{c}"></div>
          <div class="abs t" style="left:80px;top:440px;font-size:110px;color:{c}">{termo}</div>
          <div class="abs t" style="left:80px;top:660px;width:920px;font-size:68px;line-height:1.15">{prat}</div>
          <div class="abs" style="left:80px;top:1380px;font-size:40px;color:var(--muted)">Qual é o certo pra você? O teste responde →</div>
          <div class="abs" style="left:80px;top:1480px">{logo(LOGO[sp], 300)}</div></section>'''
        h, items, selo, botao, url = CTA_D[sp]
        f3 = f'''<section class="page" style="width:1080px;height:1920px">
          <div class="abs" style="left:80px;top:300px">{logo(LOGO[sp], 380)}</div>
          <div class="abs t" style="left:80px;top:430px;width:920px;font-size:104px">{h}</div>
          <div class="abs" style="left:80px;top:850px;width:920px;display:grid;gap:26px">{''.join(f'<div style="display:flex;gap:24px;align-items:center;font-size:46px;font-weight:700"><span style="flex:none;width:58px;height:58px;border-radius:50%;background:{c};color:var(--ink);display:flex;align-items:center;justify-content:center;font-size:34px">✓</span>{it}</div>' for it in items)}</div>
          <div class="abs" style="left:80px;top:1290px"><span style="display:inline-block;border:3px solid {c};color:{c};border-radius:14px;padding:10px 22px;font-size:34px;font-weight:700">{selo}</span></div>
          <div class="abs" style="left:80px;top:1390px;width:920px;height:140px;border-radius:30px;background:{c};color:var(--ink);display:flex;align-items:center;justify-content:center"><span class="t" style="font-size:60px">{botao}</span></div>
          <div class="abs m" style="left:0;right:0;top:1570px;text-align:center;font-size:38px">{url}</div></section>'''
        piece(id=sid, fmt='story', day=d, slot='12h', title=f'Dicionário DNA: {termo} · sequência de 3', w=1080, h=1920, frames=3,
              html=doc(sid, FONTS, CSS, f1 + f2 + f3, 1080, 1920), caption='(story, sem legenda; postar os 3 quadros em sequência, no mesmo horário)', sticker='', kind='story',
              notes=f'Sequência de 3 sem adesivo, layout tipográfico aprovado (sem ilustração de equipamento): termo → na prática → CTA {NOME[sp]} (mesmo quadro aprovado no S05). Uma cor só ({NOME[sp]}). Termo novo (não usado nas últimas 4 semanas).')

def build():
    d_r22(); d_c17(); d_r23(); d_c18(); d_r24(); d_c19(); d_r25(); d_stories()

build()

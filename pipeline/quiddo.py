"""Quiddo · Pack Semanal 06. Fraunces 900 + Nunito; creme/tinta/mata; contorno grosso e sombra dura.
Bichos, olho, símbolos e cortinas saem do código do site (assets/quiddo/art.json, gerado de src/lib)."""
import json, re
import common as C
from common import TL, at, doc, add

AQ = C.A / 'quiddo'
ART = json.loads((AQ / 'art.json').read_text())
INK = '#0E2A22'

FONTS = (C.font_face('Fraunces', 'Fraunces-900.woff2', '900') +
         C.font_face('Nunito', 'Nunito-var.woff2', '600 900'))

CSS = """
:root{--creme:#FFF6E6;--tinta:#0E2A22;--mata:#0B5D45;--verde:#13A07A;--amarelo:#FFC83D;--laranja:#FF7A1A;--azul:#1E7FD6;--vermelho:#E5383B;--ceu:#5BC0EB;--branco:#fff;--txt2:#4A5E56;
--ease-pop:cubic-bezier(.34,1.56,.64,1);--ease-rise:cubic-bezier(.2,.8,.2,1);--ease-grow:cubic-bezier(.2,.8,.2,1);--ease-slideL:cubic-bezier(.2,.8,.2,1);--ease-slideR:cubic-bezier(.2,.8,.2,1);--ease-fade:linear;--ease-drop:cubic-bezier(.3,1.3,.5,1)}
.page{background:var(--creme);color:var(--tinta);font-family:Nunito,sans-serif;font-weight:700}
.page.esc{background:var(--mata);color:var(--creme)}
.t{font-family:Fraunces,serif;font-weight:900;letter-spacing:-.02em;line-height:.98}
.mt{display:inline-block;background:var(--amarelo);color:var(--tinta);padding:0 .14em;margin:0 -.04em;transform:rotate(-2deg);border-radius:.08em}
.card{background:#fff;border:6px solid var(--tinta);border-radius:34px;box-shadow:0 12px 0 var(--tinta);color:var(--tinta)}
.chip{display:inline-flex;align-items:center;gap:12px;border:5px solid var(--tinta);border-radius:999px;padding:10px 26px;font-weight:900;font-size:30px;background:#fff;color:var(--tinta);box-shadow:0 6px 0 var(--tinta)}
.resp{display:flex;align-items:center;gap:22px;border:6px solid var(--tinta);border-radius:28px;box-shadow:0 10px 0 var(--tinta);padding:22px 28px;font-weight:900;font-size:40px;color:#fff}
.resp .sym{width:58px;height:58px;flex:none;color:#fff;--cut:transparent}
.resp.a{background:var(--verde)}.resp.b{background:var(--laranja)}.resp.c{background:var(--azul)}.resp.d{background:var(--vermelho)}
.resp .l{font-family:Fraunces;font-size:44px;opacity:.9;width:40px}
.av{display:block}
.mini{font-size:28px;font-weight:800}
.url{font-weight:900;font-size:34px;letter-spacing:.01em}
.sticker{position:absolute;border-radius:28px}
"""

def av(key, size, style=''):
    s = ART['av'][key]
    s = s.replace('width="120" height="120"', f'width="{size}" height="{size}"')
    return f'<span class="abs-av" style="display:inline-block;width:{size}px;height:{size}px;{style}">{s}</span>'

def sym(k, size=58, color='#fff'):
    return ART['sim'][k].replace('class="sym"', f'class="sym" style="width:{size}px;height:{size}px;color:{color}"')

def logo(kind='cor', w=300):
    f = {'cor': 'quiddo-cor.svg', 'neg': 'quiddo-negativo.svg', 'uma': 'quiddo-uma-cor.svg',
         'cor-s': 'quiddo-cor-slogan.svg', 'neg-s': 'quiddo-negativo-slogan.svg'}[kind]
    return C.svg_sized(AQ / f, w=w)

def mini(v, size):
    return ART['mini'][v].replace('class="mini-visual"', f'class="mini-visual" width="{size}" height="{size}"')

def cortina(v, w, h):
    return ART['cortina'][v].replace('<svg ', f'<svg width="{w}" height="{h}" ', 1)

LET = 'abcd'

def resp(k, text, style='', extra=''):
    return f'<div class="resp {LET[k]}" style="{style}">{sym(k)}<span>{text}</span>{extra}</div>'

def page(body, w=1080, h=1350, cls=''):
    return f'<section class="page {cls}" style="width:{w}px;height:{h}px">{body}</section>'

def piece(**kw):
    kw.setdefault('brand', 'Quiddo')
    return add(kw)

def cover_from_feed(feed_html_body, cls='', bg='var(--creme)'):
    """Capa 9:16 com a arte 4:5 no centro (y 285–1635): a grade mostra a arte inteira."""
    return doc('capa', FONTS, CSS, f'<section class="page {cls}" style="width:1080px;height:1920px;background:{bg}"><div class="abs" style="left:0;top:285px;width:1080px;height:1350px;overflow:hidden">{feed_html_body}</div></section>', 1080, 1920)


CSS += """
.mtw{display:inline-block;background:#fff;color:var(--tinta);padding:0 .14em;margin:0 -.04em;transform:rotate(-2deg);border-radius:.08em}
@property --n{syntax:'<integer>';inherits:false;initial-value:0}
.cnt{counter-reset:c var(--n)}.cnt::after{content:counter(c)}
"""

def cta_fim(y, cor='var(--amarelo)'):
    return f'<span class="chip" style="font-size:38px;background:{cor}">Faça o seu. Teste grátis.</span>'


FONTS += C.font_face('DM Sans', 'DMSans-var.woff2', '400 800')

CSS += """
.tg{position:relative;width:300px;height:150px;border-radius:999px;border:7px solid var(--tinta);background:#9AA7A1;box-shadow:0 10px 0 var(--tinta)}
.tg .k{position:absolute;left:12px;top:12px;width:112px;height:112px;border-radius:50%;background:#fff;border:6px solid var(--tinta)}
@keyframes knob{to{transform:translateX(150px)}}
@keyframes trk{to{background:#13A07A}}
@keyframes bgflip{0%{opacity:0}100%{opacity:1}}
.zz{font-family:Fraunces,serif;font-weight:900;color:var(--creme);opacity:.8}
.nota{background:#FFE58A;border:6px solid var(--tinta);border-radius:18px;box-shadow:0 12px 0 var(--tinta);
  background-image:repeating-linear-gradient(transparent 0 66px,rgba(14,42,34,.18) 66px 69px);background-position:0 120px}
.caderno{background:#fff;border:6px solid var(--tinta);border-radius:24px;box-shadow:0 12px 0 var(--tinta);overflow:hidden;
  background-image:linear-gradient(90deg,transparent 118px,#E5383B 118px 122px,transparent 122px),repeating-linear-gradient(transparent 0 70px,#BFD8F2 70px 73px)}
.tag{position:relative;display:inline-block;background:var(--amarelo);color:var(--tinta);border:6px solid var(--tinta);border-radius:20px 20px 20px 20px;box-shadow:0 10px 0 var(--tinta);padding:26px 40px 26px 86px}
.tag::before{content:'';position:absolute;left:28px;top:50%;width:30px;height:30px;margin-top:-15px;border-radius:50%;background:var(--creme);border:5px solid var(--tinta)}
.carta{background:#fff;border:6px solid var(--tinta);border-radius:30px;box-shadow:0 12px 0 var(--tinta);color:var(--tinta)}
.rot{display:inline-block;background:var(--tinta);color:var(--creme);font-family:Nunito;font-weight:900;font-size:54px;padding:14px 30px;border-radius:16px}
"""

def toggle(on=False, t=None, size=1.0):
    """Interruptor desenhado pela marca. t = momento em que liga (anima)."""
    if t is None:
        trk = 'background:#13A07A' if on else ''
        kn = 'transform:translateX(150px)' if on else ''
    else:
        trk = f'animation:trk .3s linear {t:.2f}s 1 both'
        kn = f'animation:knob .35s cubic-bezier(.3,1.4,.5,1) {t:.2f}s 1 both'
    return f'<div class="tg" style="{trk};transform:scale({size});transform-origin:left center"><div class="k" style="{kn}"></div></div>'

# =====================================================================================
# Q-R7 · Reel trend · "Ligar/desligar": modo quiz da família ativado (seg 23/11, escuro)

# =====================================================================================
# S05 · 08–14/12/2026 (grade de dezembro: carrossel ter/qui/sáb/seg, reel qua/sex/dom)
# Animações um pouco mais lentas que no S03 (Gui, rodada 14: "levemente mais lentas no Quiddo").
# =====================================================================================
END_Q = C.PACKS / 'S04' / 'quiddo' / 'carrosseis' / 'Q-C12-7.png'   # card final de CTA aprovado (S04)
SLOW = 1.35  # fator das durações de entrada

def SC(tl, a, z):
    """Cena com corte seco; começa 1 quadro antes para nunca aparecer o fundo da página entre cenas."""
    return tl.scene(max(0, a - .04), z, fin=False, fout=False)

def sat(t, anim='pop', extra=''):
    d = {'pop': .42, 'rise': .45, 'drop': .55, 'fade': .3, 'stamp': .5, 'slideL': .45, 'slideR': .45, 'grow': .9}.get(anim, .45) * SLOW
    return at(t, anim, d, extra)

CSS += """
.q5card{background:#fff;border:6px solid var(--tinta);border-radius:34px;box-shadow:0 12px 0 var(--tinta)}
.num{font-family:Fraunces,serif;font-weight:900;line-height:1}
.selo5{display:inline-block;font-family:Nunito;font-weight:900;font-size:30px;letter-spacing:.04em;text-transform:uppercase;padding:10px 22px;border-radius:12px;background:var(--tinta);color:var(--amarelo)}
.mapa{background:#BFE6D6;border:6px solid var(--tinta);border-radius:34px;box-shadow:0 12px 0 var(--tinta);
  background-image:radial-gradient(circle at 20% 30%,rgba(19,160,122,.35) 0 90px,transparent 91px),radial-gradient(circle at 75% 70%,rgba(19,160,122,.3) 0 120px,transparent 121px)}
.pin{width:64px;height:64px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);border:6px solid var(--tinta);background:var(--vermelho)}
.prato{width:300px;height:300px;border-radius:50%;background:#fff;border:7px solid var(--tinta);box-shadow:0 10px 0 var(--tinta),inset 0 0 0 26px #FFF6E6}
.telao{background:var(--tinta);border-radius:30px;padding:22px;box-shadow:0 14px 0 rgba(0,0,0,.25)}
.telao .in{background:var(--creme);border-radius:18px;overflow:hidden;position:relative}
"""

def opcoes(opts, ok=None, fs=40, h=130, cols=2, t0=None):
    out = ''
    for j, o in enumerate(opts):
        st = f'height:{h}px;font-size:{fs}px;'
        if ok is not None and j != ok: st += 'opacity:.35;filter:grayscale(.6);'
        if t0 is not None: st += sat(t0 + j * .15, 'pop')
        chk = '<span style="margin-left:auto;font-size:52px">✓</span>' if ok is not None and j == ok else ''
        out += resp(j, o, st, chk)
    return f'<div style="display:grid;grid-template-columns:{"1fr 1fr" if cols == 2 else "1fr"};gap:24px">{out}</div>'

def podio(bichos, size=170, base=True):
    """Pódio com bichos do site (1º no meio)."""
    hs = [230, 320, 170]; ordem = [1, 0, 2]
    cols = ''
    for k, i in enumerate(ordem):
        b = bichos[i]
        cols += (f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end">{av(b, size)}'
                 f'<div style="width:{size + 30}px;height:{hs[k]}px;margin-top:-6px;border:6px solid var(--tinta);border-radius:18px 18px 0 0;'
                 f'background:{["var(--laranja)", "var(--amarelo)", "var(--azul)"][k]};display:flex;justify-content:center;padding-top:18px">'
                 f'<span class="num" style="font-size:80px;color:var(--tinta)">{i + 1}</span></div></div>')
    return f'<div style="display:flex;gap:16px;align-items:flex-end;justify-content:center">{cols}</div>'
CTA_Q = {
    'escola': ('Na sala de aula, a revisão vira jogo.', 'Escreva as perguntas da matéria e a turma responde pelo celular. Ranking e pódio no telão.'),
    'familia': ('No almoço de família, a pergunta vira assunto.', 'Escreva perguntas sobre a família e cada um responde pelo celular. Pódio no telão da sala.'),
    'empresa': ('No treinamento da equipe, o conteúdo vira quiz.', 'Escreva as perguntas do treinamento e a equipe responde pelo celular. Ranking e pódio no telão.'),
    'amigos': ('No encontro dos amigos, o grupo vira pergunta.', 'Perguntas sobre o próprio grupo, no celular de cada um. Pódio no telão.'),
}

def telao(bichos):
    return (f'<div class="telao" style="width:620px"><div class="in" style="height:360px">'
            f'<div style="position:absolute;left:0;right:0;top:20px;text-align:center;font-family:Fraunces;font-weight:900;font-size:34px">E quem venceu foi…</div>'
            f'<div style="position:absolute;left:0;right:0;bottom:0;transform:scale(.62);transform-origin:bottom center">{podio(bichos, 150)}</div></div></div>'
            f'<div style="width:160px;height:40px;background:var(--tinta);margin:0 auto;border-radius:0 0 12px 12px"></div>')

# =====================================================================================
# S06 · 15–21/12/2026 (grade de dezembro: reel ter/qui/sáb/seg 19h45, carrossel qua/sex/dom 12h30)
# Continua o S05 (último dia seg 14/12 = carrossel). Animações no ritmo mais lento do S05 (SLOW).
# Sem amigo secreto (Q-R11 "não traga mais") e sem antes × depois (Q-R19 reprovado no S05).
# =====================================================================================
CSS += """
.flag{display:inline-flex;align-items:center;gap:18px;font-family:Nunito;font-weight:900;font-size:40px;letter-spacing:.04em;text-transform:uppercase;padding:14px 30px 14px 22px;border:6px solid var(--tinta);border-radius:16px;box-shadow:0 8px 0 var(--tinta)}
.flag i{display:inline-block;width:20px;height:58px;margin-right:46px;background:var(--tinta);border-radius:4px;position:relative}
.flag i::after{content:'';position:absolute;left:20px;top:0;width:44px;height:32px;background:currentColor;border:4px solid var(--tinta);border-left:0;border-radius:0 6px 6px 0}
.flag.g{background:#fff;color:var(--verde)}.flag.r{background:#fff;color:var(--vermelho)}
.lb{position:absolute;left:0;right:0;height:210px;background:#000;z-index:5}
.fase{display:flex;gap:12px}.fase b{flex:1;height:14px;border-radius:7px;background:rgba(14,42,34,.18)}.fase b.on{background:var(--tinta)}
"""

# -------------------------------------------------------------------------------------
# Q-R20 · Reel TREND green flag × red flag (ter 15/12) · O quiz da família
# -------------------------------------------------------------------------------------
FLAGS = [('Pergunta sobre a própria família.', 'Pergunta sobre a capital da Mongólia.', 'coruja.-.redondos.6'),
         ('Cada um responde no próprio celular.', 'O tio lendo as respostas em voz alta.', 'quati.bone.-.4'),
         ('Pódio no telão da sala.', '"Fui eu que fiz as perguntas, então eu ganho."', 'gato.coroa.-.6')]

def q_r20():
    T = 15.0; tl = TL(T)
    s0 = f'''<div {SC(tl, 0, 2.4)}>
      <div class="abs" style="inset:0;background:var(--tinta)"></div>
      <div class="abs" style="left:90px;top:480px;{sat(.05,'fade')}"><span class="chip" style="background:var(--amarelo)">Quiz da família</span></div>
      <div class="abs t" style="left:90px;top:600px;width:900px;font-size:120px;color:var(--creme);{sat(.25,'rise')}">Green flag × <span class="mt">red flag.</span></div>
      <div class="abs" style="left:90px;top:1000px;display:flex;gap:24px;{sat(.9,'pop')}"><span class="flag g"><i></i>green</span><span class="flag r"><i></i>red</span></div>
    </div>'''
    sc = ''
    for i, (g, r, b) in enumerate(FLAGS):
        a, z = 2.4 + i * 3.4, 2.4 + (i + 1) * 3.4
        sc += f'''<div {SC(tl, a, z)}>
          <div class="abs" style="inset:0;background:{'var(--creme)' if i % 2 == 0 else '#fff'}"></div>
          <div class="abs" style="left:90px;top:290px;{sat(a + .05,'fade')}"><span class="selo5">Rodada {i + 1} de 3</span></div>
          <div class="abs card" style="left:90px;top:400px;width:900px;padding:34px 44px;border-color:var(--verde);box-shadow:0 12px 0 var(--verde);{sat(a + .1,'rise')}">
            <span class="flag g"><i></i>green flag</span><div class="t" style="font-size:80px;margin-top:24px">{g}</div></div>
          <div class="abs card" style="left:90px;top:{880 if len(g) < 32 else 940}px;width:900px;padding:34px 44px;border-color:var(--vermelho);box-shadow:0 12px 0 var(--vermelho);{sat(a + 1.3,'rise')}">
            <span class="flag r"><i></i>red flag</span><div class="t" style="font-size:80px;margin-top:24px">{r}</div></div>
          <div class="abs" style="right:80px;top:1330px;--r:{-6 if i % 2 else 6}deg;{sat(a + 1.9,'drop')}">{av(b, 240)}</div>
        </div>'''
    e = 2.4 + 3 * 3.4
    s9 = f'''<div {SC(tl, e, T)}>
      <div class="abs" style="inset:0;background:var(--verde)"></div>
      <div class="abs" style="left:90px;top:360px;{sat(e + .05,'pop')}"><span class="flag g" style="font-size:52px"><i></i>green flag</span></div>
      <div class="abs t" style="left:90px;top:520px;width:900px;font-size:92px;color:#fff;{sat(e + .3,'rise')}">Perguntas sobre vocês, pódio no telão.</div>
      <div class="abs" style="left:90px;top:900px;{sat(e + .8,'pop')}">{logo('neg', 420)}</div>
      <div class="abs" style="left:90px;top:1090px;transform:scale(1.3);transform-origin:left top;{sat(e + 1.0,'rise')}">{cta_fim(0)}</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{sc}{s9}</section>'
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--creme)">
      <div class="abs" style="left:0;top:0;width:1080px;height:675px;background:var(--verde)"></div>
      <div class="abs" style="left:0;top:675px;width:1080px;height:675px;background:var(--vermelho)"></div>
      <div class="abs t" style="left:80px;top:70px;width:920px;font-size:84px;color:#fff">Quiz da família:</div>
      <div class="abs card" style="left:80px;top:200px;width:700px;padding:28px 36px;transform:rotate(-1.5deg)"><span class="flag g" style="font-size:30px"><i></i>green</span><div class="t" style="font-size:58px;margin-top:16px">Pergunta sobre a própria família.</div></div>
      <div class="abs card" style="left:300px;top:800px;width:700px;padding:28px 36px;transform:rotate(1.5deg)"><span class="flag r" style="font-size:30px"><i></i>red</span><div class="t" style="font-size:58px;margin-top:16px">Pergunta sobre a capital da Mongólia.</div></div>
      <div class="abs" style="left:780px;top:330px;transform:rotate(8deg)">{av('coruja.-.redondos.6', 250)}</div>
      <div class="abs" style="left:60px;top:1010px;transform:rotate(-8deg)">{av('quati.bone.-.4', 240)}</div></div>'''
    piece(id='Q-R20', fmt='reel', day=1, slot='19h45', title='Trend green flag × red flag: o quiz da família', total=T, poster=.4, kind='trend',
          music='S05/quiddo/reels/Q-R17.mp4',
          html=doc('Q-R20', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, '', 'var(--tinta)'),
          caption=('Quiz da família: green flag × red flag. 🟩🟥\n'
                   'Green: pergunta sobre a própria família, cada um no seu celular, pódio no telão.\n'
                   'Red: "fui eu que fiz as perguntas, então eu ganho".\n\n'
                   'Manda no grupo da família e marca quem é a red flag 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #familia #natal #quiz #greenflag'),
          notes='Trend "green flag × red flag" (formato de lista em alta; circulação no Brasil sem dado do DOT nesta semana). Ideia nova para o Quiddo. Bandeiras desenhadas em CSS, bichos do site. Música de banco do Q-R17 aprovado (S05), com saída suave. Motivo de envio: marcar a red flag da família.')

# -------------------------------------------------------------------------------------
# Q-R21 · Reel MEME (qui 17/12) · As 4 fases de quem disse "não vou jogar"
# -------------------------------------------------------------------------------------
FASES = [('"Não vou jogar."', 'Braço cruzado no sofá.', 'tamandua.-.escuros.3', 'var(--creme)'),
         ('"Só vou olhar."', 'Já pegou o celular.', 'tamandua.-.-.3', '#fff'),
         ('"Essa eu sei!"', 'Gritou antes de todo mundo.', 'tamandua.festa.-.3', 'var(--amarelo)'),
         ('1º lugar.', '"Mais uma rodada?"', 'tamandua.coroa.-.3', 'var(--verde)')]

def q_r21():
    T = 15.0; tl = TL(T)
    s0 = f'''<div {SC(tl, 0, 2.4)}>
      <div class="abs" style="inset:0;background:var(--laranja)"></div>
      <div class="abs t" style="left:90px;top:520px;width:900px;font-size:116px;color:var(--tinta);{sat(.1,'rise')}">As 4 fases de quem disse <span class="mtw">"não vou jogar".</span></div>
    </div>'''
    sc = ''
    for i, (fala, sub, b, bg) in enumerate(FASES):
        a, z = 2.4 + i * 2.6, 2.4 + (i + 1) * 2.6
        cor = '#fff' if bg == 'var(--verde)' else 'var(--tinta)'
        bars = ''.join(f'<b class="{"on" if j <= i else ""}" style="{"background:#fff" if j <= i and cor == "#fff" else ""}"></b>' for j in range(4))
        sc += f'''<div {SC(tl, a, z)}>
          <div class="abs" style="inset:0;background:{bg}"></div>
          <div class="abs fase" style="left:90px;right:90px;top:290px">{bars}</div>
          <div class="abs" style="left:90px;top:350px;{sat(a + .05,'fade')}"><span class="selo5">Fase {i + 1}</span></div>
          <div class="abs" style="left:0;right:0;top:500px;display:flex;justify-content:center;--r:{-4 if i % 2 else 4}deg;{sat(a + .1,'drop')}">{av(b, 500)}</div>
          <div class="abs t" style="left:90px;top:1080px;width:900px;font-size:110px;color:{cor};{sat(a + .4,'rise')}">{fala}</div>
          <div class="abs" style="left:90px;top:1240px;width:900px;font-size:56px;font-weight:900;color:{cor};opacity:.85;{sat(a + .8,'fade')}">{sub}</div>
        </div>'''
    e = 2.4 + 4 * 2.6
    s9 = f'''<div {SC(tl, e, T)}>
      <div class="abs" style="inset:0;background:var(--tinta)"></div>
      <div class="abs" style="left:0;right:0;top:300px;{sat(e + .1,'pop')}">{podio(['tamandua.coroa.-.3', 'capivara.festa.-.1', 'arara.gorro.-.4'], 160)}</div>
      <div class="abs t" style="left:90px;top:880px;width:900px;font-size:80px;color:var(--creme);text-align:center;{sat(e + .5,'rise')}">Marca quem vai dizer "não vou jogar" no Natal.</div>
      <div class="abs" style="left:0;right:0;top:1180px;text-align:center;{sat(e + 1.0,'rise')}">{cta_fim(0)}</div>
      <div class="abs url" style="left:0;right:0;top:1310px;text-align:center;color:var(--amarelo);{sat(e + 1.2,'fade')}">quiddo.com.br</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{sc}{s9}</section>'
    cells = ''.join(f'<div style="background:{bg};border:6px solid var(--tinta);border-radius:30px;box-shadow:0 10px 0 var(--tinta);height:440px;position:relative;overflow:hidden">'
                    f'<div style="position:absolute;left:20px;top:18px"><span class="selo5" style="font-size:24px">Fase {k + 1}</span></div>'
                    f'<div style="position:absolute;left:0;right:0;top:70px;display:flex;justify-content:center">{av(b, 230)}</div>'
                    f'<div class="t" style="position:absolute;left:22px;right:16px;bottom:22px;font-size:46px;color:{"#fff" if bg == "var(--verde)" else INK}">{fala}</div></div>'
                    for k, (fala, sub, b, bg) in enumerate(FASES))
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--laranja)">
      <div class="abs t" style="left:80px;top:70px;width:920px;font-size:86px">As 4 fases de quem disse <span class="mtw">"não vou jogar".</span></div>
      <div class="abs" style="left:80px;top:360px;width:920px;display:grid;grid-template-columns:1fr 1fr;gap:28px">{cells}</div></div>'''
    piece(id='Q-R21', fmt='reel', day=3, slot='19h45', title='Meme: as 4 fases de quem disse "não vou jogar"', total=T, poster=.5, kind='meme',
          music='S04/quiddo/reels/Q-R12.mp4',
          html=doc('Q-R21', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, '', 'var(--laranja)'),
          caption=('As 4 fases de quem disse "não vou jogar". 🙅\n'
                   '"Não vou jogar." "Só vou olhar." "Essa eu sei!" E, no fim, 1º lugar pedindo mais uma rodada.\n\n'
                   'Marca quem vai dizer "não vou jogar" nesse Natal e manda no grupo da família 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #familia #natal #quiz #meme'),
          notes='Meme de fases (formato "as X fases de…"), com o mesmo bicho (tamanduá) trocando de acessório a cada fase. Ideia nova: não repete tipos de jogador (Q-R17) nem tradução (Q-R18). Música de banco do Q-R12 aprovado (S04), saída suave. Motivo de envio: marcar o parente que "não vai jogar".')

# -------------------------------------------------------------------------------------
# Q-R22 · Reel MEME (sáb 19/12) · Coisas que só acontecem no quiz da família
# -------------------------------------------------------------------------------------
SO_QUIZ = [('A vó acerta a pergunta de tecnologia.', 'coruja.cartola.redondos.6'),
           ('O mais novo da mesa ganha de todo mundo.', 'mico.festa.estrela.7'),
           ('A pergunta do casamento dos pais vira debate de 20 minutos.', 'jabuti.flor.-.3'),
           ('O cachorro ganha ponto honorário.', 'caramelo.gorro.-.3')]

def q_r22():
    T = 15.0; tl = TL(T)
    s0 = f'''<div {SC(tl, 0, 2.3)}>
      <div class="abs" style="inset:0;background:var(--vermelho)"></div>
      <div class="abs t" style="left:90px;top:560px;width:900px;font-size:116px;color:#fff;{sat(.1,'rise')}">Coisas que só acontecem no quiz da <span class="mt">família.</span></div>
    </div>'''
    itens = ''
    for k, (txt, b) in enumerate(SO_QUIZ):
        t = 2.6 + k * 2.4
        itens += (f'<div style="display:flex;align-items:center;gap:24px;padding:20px 0;border-bottom:5px dashed rgba(14,42,34,.22);{sat(t,"rise")}">'
                  f'<span class="num" style="font-size:84px;width:64px;flex:none">{k + 1}</span><span class="t" style="flex:1;font-size:{70 if len(txt) < 44 else 60}px;line-height:1.02">{txt}</span>'
                  f'<span style="flex:none;--r:{(-1) ** k * 6}deg;{sat(t + .3,"pop")}">{av(b, 180)}</span></div>')
    s1 = f'''<div {SC(tl, 2.3, 12.4)}>
      <div class="abs" style="inset:0;background:var(--vermelho)"></div>
      <div class="abs nota" style="left:70px;top:260px;width:940px;height:1300px;transform:rotate(-1deg);padding:50px 50px">
        <div class="t" style="font-size:72px;margin-bottom:20px">Só no quiz da família:</div>{itens}</div>
    </div>'''
    e = 12.4
    s9 = f'''<div {SC(tl, e, T)}>
      <div class="abs" style="inset:0;background:var(--tinta)"></div>
      <div class="abs t" style="left:90px;top:420px;width:900px;font-size:88px;color:var(--creme);{sat(e + .05,'rise')}">Qual desses acontece na sua?</div>
      <div class="abs" style="left:90px;top:740px;{sat(e + .4,'pop')}">{logo('neg', 420)}</div>
      <div class="abs" style="left:90px;top:940px;transform:scale(1.3);transform-origin:left top;{sat(e + .7,'rise')}">{cta_fim(0)}</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{s1}{s9}</section>'
    lista = ''.join(f'<div style="display:flex;gap:20px;align-items:center;padding:14px 0;border-bottom:5px dashed rgba(14,42,34,.22)"><span class="num" style="font-size:56px;width:44px">{k + 1}</span><span class="t" style="font-size:46px;line-height:1.02">{t}</span></div>' for k, (t, b) in enumerate(SO_QUIZ))
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--vermelho)">
      <div class="abs t" style="left:80px;top:70px;width:920px;font-size:84px;color:#fff">Coisas que só acontecem no quiz da <span class="mt">família.</span></div>
      <div class="abs nota" style="left:80px;top:400px;width:920px;padding:30px 40px;transform:rotate(-1deg)">{lista}</div>
      <div class="abs" style="left:800px;top:1080px;transform:rotate(8deg)">{av('caramelo.gorro.-.3', 230)}</div></div>'''
    piece(id='Q-R22', fmt='reel', day=5, slot='19h45', title='Meme: coisas que só acontecem no quiz da família', total=T, poster=.7, kind='meme',
          music='S05/quiddo/reels/Q-R18.mp4',
          html=doc('Q-R22', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, '', 'var(--vermelho)'),
          caption=('Coisas que só acontecem no quiz da família: 📝\n'
                   'A vó acerta a pergunta de tecnologia, o mais novo ganha de todo mundo e o cachorro leva ponto honorário.\n\n'
                   'Qual desses acontece na sua? Manda no grupo da família 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #familia #natal #quiz #meme'),
          notes='Meme de lista ("coisas que só acontecem…"), no bloco de notas amarelo da marca com bichos do site, sobre vermelho (o azul ficava colado no céu do Q-C17 na grade). Itens novos, sem repetir tia, vô, revanche ou desculpas das últimas 4 semanas. Música de banco do Q-R18 aprovado (S05), saída suave. Motivo de envio: identificação da família.')

# -------------------------------------------------------------------------------------
# Q-R23 · Reel TREND "trailer de filme" (seg 21/12) · O quiz da ceia
# -------------------------------------------------------------------------------------
def q_r23():
    T = 15.0; tl = TL(T)
    linhas = [('Neste Natal…', 0.0, 2.0), ('uma família.', 2.0, 3.8), ('12 perguntas.', 3.8, 5.6), ('Um único pódio.', 5.6, 7.4)]
    sc = ''
    for txt, a, z in linhas:
        sc += f'''<div {SC(tl, a, z)}>
          <div class="abs" style="inset:0;background:#06140F"></div>
          <div class="abs t" style="left:90px;right:90px;top:820px;text-align:center;font-size:104px;color:var(--creme);{sat(a + .15,'fade')}">{txt}</div>
        </div>'''
    bich = ['onca.-.escuros.2', 'capivara.gorro.-.1', 'preguica.festa.-.2', 'boto.gorro.-.3']
    s5 = f'''<div {SC(tl, 7.4, 9.6)}>
      <div class="abs" style="inset:0;background:#06140F"></div>
      <div class="abs" style="left:90px;right:90px;top:640px;display:grid;grid-template-columns:1fr 1fr;gap:30px">{''.join(f'<div style="display:flex;justify-content:center;--r:{(-1) ** k * 6}deg;{sat(7.45 + k * .35,"pop")}">{av(b, 300)}</div>' for k, b in enumerate(bich))}</div>
      <div class="abs t" style="left:90px;right:90px;top:1400px;text-align:center;font-size:70px;color:var(--amarelo);{sat(8.6,'fade')}">Ninguém vai sair igual.</div>
    </div>'''
    s6 = f'''<div {SC(tl, 9.6, 12.0)}>
      <div class="abs" style="inset:0;background:#06140F"></div>
      <div class="abs" style="left:0;right:0;top:700px;text-align:center;{sat(9.7,'fade')}"><span class="selo5" style="font-size:34px">Em breve na sua sala</span></div>
      <div class="abs t" style="left:60px;right:60px;top:800px;text-align:center;font-size:150px;color:var(--amarelo);letter-spacing:.02em;{sat(9.9,'stamp')}">O QUIZ DA CEIA</div>
      <div class="abs" style="left:0;right:0;top:1110px;text-align:center;font-size:48px;font-weight:900;color:var(--creme);{sat(10.6,'fade')}">24 de dezembro · no telão</div>
    </div>'''
    s9 = f'''<div {SC(tl, 12.0, T)}>
      <div class="abs" style="inset:0;background:var(--tinta)"></div>
      <div class="abs" style="left:240px;top:600px;{sat(12.05,'pop')}">{logo('neg', 600)}</div>
      <div class="abs t" style="left:90px;right:90px;top:880px;text-align:center;font-size:62px;color:var(--creme);{sat(12.4,'rise')}">Faltam 3 dias. Dá tempo de escrever as perguntas.</div>
      <div class="abs" style="left:0;right:0;top:1130px;text-align:center;{sat(12.9,'rise')}">{cta_fim(0)}</div>
      <div class="abs url" style="left:0;right:0;top:1260px;text-align:center;color:var(--amarelo);{sat(13.1,'fade')}">quiddo.com.br</div>
    </div>'''
    lb = '<div class="lb" style="top:0"></div><div class="lb" style="bottom:0"></div>'
    body = f'<section class="page" style="width:1080px;height:1920px">{"".join([sc, s5, s6])}{s9}{lb}</section>'
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:#06140F">
      <div class="lb" style="top:0;height:150px"></div><div class="lb" style="bottom:0;height:150px"></div>
      <div class="abs" style="left:0;right:0;top:220px;text-align:center"><span class="selo5" style="font-size:30px">Em breve na sua sala</span></div>
      <div class="abs t" style="left:60px;right:60px;top:320px;text-align:center;font-size:130px;color:var(--amarelo)">O QUIZ DA CEIA</div>
      <div class="abs" style="left:70px;right:70px;top:640px;display:flex;justify-content:space-between">{''.join(f'<div style="transform:rotate({(-1) ** k * 6}deg)">{av(b, 210)}</div>' for k, b in enumerate(bich))}</div>
      <div class="abs" style="left:0;right:0;top:960px;text-align:center;font-size:44px;font-weight:900;color:var(--creme)">24 de dezembro · no telão</div></div>'''
    piece(id='Q-R23', fmt='reel', day=7, slot='19h45', title='Trend trailer de filme: o quiz da ceia', total=T, poster=.7, kind='trend',
          music='S04/quiddo/reels/Q-R13.mp4',
          html=doc('Q-R23', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, '', '#06140F'),
          caption=('Neste Natal… uma família. 12 perguntas. Um único pódio. 🎬\n'
                   'O quiz da ceia, 24 de dezembro, no telão da sua sala. Faltam 3 dias: dá tempo de escrever as perguntas.\n\n'
                   'Manda no grupo da família e escala o elenco 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #natal #ceiadenatal #familia #quiz'),
          notes='Trend "trailer de filme" (só a estrutura: frases curtas em tela escura e título no fim; sem filme, pessoa ou marca). Sai seg 21/12, 3 dias antes da ceia. Música de banco do Q-R13 aprovado (S04), saída suave. Motivo de envio: chamar a família pro quiz da ceia.')

# -------------------------------------------------------------------------------------
# Q-C17 · Carrossel (qua 16/12) · Quiz do verão: 5 perguntas (o verão começa em 21/12)
# -------------------------------------------------------------------------------------
VERAO = [('Em que dia começa o verão de 2026 no Brasil?', ['20/12', '21/12', '22/12', '1º/01'], 1),
         ('Por que é verão aqui e inverno na Europa ao mesmo tempo?', ['A Terra fica mais perto do Sol', 'A inclinação do eixo da Terra', 'O Brasil fica mais perto do Sol', 'Por causa do mar'], 1),
         ('No começo do verão, o dia aqui é…', ['O mais curto do ano', 'O mais longo do ano', 'Igual à noite', 'Igual ao do inverno'], 1),
         ('No sol forte, qual camiseta esquenta menos?', ['Preta', 'Azul-marinho', 'Branca', 'Vermelha'], 2),
         ('No protetor solar, FPS quer dizer…', ['Fator de proteção solar', 'Filtro para sol', 'Força do protetor', 'Fórmula para sol'], 0)]

def q_c17():
    sol = '<div style="width:300px;height:300px;border-radius:50%;background:var(--amarelo);border:7px solid var(--tinta);box-shadow:0 12px 0 var(--tinta)"></div>'
    pages = [page(f'''
      <div class="abs" style="inset:0;background:var(--ceu)"></div>
      <div class="abs" style="left:700px;top:70px">{sol}</div>
      <div class="abs" style="left:80px;top:80px"><span class="chip" style="background:var(--amarelo)">Quiz do verão</span></div>
      <div class="abs t" style="left:80px;top:200px;width:640px;font-size:104px">5 perguntas pra estreia da <span class="mtw">estação.</span></div>
      <div class="abs" style="left:80px;top:760px;transform:rotate(-6deg)">{av('capivara.palha.-.1', 300)}</div>
      <div class="abs" style="left:420px;top:820px;transform:rotate(4deg)">{av('jacare.laranja.escuros.5', 260)}</div>
      <div class="abs" style="left:720px;top:800px;transform:rotate(-3deg)">{av('tucano.palha.-.5', 250)}</div>
      <div class="abs" style="left:80px;top:1150px;font-size:40px;font-weight:900">Pra jogar na praia, na piscina ou no carro. Gabarito no fim.</div>''')]
    bich = ['capivara.palha.-.1', 'tucano.palha.-.5', 'jacare.laranja.escuros.5', 'arara.palha.escuros.4', 'boto.-.-.1']
    for i, (q, opts, ok) in enumerate(VERAO):
        dark = i % 2 == 1
        pages.append(page(f'''
          <div class="abs" style="inset:0;background:{'var(--mata)' if dark else 'var(--creme)'}"></div>
          <div class="abs" style="left:80px;top:70px"><span class="chip" style="background:var(--amarelo)">Verão · {i + 1} de 5</span></div>
          <div class="abs" style="right:80px;top:40px;transform:rotate({-7 if dark else 7}deg)">{av(bich[i], 200)}</div>
          <div class="abs t" style="left:80px;top:260px;width:920px;font-size:{80 if len(q) < 40 else 68}px;color:{'var(--creme)' if dark else 'var(--tinta)'}">{q}</div>
          <div class="abs" style="left:80px;top:{(600 if len(q) < 40 else 640) if max(len(o) for o in opts) < 20 else 540}px;width:920px">{opcoes(opts, fs=40 if max(len(o) for o in opts) > 16 else 44, h=150 if max(len(o) for o in opts) < 20 else 120, cols=2 if max(len(o) for o in opts) < 20 else 1)}</div>
          <div class="abs" style="left:80px;top:1220px;font-size:36px;font-weight:900;color:{'var(--amarelo)' if dark else 'var(--txt2)'}">Gabarito no último card →</div>'''))
    gab = ''.join(f'<div style="display:flex;justify-content:space-between;align-items:center;gap:30px;padding:18px 0;border-bottom:5px dashed rgba(14,42,34,.25)">'
                  f'<span style="font-size:32px;font-weight:900;flex:1">{i + 1}. {q}</span><span class="t" style="font-size:42px;color:var(--mata);text-align:right;width:330px">{o[k]}</span></div>' for i, (q, o, k) in enumerate(VERAO))
    pages.append(page(f'''
      <div class="abs" style="inset:0;background:var(--amarelo)"></div>
      <div class="abs q5card" style="left:70px;top:70px;width:940px;height:1200px;padding:46px 52px">
        <div class="t" style="font-size:88px">Gabarito</div>
        <div style="margin-top:20px">{gab}</div>
        <div style="margin-top:34px;font-size:36px;font-weight:900">O verão de 2026 começa seg 21/12, às 17h50 (Brasília). Quem acertou as 5 escolhe a música da praia.</div>
      </div>'''))
    pages.append(C.endcard(END_Q))
    piece(id='Q-C17', fmt='carrossel', day=2, slot='12h30', title='Quiz do verão: 5 perguntas pra estreia da estação', kind='engajamento', w=1080, h=1350,
          html=doc('Q-C17', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('O verão começa segunda, 21/12. Bora estrear com um quiz? ☀️\n'
                   '5 perguntas pra jogar na praia, na piscina ou no carro. Gabarito no último card.\n\n'
                   'Manda no grupo da viagem e vê quem acerta as 5 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #verao #ferias #quiz #familia'),
          notes='Tema novo (início do verão). Conferido: solstício de dezembro de 2026 em 21/12, 20h50 UTC (17h50 em Brasília); as estações vêm da inclinação do eixo da Terra, não da distância ao Sol; no solstício de verão o dia é o mais longo do ano no hemisfério sul; roupa clara absorve menos calor; FPS = fator de proteção solar. Sol desenhado, bichos do site. Card final = CTA aprovado do S04. Motivo de envio: grupo da viagem.')

# -------------------------------------------------------------------------------------
# Q-C18 · Carrossel (sex 18/12) · "Feliz Natal" em 5 línguas: qual é qual?
# -------------------------------------------------------------------------------------
LINGUAS = [('Frohe Weihnachten', ['Alemão', 'Holandês', 'Sueco', 'Dinamarquês'], 0),
           ('Buon Natale', ['Espanhol', 'Italiano', 'Romeno', 'Português'], 1),
           ('Joyeux Noël', ['Catalão', 'Italiano', 'Francês', 'Romeno'], 2),
           ('God Jul', ['Alemão', 'Inglês', 'Holandês', 'Sueco'], 3),
           ('Mele Kalikimaka', ['Havaiano', 'Japonês', 'Maori', 'Filipino'], 0)]

def q_c18():
    pages = [page(f'''
      <div class="abs" style="inset:0;background:var(--creme)"></div>
      <div class="abs" style="left:80px;top:80px"><span class="chip" style="background:var(--vermelho);color:#fff">Quiz de Natal</span></div>
      <div class="abs t" style="left:80px;top:200px;width:920px;font-size:110px;color:var(--tinta)">"Feliz Natal" em 5 línguas. <span class="mt">Qual é qual?</span></div>
      <div class="abs card" style="left:120px;top:700px;width:560px;padding:26px 34px;transform:rotate(-4deg)"><div class="t" style="font-size:58px">Joyeux Noël</div></div>
      <div class="abs card" style="left:300px;top:860px;width:600px;padding:26px 34px;transform:rotate(3deg)"><div class="t" style="font-size:58px">Mele Kalikimaka</div></div>
      <div class="abs" style="left:760px;top:640px;transform:rotate(8deg)">{av('papagaio.gorro.-.4', 250)}</div>
      <div class="abs" style="left:80px;top:1150px;font-size:42px;font-weight:900;color:var(--tinta)">Responde de cabeça. Gabarito no fim.</div>''')]
    bich = ['papagaio.gorro.-.4', 'gato.gorro.redondos.6', 'loboguara.gorro.-.2', 'bemtevi.gorro.-.5', 'tatu.gorro.-.3']
    for i, (fr, opts, ok) in enumerate(LINGUAS):
        light = i % 2 == 0
        pages.append(page(f'''
          <div class="abs" style="inset:0;background:{'var(--creme)' if light else 'var(--mata)'}"></div>
          <div class="abs" style="left:80px;top:70px"><span class="chip">Língua {i + 1} de 5</span></div>
          <div class="abs" style="left:80px;top:200px;font-size:44px;font-weight:900;color:{'var(--txt2)' if light else 'var(--creme)'}">Em que língua é…</div>
          <div class="abs card" style="left:80px;top:280px;width:920px;padding:44px 50px;transform:rotate({-1 if light else 1}deg)"><div class="t" style="font-size:{104 if len(fr) < 14 else 86}px">"{fr}"</div></div>
          <div class="abs" style="left:80px;top:600px;width:920px">{opcoes(opts, fs=46, h=150)}</div>
          <div class="abs" style="right:90px;top:930px;transform:rotate({7 if light else -7}deg)">{av(bich[i], 220)}</div>
          <div class="abs" style="left:80px;top:1160px;font-size:38px;font-weight:900;color:{'var(--tinta)' if light else 'var(--amarelo)'}">Gabarito no último card →</div>'''))
    gab = ''.join(f'<div style="display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:5px dashed rgba(14,42,34,.25)">'
                  f'<span class="t" style="font-size:52px">{f}</span><span style="font-size:44px;font-weight:900;color:var(--vermelho)">{o[k]}</span></div>' for f, o, k in LINGUAS)
    pages.append(page(f'''
      <div class="abs" style="inset:0;background:var(--amarelo)"></div>
      <div class="abs q5card" style="left:70px;top:80px;width:940px;height:1180px;padding:50px 56px">
        <div class="t" style="font-size:92px">Gabarito</div>
        <div style="margin-top:24px">{gab}</div>
        <div style="margin-top:40px;font-size:38px;font-weight:900">Bônus: "God Jul" também é "Feliz Natal" em norueguês. Manda no grupo da família e vê quem acerta as 5.</div>
      </div>'''))
    pages.append(C.endcard(END_Q))
    piece(id='Q-C18', fmt='carrossel', day=4, slot='12h30', title='Quiz de Natal: "Feliz Natal" em 5 línguas, qual é qual?', kind='engajamento', w=1080, h=1350,
          html=doc('Q-C18', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('"Feliz Natal" em 5 línguas: qual é qual? 🎄🌍\n'
                   'Frohe Weihnachten, Buon Natale, Joyeux Noël, God Jul e Mele Kalikimaka. Gabarito no último card.\n\n'
                   'Manda no grupo da família e vê quem acerta as 5 sem pesquisar 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #natal #feliznatal #quiz #familia'),
          notes='Tema novo (Natal pelo mundo). Conferido: Frohe Weihnachten (alemão), Buon Natale (italiano), Joyeux Noël (francês), God Jul (sueco, também norueguês, por isso o norueguês ficou fora das opções e entrou como bônus), Mele Kalikimaka (havaiano). Card final = CTA aprovado do S04. Motivo de envio: desafio no grupo da família.')

# -------------------------------------------------------------------------------------
# Q-C19 · Carrossel (dom 20/12) · 5 brincadeiras pra noite do dia 24 (enquanto a ceia não sai)
# -------------------------------------------------------------------------------------
BRINC = [('Mímica de Natal', 'Só vale coisa de Natal: montar a árvore, embrulhar presente, abrir o panetone.', 'mico.gorro.estrela.7', 'var(--laranja)'),
         ('Quem sou eu?', 'Um papel na testa com o nome de um parente. Só vale pergunta de sim ou não.', 'coruja.gorro.redondos.6', 'var(--azul)'),
         ('Adedonha da ceia', 'Sorteia a letra. Categorias: comida da ceia, presente, parente e lugar de viagem.', 'quati.gorro.-.4', 'var(--verde)'),
         ('Telefone sem fio', 'A frase começa com a vó e chega no primo. Ninguém sabe como.', 'preguica.gorro.-.2', 'var(--vermelho)'),
         ('O quiz da família', 'Perguntas sobre vocês, cada um responde no próprio celular e o pódio sai no telão da sala.', 'onca.coroa.escuros.2', 'var(--amarelo)')]

def q_c19():
    pages = [page(f'''
      <div class="abs" style="inset:0;background:var(--mata)"></div>
      <div class="abs" style="left:80px;top:80px"><span class="chip" style="background:var(--amarelo)">Noite do dia 24</span></div>
      <div class="abs t" style="left:80px;top:200px;width:920px;font-size:104px;color:var(--creme)">5 brincadeiras enquanto a ceia <span class="mt">não sai.</span></div>
      <div class="abs" style="left:0;right:0;top:700px">{podio(['onca.coroa.escuros.2', 'mico.gorro.estrela.7', 'quati.gorro.-.4'], 170)}</div>
      <div class="abs" style="left:80px;top:1170px;font-size:40px;font-weight:900;color:var(--creme)">Salva pra noite de 24. Arrasta →</div>''', cls='esc')]
    for i, (t, sub, b, cor) in enumerate(BRINC):
        last = i == 4
        pages.append(page(f'''
          <div class="abs" style="inset:0;background:{cor}"></div>
          <div class="abs q5card" style="left:70px;top:90px;width:940px;height:1150px;transform:rotate({(-1) ** i}deg)">
            <div class="abs num" style="left:50px;top:40px;font-size:260px;color:{cor};-webkit-text-stroke:6px {INK}">{i + 1}</div>
            <div class="abs" style="right:50px;top:60px;transform:rotate({(-1) ** i * 6}deg)">{av(b, 280)}</div>
            <div class="abs t" style="left:50px;top:400px;width:840px;font-size:96px">{t}</div>
            <div class="abs" style="left:50px;top:{560 if len(t) < 17 else 660}px;width:840px;font-size:46px;font-weight:800;line-height:1.35;color:var(--txt2)">{sub}</div>
            {f'<div class="abs" style="left:50px;top:980px">{cta_fim(0)}</div>' if last else '<div class="abs" style="left:50px;top:1020px;font-size:36px;font-weight:900;color:var(--txt2)">Próxima →</div>'}
          </div>'''))
    pages.append(C.endcard(END_Q))
    piece(id='Q-C19', fmt='carrossel', day=6, slot='12h30', title='5 brincadeiras pra noite do dia 24 (enquanto a ceia não sai)', kind='utilidade', w=1080, h=1350,
          html=doc('Q-C19', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('5 brincadeiras pra noite do dia 24, enquanto a ceia não sai. 🎄\n'
                   'Mímica de Natal, quem sou eu, adedonha da ceia, telefone sem fio e o quiz da família no telão.\n\n'
                   'Salva e manda pra quem vai organizar a noite de 24 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #natal #ceiadenatal #brincadeiras #familia'),
          notes='Utilidade de Natal (lista de brincadeiras), com o Quiddo como a 5ª, sem amigo secreto (Q-R11 "não traga mais"). Cada card numa cor da marca, bichos de gorro. Card final = CTA aprovado do S04. Motivo de envio: mandar pra quem organiza a noite.')

# -------------------------------------------------------------------------------------
# Stories (1 sequência de 3 quadros por dia, 12h, sem adesivo): Quiz de férias (layout aprovado no S05)
# -------------------------------------------------------------------------------------
QS6 = [
    (1, 'Natal', 'Em que país começou a tradição da árvore de Natal?', ['Alemanha', 'Itália', 'Portugal', 'Estados Unidos'], 0, 'A árvore enfeitada em casa é um costume que se espalhou a partir da Alemanha.', 'tucano.gorro.-.5', 'familia'),
    (2, 'Ciências', 'Qual é o planeta mais perto do Sol?', ['Vênus', 'Terra', 'Mercúrio', 'Marte'], 2, 'Mercúrio é o mais próximo do Sol. O mais quente, curiosamente, é Vênus.', 'coruja.palha.redondos.6', 'escola'),
    (3, 'Bichos', 'Qual destes mamíferos bota ovos?', ['Morcego', 'Ornitorrinco', 'Golfinho', 'Canguru'], 1, 'O ornitorrinco é um mamífero que bota ovos e amamenta os filhotes.', 'peixeboi.palha.-.1', 'amigos'),
    (4, 'Geografia', 'Qual é a capital do Canadá?', ['Toronto', 'Vancouver', 'Montreal', 'Ottawa'], 3, 'A capital é Ottawa. Toronto é a maior cidade do país.', 'loboguara.gorro.-.2', 'empresa'),
    (5, 'Português', 'Qual é o plural de "cidadão"?', ['Cidadões', 'Cidadãos', 'Cidadães', 'Cidadãoes'], 1, 'Cidadãos. Diferente de "pão" (pães) e "limão" (limões): cada um tem o seu.', 'gato.cartola.redondos.6', 'escola'),
    (6, 'Bichos', 'Quantos corações tem um polvo?', ['1', '2', '3', '8'], 2, 'O polvo tem 3 corações: dois bombeiam sangue pelas brânquias e um pelo resto do corpo.', 'boto.palha.-.3', 'familia'),
    (7, 'Música', 'Quantas cordas tem um violão comum?', ['4', '5', '6', '7'], 2, 'O violão comum tem 6 cordas. O de 7 cordas é muito usado no choro e no samba.', 'sapo.fone.escuros.4', 'amigos'),
]

def q_stories():
    for n, (d, mat, q, opts, ok, expl, b, pub) in enumerate(QS6):
        sid = f'Q-S{35 + n}'
        rot = -1.2 if n % 2 else 1.2
        f1 = f'''<section class="page" style="width:1080px;height:1920px;background:var(--amarelo)">
          <div class="abs carta" style="left:70px;top:290px;width:940px;height:1180px;transform:rotate({rot}deg)">
            <div class="abs" style="left:50px;top:50px"><span class="chip" style="background:var(--azul);color:#fff;border-color:var(--tinta)">Quiz de férias · {mat}</span></div>
            <div class="abs" style="right:40px;top:-70px;transform:rotate(8deg)">{av(b, 210)}</div>
            <div class="abs t" style="left:50px;top:200px;width:840px;font-size:{84 if len(q) < 40 else 74}px">{q}</div>
            <div class="abs" style="left:50px;top:600px;width:840px">{opcoes(opts, fs=42, h=140)}</div>
            <div class="abs" style="left:50px;top:1010px;width:840px;font-size:40px;font-weight:900">Responde de cabeça. A resposta está no próximo story →</div>
          </div>
          <div class="abs" style="left:80px;top:1520px">{logo('cor', 190)}</div></section>'''
        f2 = f'''<section class="page" style="width:1080px;height:1920px;background:var(--amarelo)">
          <div class="abs carta" style="left:70px;top:290px;width:940px;height:1120px;transform:rotate({-rot}deg)">
            <div class="abs" style="left:50px;top:50px"><span class="chip" style="background:var(--azul);color:#fff;border-color:var(--tinta)">Quiz de férias · {mat}</span></div>
            <div class="abs" style="left:50px;top:180px;width:840px;font-size:38px;font-weight:800;color:var(--txt2)">{q}</div>
            <div class="abs" style="left:50px;top:330px;width:840px">{resp(ok, opts[ok], 'height:160px;font-size:56px', '<span style="margin-left:auto;font-size:60px">✓</span>')}</div>
            <div class="abs" style="left:50px;top:580px;width:840px;font-size:44px;font-weight:800;line-height:1.35">{expl}</div>
            <div class="abs" style="right:50px;top:900px;transform:rotate(-6deg)">{av(b, 190)}</div>
          </div>
          <div class="abs t" style="left:80px;top:1470px;width:920px;font-size:56px">Acertou? Manda pra quem ia errar.</div></section>'''
        h, sub = CTA_Q[pub]
        f3 = f'''<section class="page" style="width:1080px;height:1920px;background:var(--mata);color:var(--creme)">
          <div class="abs" style="left:80px;top:300px">{logo('neg', 260)}</div>
          <div class="abs t" style="left:80px;top:420px;width:920px;font-size:92px">{h}</div>
          <div class="abs" style="left:80px;top:760px;width:900px;font-size:44px;font-weight:700;line-height:1.35">{sub}</div>
          <div class="abs" style="left:230px;top:980px">{telao(['tucano.festa.-.5', 'onca.coroa.escuros.2', 'capivara.-.-.1'])}</div>
          <div class="abs" style="left:80px;top:1440px;width:920px;height:140px;border-radius:30px;background:var(--amarelo);color:var(--tinta);display:flex;align-items:center;justify-content:center;font-family:Fraunces;font-weight:900;font-size:60px">Faça o seu. Teste grátis. →</div>
          <div class="abs url" style="left:0;right:0;top:1620px;text-align:center">quiddo.com.br</div></section>'''
        piece(id=sid, fmt='story', day=d, slot='12h', title=f'Quiz de férias ({mat}): {q} · sequência de 3', w=1080, h=1920, frames=3,
              html=doc(sid, FONTS, CSS, f1 + f2 + f3, 1080, 1920), caption='(story, sem legenda; postar os 3 quadros em sequência, no mesmo horário)', sticker='', kind='story',
              notes=f'Sequência de 3 sem adesivo (layout aprovado no S05), agora como "Quiz de férias" (chip azul): pergunta → resposta → CTA ({pub}). Fato conferido. Motivo de envio: "manda pra quem ia errar". Sem "até 10 pessoas".')

def build():
    q_r20(); q_c17(); q_r21(); q_c18(); q_r22(); q_c19(); q_r23(); q_stories()

build()

"""Quiddo · Pack Semanal 07. Fraunces 900 + Nunito; creme/tinta/mata; contorno grosso e sombra dura.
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

# =====================================================================================
# S07 · 22–29/12/2026 (grade de dezembro: carrossel ter/qui/sáb/seg 12h30, reel qua/sex/dom/ter 19h45)
# Continua o S06 (último dia seg 21/12 = reel). Ritmo lento do S05 (SLOW).
# Sem amigo secreto (Q-R11 "não traga mais") e sem antes × depois (Q-R19 reprovado no S05).
# Capas em ordem: C20 creme · R24 tinta · C21 amarelo · R25 mata · C22 céu · R26 tinta · C23 creme · R27 noite.
# =====================================================================================
CSS += """
.conf{position:absolute;width:22px;height:22px;border:4px solid var(--tinta);border-radius:6px}
.fogo{position:absolute;border-radius:50%;background:repeating-conic-gradient(var(--amarelo) 0 8deg,transparent 8deg 30deg);-webkit-mask:radial-gradient(circle,transparent 0 22%,#000 23%);mask:radial-gradient(circle,transparent 0 22%,#000 23%)}
.tier{display:flex;align-items:stretch;border:6px solid var(--tinta);border-radius:22px;overflow:hidden;background:#fff;box-shadow:0 10px 0 var(--tinta)}
.tier .l{width:150px;flex:none;display:flex;align-items:center;justify-content:center;font-family:Fraunces;font-weight:900;font-size:96px;color:var(--tinta);border-right:6px solid var(--tinta)}
.tier .x{flex:1;padding:22px 28px;color:var(--tinta)}
.chk{display:flex;gap:26px;align-items:flex-start}
.chk .bx{flex:none;width:78px;height:78px;border:7px solid var(--creme);border-radius:16px;position:relative;margin-top:6px}
.chk .ok{position:absolute;left:8px;top:-18px;font-size:84px;line-height:1;color:var(--amarelo);font-weight:900}
.cal{background:#fff;border:6px solid var(--tinta);border-radius:30px;box-shadow:0 12px 0 var(--tinta);overflow:hidden}
.cal .top{background:var(--vermelho);height:120px;border-bottom:6px solid var(--tinta);display:flex;align-items:center;justify-content:center;gap:120px}
.cal .top i{width:30px;height:30px;border-radius:50%;background:var(--creme);border:5px solid var(--tinta)}
"""

def confete(seed=0, n=18, area=(0, 0, 1080, 1350)):
    cores = ['var(--amarelo)', 'var(--laranja)', 'var(--verde)', 'var(--azul)', 'var(--vermelho)', '#fff']
    x0, y0, w, h = area; out = ''
    for i in range(n):
        k = (i * 37 + seed * 11) % 97
        x = x0 + (k * 53 + i * 131) % w; y = y0 + (k * 29 + i * 71) % h
        out += f'<div class="conf" style="left:{x}px;top:{y}px;background:{cores[(i + seed) % 6]};transform:rotate({(k * 17) % 90}deg)"></div>'
    return out

# -------------------------------------------------------------------------------------
# Q-C20 · Carrossel (ter 22/12) · 8 perguntas sobre a família pro quiz da ceia (pra preencher)
# -------------------------------------------------------------------------------------
PERG_FAM = ['Quem é a pessoa mais velha da família?',
            'Em que cidade a vó (ou o vô) nasceu?',
            'Qual foi a primeira viagem que a família fez junta?',
            'Qual prato não pode faltar na ceia?',
            'Quem sempre chega por último?',
            'Qual foi o primeiro carro da família?',
            'Quem foi o primeiro neto?',
            'Que música toca em toda festa da família?']

def q_c20():
    pages = [page(f'''
      <div class="abs" style="inset:0;background:var(--creme)"></div>
      <div class="abs" style="left:80px;top:80px"><span class="chip" style="background:var(--vermelho);color:#fff">Pra usar na ceia</span></div>
      <div class="abs t" style="left:80px;top:200px;width:920px;font-size:104px">8 perguntas sobre a família pro <span class="mt">quiz da ceia.</span></div>
      <div class="abs caderno" style="left:150px;top:700px;width:640px;height:420px;transform:rotate(-2deg);padding:40px 40px 0 150px">
        <div style="font-size:40px;font-weight:900;line-height:73px">1. Quem é a pessoa mais velha da família?</div>
        <div style="font-size:40px;font-weight:700;line-height:73px;color:var(--txt2)">Resposta: ____________</div></div>
      <div class="abs" style="left:760px;top:760px;transform:rotate(8deg)">{av('coruja.gorro.redondos.6', 250)}</div>
      <div class="abs" style="left:80px;top:1190px;font-size:40px;font-weight:900">Salva, preenche e joga no dia 24 →</div>''')]
    for k in range(4):
        dark = k % 2 == 1
        par = PERG_FAM[k * 2:k * 2 + 2]
        cards = ''.join(f'''<div class="caderno" style="height:430px;padding:36px 40px 0 150px;margin-bottom:46px;transform:rotate({(-1) ** (k + j)}deg)">
            <div class="num" style="position:absolute;left:30px;top:34px;font-size:80px;color:var(--vermelho)">{k * 2 + j + 1}</div>
            <div class="t" style="font-size:{60 if len(q) < 42 else 54}px;line-height:1.08">{q}</div>
            <div style="position:absolute;left:150px;bottom:44px;font-size:40px;font-weight:800;color:var(--txt2)">Resposta: _______________</div></div>''' for j, q in enumerate(par))
        b = ['quati.gorro.-.4', 'jabuti.gorro.-.3', 'tucano.gorro.-.5', 'capivara.gorro.-.1'][k]
        pages.append(page(f'''
          <div class="abs" style="inset:0;background:{'var(--mata)' if dark else 'var(--creme)'}"></div>
          <div class="abs" style="left:80px;top:70px"><span class="chip" style="background:var(--amarelo)">Perguntas {k * 2 + 1} e {k * 2 + 2} de 8</span></div>
          <div class="abs" style="right:70px;top:30px;transform:rotate({-7 if dark else 7}deg)">{av(b, 170)}</div>
          <div class="abs" style="left:80px;top:230px;width:920px;position:absolute">{cards}</div>'''))
    pages.append(page(f'''
      <div class="abs" style="inset:0;background:var(--amarelo)"></div>
      <div class="abs q5card" style="left:70px;top:80px;width:940px;height:1180px;padding:50px 56px">
        <div class="t" style="font-size:86px">No dia 24, vira jogo.</div>
        <div style="margin-top:36px;font-size:46px;font-weight:800;line-height:1.4">Escreve as 8 perguntas no Quiddo. Cada um responde no próprio celular e o pódio sai no telão da sala.</div>
        <div style="margin-top:40px">{podio(['coruja.gorro.redondos.6', 'quati.gorro.-.4', 'capivara.gorro.-.1'], 150)}</div>
        <div style="position:absolute;left:56px;bottom:60px">{cta_fim(0)}</div>
      </div>'''))
    pages.append(C.endcard(END_Q))
    piece(id='Q-C20', fmt='carrossel', day=1, slot='12h30', title='8 perguntas sobre a família pro quiz da ceia (pra preencher)', kind='utilidade', w=1080, h=1350,
          html=doc('Q-C20', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('8 perguntas sobre a família pro quiz da ceia. 📝🎄\n'
                   'Quem é a mais velha, onde a vó nasceu, qual foi a primeira viagem juntos… Salva, preenche e joga no dia 24.\n\n'
                   'Manda pra quem vai organizar a ceia 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #natal #ceiadenatal #familia #quiz'),
          notes='Utilidade (lista pra preencher), 2 dias antes da ceia. Perguntas novas: não repete casamento dos pais, tia, vô, revanche nem cachorro (S05/S06). Caderno pautado da marca, bichos de gorro do site. Card final = CTA aprovado do S04. Motivo de envio: mandar pra quem organiza a ceia.')

# -------------------------------------------------------------------------------------
# Q-R24 · Reel MEME "Ninguém: / Eu, no dia 23:" (qua 23/12)
# -------------------------------------------------------------------------------------
NINGUEM = ['Quem comeu o último pedaço do pavê no Natal passado?',
           'Quantas vezes o tio vai contar a história do pneu furado?',
           'Quem demora mais pra responder no grupo da família?']

def q_r24():
    T = 15.0; tl = TL(T)
    s0 = f'''<div {SC(tl, 0, 3.4)}>
      <div class="abs" style="inset:0;background:var(--tinta)"></div>
      <div class="abs t" style="left:90px;top:560px;width:900px;font-size:110px;color:var(--creme);{sat(.1,'fade')}">Ninguém:</div>
      <div class="abs t" style="left:90px;top:740px;width:900px;font-size:110px;color:var(--creme);{sat(1.0,'fade')}">Absolutamente ninguém:</div>
      <div class="abs t" style="left:90px;top:1040px;width:900px;font-size:120px;color:var(--amarelo);{sat(2.1,'rise')}">Eu, no dia 23:</div>
    </div>'''
    linhas = ''
    for k, q in enumerate(NINGUEM):
        t = 4.0 + k * 2.1
        linhas += (f'<div style="font-size:54px;font-weight:900;line-height:73px;{sat(t,"wipe")}"><span style="color:var(--vermelho)">Pergunta {k + 1}:</span> {q}</div>'
                   f'<div style="height:73px"></div>')
    s1 = f'''<div {SC(tl, 3.4, 11.4)}>
      <div class="abs" style="inset:0;background:var(--tinta)"></div>
      <div class="abs" style="left:90px;top:250px;{sat(3.45,'fade')}"><span class="selo5">23/12 · 23h47</span></div>
      <div class="abs caderno" style="left:70px;top:360px;width:940px;height:1060px;padding:40px 40px 0 150px;transform:rotate(-1deg);{sat(3.5,'rise')}">{linhas}</div>
      <div class="abs" style="left:720px;top:1330px;--r:6deg;{sat(3.9,'drop')}">{av('coruja.fone.redondos.6', 280)}</div>
    </div>'''
    e = 11.4
    s9 = f'''<div {SC(tl, e, T)}>
      <div class="abs" style="inset:0;background:var(--amarelo)"></div>
      <div class="abs t" style="left:90px;top:440px;width:900px;font-size:104px;color:var(--tinta);{sat(e + .05,'rise')}">Amanhã tem quiz da ceia.</div>
      <div class="abs" style="left:90px;top:780px;{sat(e + .5,'pop')}">{logo('cor', 420)}</div>
      <div class="abs" style="left:90px;top:980px;transform:scale(1.3);transform-origin:left top;{sat(e + .8,'rise')}">{cta_fim(0, '#fff')}</div>
      <div class="abs" style="right:90px;top:1250px;--r:-6deg;{sat(e + .4,'drop')}">{av('coruja.gorro.redondos.6', 260)}</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{s1}{s9}</section>'
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--tinta)">
      <div class="abs t" style="left:80px;top:80px;width:920px;font-size:80px;color:var(--creme)">Ninguém:</div>
      <div class="abs t" style="left:80px;top:190px;width:920px;font-size:96px;color:var(--amarelo)">Eu, no dia 23:</div>
      <div class="abs caderno" style="left:80px;top:420px;width:920px;height:420px;padding:40px 40px 0 150px;transform:rotate(-1.5deg)">
        <div style="font-size:56px;font-weight:900;line-height:73px"><span style="color:var(--vermelho)">Pergunta 1:</span> {NINGUEM[0]}</div></div>
      <div class="abs" style="left:760px;top:930px;transform:rotate(6deg)">{av('coruja.fone.redondos.6', 260)}</div></div>'''
    piece(id='Q-R24', fmt='reel', day=2, slot='19h45', title='Meme "Ninguém: / Eu, no dia 23:" escrevendo o quiz da ceia', total=T, poster=.45, kind='meme',
          music='S04/quiddo/reels/Q-R13.mp4',
          html=doc('Q-R24', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, '', 'var(--tinta)'),
          caption=('Ninguém pediu. Mas o quiz da ceia tá pronto. 📝\n'
                   'Pergunta 1: quem comeu o último pedaço do pavê no Natal passado?\n\n'
                   'Marca quem da sua família faria isso no dia 23 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #natal #ceiadenatal #familia #meme'),
          notes='Meme "Ninguém: / Absolutamente ninguém: / Eu:" (formato da lista do Playbook). Coruja de fone escrevendo as perguntas no caderno da marca, véspera da véspera. Perguntas novas (pavê, história do pneu, quem demora no grupo). Música de banco do Q-R13 aprovado (S04), saída suave. Motivo de envio: marcar o organizador da família.')

# -------------------------------------------------------------------------------------
# Q-C21 · Carrossel (qui 24/12) · Receita: o quiz da ceia (rende 1 família)
# -------------------------------------------------------------------------------------
INGRED = ['1 TV ou notebook na sala', '1 celular por pessoa', '10 perguntas sobre a família', '1 pódio no telão', 'Torcida a gosto']
PREPARO = [('Escreva as perguntas no Quiddo.', 'Sobre vocês: viagens, apelidos, a ceia do ano passado.'),
           ('Abra o quiz na TV da sala.', 'Todo mundo vê a pergunta ao mesmo tempo.'),
           ('Cada um responde no próprio celular.', 'Da vó ao primo mais novo.'),
           ('Sirva o pódio no telão.', 'De preferência antes da sobremesa.')]

def q_c21():
    pages = [page(f'''
      <div class="abs" style="inset:0;background:var(--amarelo)"></div>
      <div class="abs" style="left:80px;top:80px"><span class="chip">Receita de Natal</span></div>
      <div class="abs t" style="left:80px;top:200px;width:920px;font-size:120px">Quiz da ceia.</div>
      <div class="abs" style="left:80px;top:360px;display:flex;gap:20px;flex-wrap:wrap">
        <span class="chip" style="background:#fff">⏱ Preparo: 20 min</span><span class="chip" style="background:#fff">🍽 Rende: 1 família</span></div>
      <div class="abs" style="left:290px;top:560px">{telao(['onca.gorro.escuros.2', 'capivara.gorro.-.1', 'arara.gorro.-.4'])}</div>
      <div class="abs" style="left:70px;top:820px;transform:rotate(-8deg)">{av('preguica.gorro.-.2', 230)}</div>
      <div class="abs" style="left:80px;top:1190px;font-size:40px;font-weight:900">Dá tempo de fazer hoje. Arrasta →</div>''')]
    ing = ''.join(f'<div style="display:flex;gap:24px;align-items:center;padding:20px 0;border-bottom:5px dashed rgba(14,42,34,.22)"><span style="width:26px;height:26px;border-radius:50%;background:var(--vermelho);border:4px solid var(--tinta);flex:none"></span><span class="t" style="font-size:58px">{i}</span></div>' for i in INGRED)
    pages.append(page(f'''
      <div class="abs" style="inset:0;background:var(--mata)"></div>
      <div class="abs q5card" style="left:70px;top:90px;width:940px;height:1150px;padding:50px 56px;transform:rotate(-1deg);color:var(--tinta)">
        <div class="selo5">Ingredientes</div><div style="margin-top:24px">{ing}</div>
        <div style="position:absolute;right:40px;bottom:30px;transform:rotate(6deg)">{av('quati.gorro.-.4', 220)}</div></div>''', cls='esc'))
    for k in range(2):
        passos = ''.join(f'''<div style="display:flex;gap:30px;margin-bottom:56px">
            <div class="num" style="flex:none;width:130px;height:130px;border-radius:50%;background:var(--amarelo);border:6px solid var(--tinta);display:flex;align-items:center;justify-content:center;font-size:80px">{k * 2 + j + 1}</div>
            <div><div class="t" style="font-size:66px">{t}</div><div style="margin-top:14px;font-size:42px;font-weight:800;color:var(--txt2);line-height:1.3">{s}</div></div></div>'''
                         for j, (t, s) in enumerate(PREPARO[k * 2:k * 2 + 2]))
        pages.append(page(f'''
          <div class="abs" style="inset:0;background:{'var(--creme)' if k == 0 else 'var(--laranja)'}"></div>
          <div class="abs q5card" style="left:70px;top:90px;width:940px;height:1150px;padding:50px 56px;transform:rotate({1 if k == 0 else -1}deg)">
            <div class="selo5">Modo de preparo · {k + 1} de 2</div><div style="margin-top:50px">{passos}</div>
            <div style="position:absolute;right:40px;bottom:30px;transform:rotate(-6deg)">{av(['tucano.gorro.-.5', 'onca.coroa.escuros.2'][k], 210)}</div></div>'''))
    pages.append(page(f'''
      <div class="abs" style="inset:0;background:var(--vermelho)"></div>
      <div class="abs q5card" style="left:70px;top:90px;width:940px;height:1150px;padding:50px 56px">
        <div class="selo5">Dica da casa</div>
        <div class="t" style="margin-top:36px;font-size:84px">Deixa a última pergunta pra vó escolher.</div>
        <div style="margin-top:30px;font-size:44px;font-weight:800;line-height:1.35;color:var(--txt2)">Ninguém discute com a pergunta da vó.</div>
        <div style="position:absolute;right:60px;top:640px;transform:rotate(6deg)">{av('jabuti.coroa.-.3', 300)}</div>
        <div style="position:absolute;left:56px;bottom:60px">{cta_fim(0)}</div></div>'''))
    pages.append(C.endcard(END_Q))
    piece(id='Q-C21', fmt='carrossel', day=3, slot='12h30', title='Receita: o quiz da ceia (rende 1 família, 20 min)', kind='utilidade', w=1080, h=1350,
          html=doc('Q-C21', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('Receita de Natal: quiz da ceia. 🎄📺\n'
                   'Preparo: 20 min. Rende: 1 família. Ingredientes: 1 TV, 1 celular por pessoa e 10 perguntas sobre vocês. Dá tempo de fazer hoje.\n\n'
                   'Manda no grupo da família antes da ceia 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #natal #ceiadenatal #familia #quiz'),
          notes='Utilidade no dia 24 em formato de receita (ingredientes + modo de preparo), mostrando como o Quiddo funciona: perguntas escritas no Quiddo, quiz na TV, resposta no celular, pódio no telão (o que as peças aprovadas já dizem; sem prometer recurso novo). Sem "até 10 pessoas". Card final = CTA aprovado do S04. Motivo de envio: grupo da família antes da ceia.')

# -------------------------------------------------------------------------------------
# Q-R25 · Reel TREND "me diga sem dizer" (sex 25/12, Natal)
# -------------------------------------------------------------------------------------
SEM_DIZER = [('O pódio virou foto do grupo da família.', 'onca.coroa.escuros.2'),
             ('O tio quer ver a pergunta 7 de novo.', 'tatu.gorro.-.3'),
             ('Ninguém lembra a sobremesa. Todo mundo lembra o placar.', 'capivara.festa.-.1'),
             ('Já tem gente escrevendo as perguntas do ano que vem.', 'coruja.cartola.redondos.6')]

def q_r25():
    T = 15.0; tl = TL(T)
    s0 = f'''<div {SC(tl, 0, 2.8)}>
      <div class="abs" style="inset:0;background:var(--mata)"></div>
      <div class="abs t" style="left:90px;top:480px;width:900px;font-size:100px;color:var(--creme);{sat(.1,'rise')}">Me diga que sua família jogou quiz na ceia <span class="mt">sem dizer</span> que jogou quiz.</div>
    </div>'''
    sc = ''
    for i, (txt, b) in enumerate(SEM_DIZER):
        a, z = 2.8 + i * 2.5, 2.8 + (i + 1) * 2.5
        bg = ['var(--creme)', '#fff', 'var(--amarelo)', 'var(--creme)'][i]
        sc += f'''<div {SC(tl, a, z)}>
          <div class="abs" style="inset:0;background:{bg}"></div>
          <div class="abs" style="left:0;right:0;top:420px;display:flex;justify-content:center;--r:{-5 if i % 2 else 5}deg;{sat(a + .05,'drop')}">{av(b, 440)}</div>
          <div class="abs card" style="left:90px;top:960px;width:900px;padding:40px 46px;{sat(a + .35,'rise')}"><div class="t" style="font-size:{78 if len(txt) < 44 else 68}px">{txt}</div></div>
        </div>'''
    e = 2.8 + 4 * 2.5
    s9 = f'''<div {SC(tl, e, T)}>
      <div class="abs" style="inset:0;background:var(--mata)"></div>
      <div class="abs t" style="left:90px;top:420px;width:900px;font-size:120px;color:var(--creme);{sat(e + .05,'rise')}">Feliz Natal. 🎄</div>
      <div class="abs" style="left:90px;top:640px;width:900px;font-size:50px;font-weight:900;color:var(--creme);{sat(e + .4,'fade')}">Marca quem ganhou ontem.</div>
      <div class="abs" style="left:90px;top:800px;{sat(e + .6,'pop')}">{logo('neg', 420)}</div>
      <div class="abs" style="left:90px;top:1000px;transform:scale(1.3);transform-origin:left top;{sat(e + .9,'rise')}">{cta_fim(0)}</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{sc}{s9}</section>'
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--mata)">
      <div class="abs t" style="left:80px;top:80px;width:920px;font-size:82px;color:var(--creme)">Me diga que sua família jogou quiz na ceia <span class="mt">sem dizer.</span></div>
      <div class="abs card" style="left:80px;top:520px;width:640px;padding:30px 36px;transform:rotate(-2deg)"><div class="t" style="font-size:56px">{SEM_DIZER[0][0]}</div></div>
      <div class="abs card" style="left:300px;top:850px;width:700px;padding:30px 36px;transform:rotate(1.5deg)"><div class="t" style="font-size:56px">{SEM_DIZER[1][0]}</div></div>
      <div class="abs" style="left:760px;top:470px;transform:rotate(8deg)">{av('onca.coroa.escuros.2', 240)}</div>
      <div class="abs" style="left:50px;top:960px;transform:rotate(-8deg)">{av('tatu.gorro.-.3', 220)}</div></div>'''
    piece(id='Q-R25', fmt='reel', day=4, slot='19h45', title='Trend "me diga sem dizer": a família jogou quiz na ceia', total=T, poster=.4, kind='trend',
          music='S04/quiddo/reels/Q-R14.mp4',
          html=doc('Q-R25', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, '', 'var(--mata)'),
          caption=('Me diga que sua família jogou quiz na ceia sem dizer que jogou quiz. 🎄\n'
                   'O pódio virou foto do grupo, o tio quer ver a pergunta 7 de novo e ninguém lembra a sobremesa, só o placar.\n\n'
                   'Feliz Natal! Manda no grupo da família e marca quem ganhou ontem 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #natal #familia #quiz #trend'),
          notes='Trend "me diga X sem dizer X" (formato da lista do Playbook; a SPORT DNA usou com surf no S06, aqui a ideia é outra). Sai no dia 25, o dia seguinte ao quiz da ceia. Frases novas, sem revanche, cachorro ou vó campeã. Música de banco do Q-R14 aprovado (S04), saída suave. Motivo de envio: marcar quem ganhou.')

# -------------------------------------------------------------------------------------
# Q-C22 · Carrossel (sáb 26/12) · Quiz do Réveillon pelo mundo: 5 tradições, qual é de onde?
# -------------------------------------------------------------------------------------
PAISES = ['Espanha', 'Japão', 'Escócia', 'Dinamarca', 'Brasil']
REV = [('Onde a tradição é comer 12 uvas nas 12 badaladas da meia-noite?', 0, 'Uma uva por badalada, uma por mês do ano.'),
       ('Onde os templos tocam o sino 108 vezes na virada?', 1, 'O sino budista toca 108 vezes entre 31/12 e 1º/01.'),
       ('"Hogmanay" é o nome do Réveillon em que país?', 2, 'A festa de Ano-Novo escocesa dura dias.'),
       ('Onde se quebra louça velha na porta dos amigos?', 3, 'Quanto mais caco na porta, mais amigos você tem.'),
       ('Onde muita gente pula 7 ondas na virada?', 4, 'Uma onda por pedido, de roupa branca.')]

def q_c22():
    fogos = (f'<div class="fogo" style="left:740px;top:30px;width:300px;height:300px"></div>'
             f'<div class="fogo" style="left:860px;top:380px;width:170px;height:170px;background:repeating-conic-gradient(#fff 0 8deg,transparent 8deg 30deg)"></div>')
    pages = [page(f'''
      <div class="abs" style="inset:0;background:var(--ceu)"></div>{fogos}
      <div class="abs" style="left:80px;top:80px"><span class="chip" style="background:var(--amarelo)">Quiz do Réveillon</span></div>
      <div class="abs t" style="left:80px;top:200px;width:620px;font-size:100px">Ano-Novo pelo mundo: <span class="mtw">qual é de onde?</span></div>
      <div class="abs" style="left:80px;top:700px;display:flex;flex-wrap:wrap;gap:20px;width:920px">{''.join(f'<span class="chip" style="font-size:40px;background:{["#fff", "var(--amarelo)"][i % 2]}">{p}</span>' for i, p in enumerate(PAISES))}</div>
      <div class="abs" style="left:640px;top:880px;transform:rotate(6deg)">{av('arara.festa.-.4', 280)}</div>
      <div class="abs" style="left:80px;top:950px;transform:rotate(-6deg)">{av('boto.festa.-.3', 240)}</div>
      <div class="abs" style="left:80px;top:1220px;font-size:40px;font-weight:900">5 tradições, 5 países. Gabarito no fim.</div>''')]
    bich = ['arara.festa.-.4', 'gato.festa.redondos.6', 'loboguara.festa.-.2', 'tatu.festa.-.3', 'boto.festa.-.3']
    for i, (q, ok, _) in enumerate(REV):
        dark = i % 2 == 1
        opts_idx = [j for j in range(5) if j != (ok + 2) % 5]
        opts = [PAISES[j] for j in opts_idx]; okp = opts.index(PAISES[ok])
        pages.append(page(f'''
          <div class="abs" style="inset:0;background:{'#0B2E4F' if dark else 'var(--creme)'}"></div>
          <div class="abs" style="left:80px;top:70px"><span class="chip" style="background:var(--amarelo)">Réveillon · {i + 1} de 5</span></div>
          <div class="abs" style="right:80px;top:40px;transform:rotate({-7 if dark else 7}deg)">{av(bich[i], 200)}</div>
          <div class="abs t" style="left:80px;top:270px;width:920px;font-size:{80 if len(q) < 46 else 70}px;color:{'var(--creme)' if dark else 'var(--tinta)'}">{q}</div>
          <div class="abs" style="left:80px;top:700px;width:920px">{opcoes(opts, fs=46, h=150)}</div>
          <div class="abs" style="left:80px;top:1220px;font-size:36px;font-weight:900;color:{'var(--amarelo)' if dark else 'var(--txt2)'}">Gabarito no último card →</div>'''))
    gab = ''.join(f'<div style="padding:16px 0;border-bottom:5px dashed rgba(14,42,34,.25)"><div style="display:flex;justify-content:space-between;gap:20px"><span style="font-size:32px;font-weight:900;flex:1">{i + 1}. {q}</span>'
                  f'<span class="t" style="font-size:46px;color:var(--mata)">{PAISES[ok]}</span></div><div style="font-size:28px;font-weight:700;color:var(--txt2);margin-top:6px">{x}</div></div>' for i, (q, ok, x) in enumerate(REV))
    pages.append(page(f'''
      <div class="abs" style="inset:0;background:var(--amarelo)"></div>
      <div class="abs q5card" style="left:70px;top:70px;width:940px;height:1210px;padding:44px 52px">
        <div class="t" style="font-size:84px">Gabarito</div><div style="margin-top:14px">{gab}</div>
        <div style="margin-top:26px;font-size:34px;font-weight:900">Qual dessas a sua família vai fazer na virada?</div></div>'''))
    pages.append(C.endcard(END_Q))
    piece(id='Q-C22', fmt='carrossel', day=5, slot='12h30', title='Quiz do Réveillon: 5 tradições de Ano-Novo, qual é de onde?', kind='engajamento', w=1080, h=1350,
          html=doc('Q-C22', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('Ano-Novo pelo mundo: qual tradição é de onde? 🎆\n'
                   '12 uvas, 108 badaladas, Hogmanay, louça quebrada na porta e 7 ondas. Espanha, Japão, Escócia, Dinamarca ou Brasil? Gabarito no último card.\n\n'
                   'Manda no grupo da virada e vê quem acerta as 5 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #reveillon #anonovo #quiz #familia'),
          notes='Tema novo (Réveillon pelo mundo); não repete o "Feliz Natal em 5 línguas" (S06) nem a origem dos pratos (S05). Conferido: 12 uvas = Espanha; sino tocado 108 vezes (joya no kane) = Japão; Hogmanay = Escócia; louça quebrada na porta = Dinamarca; 7 ondas = Brasil. Fogos desenhados em CSS, bichos de chapéu de festa do site. Card final = CTA aprovado do S04. Motivo de envio: grupo da virada.')

# -------------------------------------------------------------------------------------
# Q-R26 · Reel MEME tier list (dom 27/12) · Perguntas do quiz da família
# -------------------------------------------------------------------------------------
TIERS = [('S', 'var(--vermelho)', 'Quem dormiu primeiro na ceia?', 'Todo mundo sabe. Ninguém admite.'),
         ('A', 'var(--laranja)', 'Qual era o apelido do pai na escola?', 'Ele nega até hoje.'),
         ('B', 'var(--amarelo)', 'Quantos primos a gente tem?', 'Ninguém sabe a resposta. Nem a vó.'),
         ('C', 'var(--verde)', 'Qual é a data de aniversário do tio?', 'Vira briga em 3, 2, 1…'),
         ('D', 'var(--azul)', 'Quanto é 7 × 8?', 'Isso é prova, não quiz.')]

def q_r26():
    T = 15.0; tl = TL(T)
    s0 = f'''<div {SC(tl, 0, 2.4)}>
      <div class="abs" style="inset:0;background:var(--tinta)"></div>
      <div class="abs" style="left:90px;top:480px;{sat(.05,'fade')}"><span class="chip" style="background:var(--amarelo)">Tier list</span></div>
      <div class="abs t" style="left:90px;top:600px;width:900px;font-size:116px;color:var(--creme);{sat(.25,'rise')}">Perguntas do quiz da <span class="mt">família.</span></div>
    </div>'''
    rows = ''
    for k, (l, cor, q, s) in enumerate(TIERS):
        t = 2.7 + k * 1.75
        rows += (f'<div class="tier" style="margin-bottom:40px;min-height:220px;{sat(t,"slideL")}"><div class="l" style="background:{cor};width:180px;font-size:120px">{l}</div>'
                 f'<div class="x" style="padding:28px 32px"><div class="t" style="font-size:64px">{q}</div><div style="margin-top:12px;font-size:40px;font-weight:800;color:var(--txt2);{sat(t + .6,"fade")}">{s}</div></div></div>')
    s1 = f'''<div {SC(tl, 2.4, 12.0)}>
      <div class="abs" style="inset:0;background:var(--tinta)"></div>
      <div class="abs" style="left:60px;top:250px;width:960px">{rows}</div>
      <div class="abs" style="right:50px;top:1700px;--r:-6deg;{sat(3.0,'drop')}">{av('gato.cartola.redondos.6', 170)}</div>
    </div>'''
    e = 12.0
    s9 = f'''<div {SC(tl, e, T)}>
      <div class="abs" style="inset:0;background:var(--amarelo)"></div>
      <div class="abs t" style="left:90px;top:420px;width:900px;font-size:92px;color:var(--tinta);{sat(e + .05,'rise')}">Qual você poria no S?</div>
      <div class="abs" style="left:90px;top:700px;{sat(e + .4,'pop')}">{logo('cor', 420)}</div>
      <div class="abs" style="left:90px;top:900px;transform:scale(1.3);transform-origin:left top;{sat(e + .7,'rise')}">{cta_fim(0, '#fff')}</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{s1}{s9}</section>'
    crow = ''.join(f'<div class="tier" style="margin-bottom:22px"><div class="l" style="background:{cor};width:120px;font-size:76px">{l}</div><div class="x" style="padding:18px 24px"><div class="t" style="font-size:44px">{q}</div></div></div>' for l, cor, q, s in TIERS)
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--tinta)">
      <div class="abs t" style="left:80px;top:70px;width:920px;font-size:80px;color:var(--creme)">Tier list: perguntas do quiz da <span class="mt">família.</span></div>
      <div class="abs" style="left:80px;top:330px;width:920px">{crow}</div></div>'''
    piece(id='Q-R26', fmt='reel', day=6, slot='19h45', title='Meme tier list: perguntas do quiz da família', total=T, poster=.7, kind='meme',
          music='S05/quiddo/reels/Q-R17.mp4',
          html=doc('Q-R26', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, '', 'var(--tinta)'),
          caption=('Tier list: perguntas do quiz da família. 🏆\n'
                   'S: quem dormiu primeiro na ceia. D: quanto é 7 × 8 (isso é prova, não quiz).\n\n'
                   'Qual você poria no S? Manda no grupo da família e vê se concordam 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #familia #quiz #tierlist #meme'),
          notes='Meme tier list (formato da lista do Playbook), faixas S a D nas cores da marca. Perguntas novas; o "apelido do pai" não está no Q-C20 (lá é o primeiro carro). Música de banco do Q-R17 aprovado (S05), saída suave. Motivo de envio: discutir a tier list no grupo da família.')

# -------------------------------------------------------------------------------------
# Q-C23 · Carrossel (seg 28/12) · Quiz do calendário: 5 perguntas sobre 2027
# -------------------------------------------------------------------------------------
CALQ = [('Quantos dias tem 2027?', ['364', '365', '366', '367'], 1, '365. 2027 não é bissexto.'),
        ('Em que dia da semana cai 1º de janeiro de 2027?', ['Quinta', 'Sexta', 'Sábado', 'Domingo'], 1, 'Sexta-feira. E o Natal de 2026 também caiu numa sexta.'),
        ('Qual é o próximo ano bissexto?', ['2027', '2028', '2029', '2030'], 1, '2028, com 29 de fevereiro.'),
        ('"Janeiro" vem do nome de qual deus romano?', ['Júpiter', 'Marte', 'Jano', 'Netuno'], 2, 'Jano, o deus das portas e dos começos, com duas caras: uma olha pra trás, outra pra frente.'),
        ('Qual mês ganhou o nome de um imperador romano?', ['Abril', 'Junho', 'Agosto', 'Outubro'], 2, 'Agosto, de Augusto. Julho vem de Júlio César.')]

def q_c23():
    def folha(n, mes, w=420, fs=220):
        return (f'<div class="cal" style="width:{w}px"><div class="top"><i></i><i></i></div>'
                f'<div style="text-align:center;padding:20px 0 30px"><div class="num" style="font-size:{fs}px">{n}</div>'
                f'<div style="font-weight:900;font-size:{int(fs * .26)}px;letter-spacing:.08em">{mes}</div></div></div>')
    pages = [page(f'''
      <div class="abs" style="inset:0;background:var(--creme)"></div>{confete(1, 16, (60, 640, 960, 560))}
      <div class="abs" style="left:80px;top:80px"><span class="chip" style="background:var(--vermelho);color:#fff">Quiz do calendário</span></div>
      <div class="abs t" style="left:80px;top:200px;width:920px;font-size:104px">5 perguntas pra entrar em <span class="mt">2027</span> sabendo.</div>
      <div class="abs" style="left:300px;top:640px;transform:rotate(-4deg)">{folha(1, 'JANEIRO')}</div>
      <div class="abs" style="left:700px;top:860px;transform:rotate(8deg)">{av('jabuti.festa.-.3', 240)}</div>
      <div class="abs" style="left:80px;top:1220px;font-size:40px;font-weight:900">Responde de cabeça. Gabarito no fim.</div>''')]
    bich = ['coruja.festa.redondos.6', 'tamandua.festa.-.3', 'mico.festa.estrela.7', 'sapo.festa.-.4', 'onca.festa.escuros.2']
    for i, (q, opts, ok, _) in enumerate(CALQ):
        dark = i % 2 == 1
        pages.append(page(f'''
          <div class="abs" style="inset:0;background:{'var(--mata)' if dark else 'var(--creme)'}"></div>
          <div class="abs" style="left:80px;top:70px"><span class="chip" style="background:var(--amarelo)">2027 · {i + 1} de 5</span></div>
          <div class="abs" style="right:80px;top:40px;transform:rotate({-7 if dark else 7}deg)">{av(bich[i], 200)}</div>
          <div class="abs t" style="left:80px;top:270px;width:920px;font-size:{84 if len(q) < 36 else 72}px;color:{'var(--creme)' if dark else 'var(--tinta)'}">{q}</div>
          <div class="abs" style="left:80px;top:680px;width:920px">{opcoes(opts, fs=48, h=150)}</div>
          <div class="abs" style="left:80px;top:1220px;font-size:36px;font-weight:900;color:{'var(--amarelo)' if dark else 'var(--txt2)'}">Gabarito no último card →</div>''', cls='esc' if dark else ''))
    gab = ''.join(f'<div style="padding:16px 0;border-bottom:5px dashed rgba(14,42,34,.25)"><div style="display:flex;justify-content:space-between;gap:20px"><span style="font-size:32px;font-weight:900;flex:1">{i + 1}. {q}</span>'
                  f'<span class="t" style="font-size:46px;color:var(--vermelho)">{o[k]}</span></div><div style="font-size:28px;font-weight:700;color:var(--txt2);margin-top:6px">{x}</div></div>' for i, (q, o, k, x) in enumerate(CALQ))
    pages.append(page(f'''
      <div class="abs" style="inset:0;background:var(--amarelo)"></div>
      <div class="abs q5card" style="left:70px;top:70px;width:940px;height:1210px;padding:44px 52px">
        <div class="t" style="font-size:84px">Gabarito</div><div style="margin-top:14px">{gab}</div>
        <div style="margin-top:26px;font-size:34px;font-weight:900">Quem acertou as 5 faz a contagem regressiva.</div></div>'''))
    pages.append(C.endcard(END_Q))
    piece(id='Q-C23', fmt='carrossel', day=7, slot='12h30', title='Quiz do calendário: 5 perguntas pra entrar em 2027', kind='engajamento', w=1080, h=1350,
          html=doc('Q-C23', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('5 perguntas pra entrar em 2027 sabendo. 📅\n'
                   'Quantos dias tem o ano, em que dia cai 1º de janeiro e de onde vem o nome "janeiro". Gabarito no último card.\n\n'
                   'Manda no grupo da virada e vê quem acerta as 5 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #anonovo #2027 #quiz #familia'),
          notes='Tema novo (calendário de 2027). Conferido: 2027 tem 365 dias (não é bissexto); 1º/01/2027 é sexta-feira (25/12/2026 é sexta, +7 dias); próximo bissexto 2028; janeiro vem de Jano (Ianuarius); agosto vem de Augusto (julho de Júlio César). Folha de calendário e confete desenhados em CSS. Card final = CTA aprovado do S04. Motivo de envio: grupo da virada.')

# -------------------------------------------------------------------------------------
# Q-R27 · Reel TREND "metas pro ano novo" (ter 29/12) · Metas da família pra 2027
# -------------------------------------------------------------------------------------
METAS = ['Ganhar da vó no quiz. Pelo menos uma vez.',
         'Acertar o aniversário de todos os primos.',
         'Parar de discutir a pergunta 7.',
         'Fazer quiz em todo almoço de domingo.']

def q_r27():
    T = 15.0; tl = TL(T)
    NOITE = '#06140F'
    s0 = f'''<div {SC(tl, 0, 2.5)}>
      <div class="abs" style="inset:0;background:{NOITE}"></div>
      <div class="fogo" style="left:620px;top:200px;width:380px;height:380px;{sat(.1,'pop')}"></div>
      <div class="abs" style="left:90px;top:640px;{sat(.05,'fade')}"><span class="chip" style="background:var(--amarelo)">Metas pra 2027</span></div>
      <div class="abs t" style="left:90px;top:760px;width:900px;font-size:120px;color:var(--creme);{sat(.3,'rise')}">Metas da família pro <span class="mt">ano novo.</span></div>
    </div>'''
    itens = ''
    for k, m in enumerate(METAS):
        t = 2.9 + k * 2.0
        itens += (f'<div class="chk" style="margin-bottom:64px;{sat(t,"rise")}"><div class="bx"><span class="ok" style="{sat(t + .9,"stamp")}">✓</span></div>'
                  f'<div class="t" style="font-size:72px;color:var(--creme)">{m}</div></div>')
    s1 = f'''<div {SC(tl, 2.5, 11.6)}>
      <div class="abs" style="inset:0;background:{NOITE}"></div>
      <div class="abs" style="left:90px;top:300px;width:900px">{itens}</div>
      <div class="abs" style="right:70px;top:1500px;--r:-6deg;{sat(2.8,'drop')}">{av('capivara.festa.-.1', 260)}</div>
    </div>'''
    e = 11.6
    s9 = f'''<div {SC(tl, e, T)}>
      <div class="abs" style="inset:0;background:var(--mata)"></div>{confete(3, 22, (40, 200, 1000, 1500))}
      <div class="abs t" style="left:90px;top:440px;width:900px;font-size:90px;color:var(--creme);{sat(e + .05,'rise')}">Marca quem precisa da meta 1.</div>
      <div class="abs" style="left:90px;top:760px;{sat(e + .4,'pop')}">{logo('neg', 420)}</div>
      <div class="abs" style="left:90px;top:960px;transform:scale(1.3);transform-origin:left top;{sat(e + .7,'rise')}">{cta_fim(0)}</div>
    </div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{s1}{s9}</section>'
    clist = ''.join(f'<div class="chk" style="margin-bottom:54px"><div class="bx" style="width:70px;height:70px"><span class="ok" style="font-size:76px">{"✓" if k < 2 else ""}</span></div><div class="t" style="font-size:64px;color:var(--creme)">{m}</div></div>' for k, m in enumerate(METAS))
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:{NOITE}">
      <div class="fogo" style="left:810px;top:40px;width:230px;height:230px"></div>
      <div class="abs t" style="left:80px;top:80px;width:700px;font-size:88px;color:var(--creme)">Metas da família pro <span class="mt">ano novo.</span></div>
      <div class="abs" style="left:80px;top:420px;width:920px">{clist}</div></div>'''
    piece(id='Q-R27', fmt='reel', day=8, slot='19h45', title='Trend metas pro ano novo: as metas da família pra 2027', total=T, poster=.7, kind='trend',
          music='S04/quiddo/reels/Q-R12.mp4',
          html=doc('Q-R27', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, '', NOITE),
          caption=('Metas da família pro ano novo. ✅🎆\n'
                   'Ganhar da vó no quiz (pelo menos uma vez), acertar o aniversário de todos os primos e parar de discutir a pergunta 7.\n\n'
                   'Marca quem precisa da meta 1 e manda no grupo da família 👇\n'
                   'Faça o seu. Teste grátis: quiddo.com.br\n#quiddo #anonovo #metas2027 #familia #quiz'),
          notes='Trend "metas / resoluções de ano novo" (checklist que se marca sozinho), 2 dias antes da virada. Metas novas. Fogos e confete desenhados em CSS, bicho do site. Música de banco do Q-R12 aprovado (S04), saída suave. Motivo de envio: marcar quem precisa da meta 1.')

# -------------------------------------------------------------------------------------
# Stories (1 sequência de 3 quadros por dia, 12h, sem adesivo): Quiz de férias (layout aprovado no S05/S06)
# -------------------------------------------------------------------------------------
QS7 = [
    (1, 'Ciências', 'Qual é o maior órgão do corpo humano?', ['Coração', 'Fígado', 'Pele', 'Pulmão'], 2, 'A pele. Num adulto, ela cobre perto de 2 m².', 'coruja.palha.redondos.6', 'escola'),
    (2, 'Geografia', 'Qual é o ponto mais alto do Brasil?', ['Pico da Bandeira', 'Pico da Neblina', 'Monte Roraima', 'Agulhas Negras'], 1, 'O Pico da Neblina, no Amazonas, com cerca de 2.995 m.', 'loboguara.palha.-.2', 'amigos'),
    (3, 'Natal', 'O que quer dizer a palavra "Natal"?', ['Nascimento', 'Presente', 'Luz', 'Ceia'], 0, 'Vem do latim "natalis": relativo ao nascimento.', 'tucano.gorro.-.5', 'familia'),
    (4, 'Bichos', 'Qual é o maior animal do planeta?', ['Elefante', 'Baleia-azul', 'Tubarão-baleia', 'Girafa'], 1, 'A baleia-azul: pode passar de 30 m. É o maior animal que já existiu.', 'boto.gorro.-.3', 'familia'),
    (5, 'Matemática', 'Quantos lados tem um hexágono?', ['5', '6', '7', '8'], 1, 'Seis. "Hexa" quer dizer seis. Os favos de mel são hexágonos.', 'tatu.palha.-.3', 'escola'),
    (6, 'Português', 'Qual é o coletivo de lobos?', ['Cardume', 'Alcateia', 'Matilha', 'Manada'], 1, 'Alcateia. Matilha é de cães; cardume, de peixes.', 'gato.cartola.redondos.6', 'empresa'),
    (7, 'Espaço', 'Quantos planetas tem o Sistema Solar?', ['7', '8', '9', '10'], 1, 'São 8. Plutão virou planeta-anão em 2006.', 'sapo.fone.escuros.4', 'amigos'),
    (8, 'Réveillon', 'Em que país o Ano-Novo chega primeiro?', ['Japão', 'Austrália', 'Kiribati', 'Nova Zelândia'], 2, 'Kiribati, no Pacífico: parte do país fica no fuso UTC+14, o primeiro do planeta.', 'arara.festa.-.4', 'familia'),
]

def q_stories():
    for n, (d, mat, q, opts, ok, expl, b, pub) in enumerate(QS7):
        sid = f'Q-S{42 + n}'
        rot = -1.2 if n % 2 else 1.2
        lo = max(len(o) for o in opts) > 12
        f1 = f'''<section class="page" style="width:1080px;height:1920px;background:var(--amarelo)">
          <div class="abs carta" style="left:70px;top:290px;width:940px;height:1180px;transform:rotate({rot}deg)">
            <div class="abs" style="left:50px;top:50px"><span class="chip" style="background:var(--azul);color:#fff;border-color:var(--tinta)">Quiz de férias · {mat}</span></div>
            <div class="abs" style="right:40px;top:-70px;transform:rotate(8deg)">{av(b, 210)}</div>
            <div class="abs t" style="left:50px;top:200px;width:840px;font-size:{84 if len(q) < 40 else 74}px">{q}</div>
            <div class="abs" style="left:50px;top:600px;width:840px">{opcoes(opts, fs=36 if lo else 42, h=140)}</div>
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
              notes=f'Sequência de 3 sem adesivo (layout aprovado no S05/S06), "Quiz de férias": pergunta → resposta → CTA ({pub}). Fato conferido; pergunta nova nas últimas 4 semanas. Motivo de envio: "manda pra quem ia errar". Sem "até 10 pessoas".')

def build():
    q_c20(); q_r24(); q_c21(); q_r25(); q_c22(); q_r26(); q_c23(); q_r27(); q_stories()

build()

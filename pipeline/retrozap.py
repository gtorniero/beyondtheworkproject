"""Retrozap · Pack Semanal 03. Bricolage Grotesque 800 / DM Sans / DM Mono.
Casa Grupo: Noite + Manga (apoio Chiclete, Goiaba, Piscina, Uva). Casa Casal: Creme + Cereja/Vinho, sem roxo.
Ícones: só os 69 oficiais (assets/retrozap/icones-*). Dados de exemplo: Turma do Churras, Dani & Cris."""
import common as C
from common import TL, at, doc, add

AR = C.A / 'retrozap'
FONTS = (C.font_face('Bricolage Grotesque', 'Bricolage-800.woff2', '800') +
         C.font_face('DM Sans', 'DMSans-var.woff2', '400 700') +
         C.font_face('DM Mono', 'DMMono-Regular.woff2', '400') + C.font_face('DM Mono', 'DMMono-Medium.woff2', '500'))

CSS = """
:root{--noite:#1A0B2E;--acai:#3D1A5C;--acai2:#2A1242;--linha:#4E2E6E;--manga:#FFC23C;--chiclete:#FF4F8B;--goiaba:#FF7A59;--piscina:#2EC4F1;--uva:#A98BFF;--areia:#FFF4E0;--neblina:#B9A8CC;
--creme:#FFF3EC;--rosa1:#FFD6E2;--rosa2:#FFE6EC;--clinha:#F4C3D1;--rosa:#FF4F8B;--cereja:#E0245E;--cerejaA:#CC1D59;--cerejaE:#B5174D;--vinho:#5E0B2B;--vinho2:#87445C;--pessego:#FFB59A;
--ease-pop:cubic-bezier(.34,1.56,.64,1);--ease-rise:cubic-bezier(.2,.8,.2,1);--ease-grow:cubic-bezier(.2,.8,.2,1);--ease-slideL:cubic-bezier(.2,.8,.2,1);--ease-slideR:cubic-bezier(.2,.8,.2,1);--ease-fade:linear;--ease-drop:cubic-bezier(.3,1.3,.5,1);--ease-stamp:cubic-bezier(.3,1.3,.5,1)}
.page{background:var(--noite);color:var(--areia);font-family:'DM Sans',sans-serif;font-weight:500}
.page.casal{background:var(--creme);color:var(--vinho)}
.t{font-family:'Bricolage Grotesque',sans-serif;font-weight:800;letter-spacing:-.03em;line-height:.95}
.hl{color:var(--manga)} .casal .hl{color:var(--cereja)}
.mono{font-family:'DM Mono',monospace}
.tag{display:inline-block;border-radius:999px;padding:12px 26px;font-weight:700;font-size:30px;background:var(--acai);color:var(--areia);border:3px solid var(--linha)}
.casal .tag{background:var(--rosa1);color:var(--vinho);border-color:var(--clinha)}
.selo{display:inline-block;background:var(--manga);color:var(--noite);padding:18px 44px;transform:rotate(-3deg)}
.casal .selo{background:var(--cereja);color:var(--creme)}
.box{background:var(--acai);border-radius:34px}
.casal .box{background:var(--rosa1)}
.foot{position:absolute;left:0;right:0;text-align:center;font-weight:700;font-size:32px}
.sim{font-family:'DM Mono',monospace;font-size:26px;opacity:.7;letter-spacing:.04em}
@property --n{syntax:'<integer>';inherits:false;initial-value:0}
.cnt{counter-reset:c var(--n)}.cnt::after{content:counter(c)}
"""

def icon(name, size, casa='grupo', style=''):
    d = 'icones-casal' if casa == 'casal' else 'icones-grupo'
    return f'<span style="display:inline-block;width:{size}px;height:{size}px;{style}">{C.svg_sized(AR / d / (name + ".svg"), w=size, h=size)}</span>'

def taca(size, casa='grupo', inv=False):
    s = C.svg_sized(AR / f'logo-simbolo-{casa}.svg', w=size, h=size)
    if inv:  # combinação oficial "Grupo, invertido": taça Noite, pontinhos Manga
        s = s.replace('#FFC23C', '#TMP').replace('#1A0B2E', '#FFC23C').replace('#TMP', '#1A0B2E')
    return s

def assinatura(w, casa='grupo', inv=False):
    s = C.svg_sized(AR / f'logo-assinatura-{casa}.svg', w=w)
    if inv:
        s = s.replace('#FFC23C', '#TMP').replace('#1A0B2E', '#FFC23C').replace('#TMP', '#1A0B2E')
    return s

def dots(x, y, size, color, t0, reps=3):
    """Assinatura animada: três pontinhos de 'digitando' sobem em sequência."""
    out = ''
    for i in range(3):
        anim = ','.join(f'dots .5s ease-in-out {t0 + i * .14 + r * .62:.2f}s 1' for r in range(reps))
        out += f'<div class="abs" style="left:{x + i * size * 1.5}px;top:{y}px;width:{size}px;height:{size}px;border-radius:50%;background:{color};animation:{anim}"></div>'
    return out

def page(body, w=1080, h=1350, cls=''):
    return f'<section class="page {cls}" style="width:{w}px;height:{h}px">{body}</section>'

def cover_from_feed(feed_body, bg):
    return doc('capa', FONTS, CSS, f'<section class="page" style="width:1080px;height:1920px;background:{bg}"><div class="abs" style="left:0;top:285px;width:1080px;height:1350px;overflow:hidden">{feed_body}</div></section>', 1080, 1920)

def piece(**kw):
    kw.setdefault('brand', 'Retrozap')
    return add(kw)


def notif(nome, txt, hora, y, t, icon_name='speech-balloon'):
    return f'''<div class="abs" style="left:70px;width:940px;top:{y}px;background:var(--acai);border:3px solid var(--linha);border-radius:36px;padding:22px 30px;display:flex;gap:24px;align-items:center;{at(t,'rise', .35)}">
      <div style="flex:none;width:78px;height:78px;border-radius:22px;background:var(--areia);display:flex;align-items:center;justify-content:center">{icon(icon_name, 64)}</div>
      <div style="flex:1;min-width:0"><div style="display:flex;justify-content:space-between;font-size:26px;color:var(--neblina);font-weight:700"><span>Turma do Churras</span><span>{hora}</span></div>
      <div style="font-size:38px;margin-top:4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis"><b>{nome}:</b> {txt}</div></div></div>'''

FIM_GRUPO = lambda t: f'''<div class="abs" style="left:0;right:0;top:470px;display:flex;justify-content:center;{at(t + .1,'pop')}">{assinatura(700)}</div>
      <div class="abs t" style="left:0;right:0;top:760px;text-align:center;font-size:96px;{at(t + .4,'rise')}">e o seu grupo?</div>
      <div class="abs" style="left:0;right:0;top:920px;text-align:center;{at(t + .8,'rise')}"><span class="tag" style="background:var(--manga);color:var(--noite);border-color:var(--manga);font-size:36px">1º grupo grátis</span></div>
      <div class="foot" style="top:1080px;font-size:40px;{at(t + 1.0,'fade')}">retrozap.com.br</div>'''


# =====================================================================================
# S03 · 23–29/11/2026
# =====================================================================================
CSS += """
@keyframes knob{0%{transform:translateX(0)}100%{transform:translateX(var(--kx,74px))}}
@keyframes blinkk{0%,100%{opacity:1}50%{opacity:.3}}
.note{background:#FFF4E0;color:var(--noite);border-radius:30px;box-shadow:0 30px 60px rgba(0,0,0,.35);
  background-image:repeating-linear-gradient(transparent 0 78px,#E9D9BC 78px 81px)}
.ck{flex:none;width:58px;height:58px;border-radius:16px;border:5px solid var(--noite);display:flex;align-items:center;justify-content:center;font:800 40px/1 'Bricolage Grotesque'}
.esc{display:inline-block;color:var(--chiclete);font-weight:700;transform:rotate(-1.5deg)}
.lbl{display:inline-block;font-family:'DM Mono',monospace;font-weight:500;border-radius:14px;padding:12px 24px}
"""

SIM = '<span class="sim">simulação · nomes de exemplo</span>'

def fim(t, frase='e o seu grupo?', top=470):
    """Encerramento dos reels do S03 (sem preço e sem '1º grupo grátis' na arte)."""
    return f'''<div class="abs" style="left:0;right:0;top:{top}px;display:flex;justify-content:center;{at(t + .1,'pop')}">{assinatura(700)}</div>
      <div class="abs t" style="left:90px;right:90px;top:{top + 290}px;text-align:center;font-size:88px;{at(t + .4,'rise')}">{frase}</div>
      <div class="foot" style="top:{top + 640}px;font-size:42px;{at(t + .9,'fade')}">retrozap.com.br</div>'''

def chat_head(sub='Lu, Caio, Pedrão, Bia, Rafa, você'):
    return f'''<div style="height:110px;background:var(--noite);color:var(--areia);display:flex;align-items:center;gap:18px;padding:0 26px">
      <div style="width:70px;height:70px;border-radius:50%;background:var(--manga);display:flex;align-items:center;justify-content:center">{icon('hamburger', 50)}</div>
      <div><div style="font:800 34px/1.1 'Bricolage Grotesque'">Turma do Churras</div><div style="font-size:22px;color:var(--neblina)">{sub}</div></div></div>'''

def toggle(t_on, cor='var(--manga)', kx=74, stuck=False):
    """Chave liga/desliga desenhada pela marca (não copia interface de terceiros)."""
    k = (f'animation:knob .45s cubic-bezier(.2,.8,.2,1) {t_on:.2f}s 1 both,blinkk .7s linear {t_on + .5:.2f}s 4' if stuck
         else f'animation:knob .4s cubic-bezier(.34,1.56,.64,1) {t_on:.2f}s 1 both')
    on = '' if stuck else f'<div style="position:absolute;inset:0;border-radius:48px;background:{cor};opacity:0;animation:fade .25s linear {t_on:.2f}s 1 both"></div>'
    return (f'<div style="position:relative;flex:none;width:170px;height:96px;border-radius:48px;background:var(--linha)">{on}'
            f'<div style="position:absolute;left:10px;top:10px;width:76px;height:76px;border-radius:50%;background:var(--areia);box-shadow:0 4px 10px rgba(0,0,0,.3);--kx:{kx}px;{k}"></div></div>')

def toggle_static(on=True, cor='var(--manga)', half=False):
    x = 37 if half else (74 if on else 0)
    return (f'<div style="position:relative;flex:none;width:170px;height:96px;border-radius:48px;background:{cor if on and not half else "var(--linha)"}">'
            f'<div style="position:absolute;left:{10 + x}px;top:10px;width:76px;height:76px;border-radius:50%;background:var(--areia)"></div></div>')

# =====================================================================================
# R-R8 · Reel trend "ligar/desligar" · Modo dezembro ativado no grupo (seg, Noite)
# =====================================================================================
LINHAS_DEZ = [
    ('party-popper', 'Amigo secreto', 'var(--manga)', False, None),
    ('sparkles', 'Figurinha de Natal', 'var(--piscina)', False, None),
    ('incoming-envelope', 'Lista de presentes com link', 'var(--chiclete)', False, None),
    ('spiral-calendar-pad', 'Confra marcada', 'var(--goiaba)', True, 'em votação desde outubro'),
    ('marca', 'Retrospectiva do grupo', 'var(--manga)', False, None),
]


SIM = '<span class="sim">simulação · nomes de exemplo</span>'
EXEMPLO = '<span class="sim">dados de exemplo · Turma do Churras</span>'

def fim(t, frase='e o seu grupo?', top=470):
    """Encerramento dos reels (sem preço na arte)."""
    return f'''<div class="abs" style="left:0;right:0;top:{top}px;display:flex;justify-content:center;{at(t + .1,'pop')}">{assinatura(700)}</div>
      <div class="abs t" style="left:90px;right:90px;top:{top + 290}px;text-align:center;font-size:88px;{at(t + .4,'rise')}">{frase}</div>
      <div class="foot" style="top:{top + 640}px;font-size:42px;{at(t + .9,'fade')}">retrozap.com.br</div>'''

def chat_head(sub='Lu, Caio, Pedrão, Bia, Rafa, você'):
    return f'''<div style="height:110px;background:var(--noite);color:var(--areia);display:flex;align-items:center;gap:18px;padding:0 26px">
      <div style="width:70px;height:70px;border-radius:50%;background:var(--manga);display:flex;align-items:center;justify-content:center">{icon('hamburger', 50)}</div>
      <div><div style="font:800 34px/1.1 'Bricolage Grotesque'">Turma do Churras</div><div style="font-size:22px;color:var(--neblina)">{sub}</div></div></div>'''

# =====================================================================================
# S05 · 08–14/12/2026 · Retrospectiva 2026 no centro, sem preço em nenhuma peça (Gui, rodada 18)
# =====================================================================================
END_RG = C.PACKS / 'S04' / 'retrozap' / 'carrosseis' / 'R-C10-6.png'   # card final aprovado (grupo)
END_RC = C.PACKS / 'S04' / 'retrozap' / 'carrosseis' / 'R-C12-5.png'   # card final aprovado (casal)

def SC(tl, a, z):
    return tl.scene(max(0, a - .04), z, fin=False, fout=False)

CSS += """
.bingo{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.bingo .c{background:var(--areia);color:var(--noite);border-radius:22px;height:208px;padding:16px 14px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;text-align:center;font-weight:700;font-size:25px;line-height:1.15}
.bingo .c.x{background:var(--manga)}
.ticket{background:var(--areia);color:var(--noite);border-radius:26px;position:relative;box-shadow:0 30px 60px rgba(0,0,0,.35)}
.ticket::after{content:'';position:absolute;left:0;right:0;bottom:-18px;height:36px;background:radial-gradient(circle at 18px 0,transparent 17px,var(--areia) 18px) repeat-x;background-size:36px 36px}
.flux{background:var(--acai);border:3px solid var(--linha);border-radius:26px;padding:22px 28px;font-weight:700;font-size:36px;line-height:1.2;text-align:center}
.flux.q{background:var(--manga);color:var(--noite);border-color:var(--manga)}
.seta{position:absolute;width:6px;background:var(--neblina);opacity:.7}
"""

# =====================================================================================
# S06 · 15–21/12/2026 · pós-lançamento (09/12): retrospectiva do grupo e de casal no centro, sem preço em nenhuma peça.
# Ter 15/12 já tem o R-R21 (S05) no feed: o S06 começa na qua 16/12 com carrossel (C, R, C, R, C, R).
# Fora: bingo, cerimônia (reprovados no S05), "contra o Brasil" (R-L5), reações, antes × depois, fantasma, tagarela, bom dia.
# =====================================================================================
END_RG = C.PACKS / 'S04' / 'retrozap' / 'carrosseis' / 'R-C10-6.png'
END_RC = C.PACKS / 'S04' / 'retrozap' / 'carrosseis' / 'R-C12-5.png'

def icard(ic, size, bg='var(--areia)', casa='grupo', r=0, pad=.18):
    s = int(size * (1 + 2 * pad))
    return f'<div style="width:{s}px;height:{s}px;border-radius:{int(s * .26)}px;background:{bg};display:flex;align-items:center;justify-content:center;transform:rotate({r}deg)">{icon(ic, size, casa)}</div>'

# -------------------------------------------------------------------------------------
# R-C17 · Carrossel (qua 16/12) · 5 tipos de grupo. O seu é qual?
# -------------------------------------------------------------------------------------
TIPOS_G = [('dotted-line-face', 'O arquivo vivo', 'Ninguém fala. Ninguém sai.', 'Última mensagem: um "parabéns" de agosto.'),
           ('smiling-face-with-smiling-eyes-and-three-hearts', 'O só figurinha', '300 figurinhas por mês, 2 frases completas.', 'Responder com texto é quase ofensa.'),
           ('clipboard', 'A central de avisos', 'Link, horário e "ok". Só.', 'Alguém sempre responde "ok" pra mensagem errada.'),
           ('crescent-moon', 'O da madrugada', 'Dorme o dia todo. Acorda à meia-noite.', 'O assunto mais sério chega às 2h14.'),
           ('fire', 'O que vive', 'Uma mensagem a cada 4 minutos.', 'Tem até tema da semana e regra de figurinha.')]

def r_c17():
    ics = ''.join(f'<div class="abs" style="left:{x}px;top:{y}px">{icard(ic, 120, "var(--areia)", r=r)}</div>' for (ic, *_), (x, y, r) in zip(TIPOS_G, [(90, 700, -6), (400, 760, 4), (710, 690, -3), (240, 990, 5), (560, 1010, -5)]))
    pages = [page(f'''
      <div class="abs" style="inset:0;background:var(--chiclete)"></div>
      <div class="abs mono" style="left:80px;top:70px;font-size:28px;letter-spacing:.08em;color:var(--noite)">5 TIPOS · ARRASTA</div>
      <div class="abs t" style="left:80px;top:140px;width:920px;font-size:130px;color:var(--noite)">5 tipos de grupo. O seu é qual?</div>{ics}''')]
    for i, (ic, nome, frase, sinal) in enumerate(TIPOS_G):
        bg = 'var(--noite)' if i % 2 == 0 else 'var(--acai2)'
        pages.append(page(f'''
          <div class="abs" style="inset:0;background:{bg}"></div>
          <div class="abs mono" style="left:80px;top:70px;font-size:28px;letter-spacing:.08em;color:var(--neblina)">TIPO {i + 1} DE 5</div>
          <div class="abs" style="left:80px;top:170px">{icard(ic, 230, "var(--manga)" if i % 2 else "var(--areia)", r=(-1) ** i * 4)}</div>
          <div class="abs t" style="left:80px;top:560px;width:920px;font-size:118px">{nome}</div>
          <div class="abs" style="left:80px;top:{720 if len(nome) < 16 else 840}px;width:900px;font-size:52px;font-weight:700;color:var(--manga)">{frase}</div>
          <div class="abs" style="left:80px;top:1010px;width:920px;background:var(--acai);border:3px solid var(--linha);border-radius:26px;padding:26px 32px;font-size:38px;line-height:1.3">
            <span class="mono" style="font-size:26px;letter-spacing:.08em;color:var(--neblina)">SINAL CLÁSSICO</span><br>{sinal}</div>'''))
    pages.append(page(f'''
      <div class="abs" style="inset:0;background:var(--manga)"></div>
      <div class="abs t" style="left:80px;top:110px;width:920px;font-size:120px;color:var(--noite)">E o seu, é qual?</div>
      <div class="abs" style="left:80px;top:440px;width:900px;font-size:48px;font-weight:700;line-height:1.35;color:var(--noite)">Manda no grupo e deixa cada um votar. A retrospectiva do ano mostra quem tinha razão.</div>
      <div class="abs" style="left:80px;top:800px;display:flex;gap:24px">{''.join(icard(t[0], 110, 'var(--noite)') for t in TIPOS_G)}</div>
      <div class="abs" style="left:80px;top:1120px">{assinatura(360, inv=True)}</div>'''))
    pages.append(C.endcard(END_RG))
    piece(id='R-C17', fmt='carrossel', day=2, slot='12h30', title='5 tipos de grupo. O seu é qual?', kind='engajamento', w=1080, h=1350,
          html=doc('R-C17', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('5 tipos de grupo. O seu é qual? 📱\n'
                   'O arquivo vivo, o só figurinha, a central de avisos, o da madrugada e o que vive.\n\n'
                   'Manda no grupo e deixa cada um votar 👇\n'
                   'A retrospectiva do seu grupo: retrozap.com.br\n#retrozap #grupodewhatsapp #amigos #familia #retrospectiva2026'),
          notes='Tipologia de grupos (identidade), sem repetir os tipos de pessoa das últimas 4 semanas (fantasma, tagarela, podcaster, bom dia). Capa Chiclete para não encostar no Areia do R-R21 nem no Noite do R-R22 na grade. Só ícones oficiais. Sem preço. Card final = CTA aprovado do S04 (R-C10-6). Motivo de envio: votação no grupo.')

# -------------------------------------------------------------------------------------
# R-R22 · Reel MEME (qui 17/12) · Todo grupo tem um arquivista
# -------------------------------------------------------------------------------------
def r_r22():
    T = 15.0; tl = TL(T)
    s0 = f'''<div {SC(tl, 0, 2.8)}>
      <div class="abs" style="inset:0;background:var(--noite)"></div>
      <div class="abs t" style="left:90px;top:520px;width:900px;font-size:118px;{at(.05,'rise')}">Todo grupo tem <span class="hl">um arquivista.</span></div>
      <div class="abs" style="left:90px;top:1000px;{at(.7,'pop')}">{icard('camera-with-flash', 200, r=-5)}</div>
    </div>'''
    cores = ['var(--manga)', 'var(--chiclete)', 'var(--piscina)', 'var(--goiaba)', 'var(--uva)', 'var(--areia)']
    tiles = ''.join(f'<div style="height:150px;border-radius:12px;background:{cores[k % 6]};opacity:.9;{at(3.0 + k * .05,"pop",.25)}"></div>' for k in range(24))
    s1 = f'''<div {SC(tl, 2.8, 6.6)}>
      <div class="abs" style="inset:0;background:var(--acai2)"></div>
      <div class="abs t" style="left:90px;top:270px;width:900px;font-size:76px;{at(2.85,'fade')}">A galeria dele:</div>
      <div class="abs" style="left:90px;top:400px;width:900px;display:grid;grid-template-columns:repeat(4,1fr);gap:12px">{tiles}</div>
      <div class="abs" style="left:90px;top:1380px;{at(4.6,'stamp')}"><span class="lbl" style="background:var(--manga);color:var(--noite);font-size:56px">1.204 prints do grupo</span></div>
    </div>'''
    prt = (f'<div style="display:flex;justify-content:flex-end;margin:10px 22px;{at(9.0,"pop",.4)}"><div style="width:420px;background:#fff;border-radius:22px;padding:12px;box-shadow:0 2px 0 rgba(0,0,0,.08)">'
           f'<div style="background:#ECE5DA;border-radius:14px;padding:14px 16px;font:500 26px/1.3 \'DM Sans\';color:#111"><b style="color:#C2185B">Lu</b><br>eu levo a sobremesa esse ano, prometo<div style="text-align:right;font-size:20px;opacity:.55">14/03 · 22:41</div></div></div></div>')
    tela = (f'<div style="position:absolute;inset:0;background:#F3EDE2">{chat_head()}<div style="padding-top:18px">'
            f'<div style="{at(6.9,"rise",.3)}">{C.bubble("quem ficou de levar a sobremesa?", nome="Caio", hora="19:02", fs=34)}</div>'
            f'<div style="{at(7.7,"rise",.3)}">{C.bubble("eu NUNCA disse isso", nome="Lu", hora="19:03", fs=34)}</div>'
            f'{prt}<div style="{at(10.4,"rise",.3)}">{C.bubble("👀", nome="Pedrão", hora="19:04", fs=40)}</div></div></div>')
    s2 = f'''<div {SC(tl, 6.6, 12.0)}>
      <div class="abs" style="inset:0;background:var(--acai2)"></div>
      <div class="abs t" style="left:90px;top:250px;width:900px;font-size:66px;{at(6.65,'fade')}">Em dezembro, ele vira testemunha:</div>
      <div class="abs" style="left:150px;top:420px">{C.phone(tela, 780, 980, screen='#F3EDE2', frame='#0B0414', status_color='#1A0B2E', hora='19:04')}</div>
    </div>'''
    s3 = f'<div {SC(tl, 12.0, T)}><div class="abs" style="inset:0;background:var(--noite)"></div>{fim(12.0, "Marca o arquivista.")}</div>'
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{s1}{s2}{s3}</section>'
    mini = ''.join(f'<div style="height:110px;border-radius:10px;background:{cores[k % 6]}"></div>' for k in range(12))
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--noite)">
      <div class="abs t" style="left:80px;top:80px;width:920px;font-size:104px">Todo grupo tem <span class="hl">um arquivista.</span></div>
      <div class="abs" style="left:80px;top:420px;width:560px;display:grid;grid-template-columns:repeat(4,1fr);gap:10px;transform:rotate(-3deg)">{mini}</div>
      <div class="abs" style="left:700px;top:440px">{icard('camera-with-flash', 170, r=6)}</div>
      <div class="abs" style="left:80px;top:900px"><span class="lbl" style="background:var(--manga);color:var(--noite);font-size:52px">1.204 prints do grupo</span></div>
      <div class="abs" style="left:80px;top:1010px;width:920px;font-size:42px;font-weight:700;color:var(--neblina)">"eu NUNCA disse isso" → print de 14/03, 22:41.</div></div>'''
    piece(id='R-R22', fmt='reel', day=3, slot='19h45', title='Meme: todo grupo tem um arquivista (o que tira print de tudo)', total=T, poster=.6, kind='meme',
          music='S05/retrozap/reels/R-R19.mp4',
          html=doc('R-R22', FONTS, CSS + C.REC_CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, 'var(--noite)'),
          caption=('Todo grupo tem um arquivista. 📸\n'
                   '1.204 prints na galeria. Em dezembro, quando alguém diz "eu NUNCA disse isso", ele aparece com a prova: 14/03, 22:41.\n\n'
                   'Marca o arquivista do seu grupo 👇\n'
                   'A retrospectiva do seu grupo: retrozap.com.br\n#retrozap #grupodewhatsapp #amigos #meme #print'),
          notes='Meme "todo grupo tem um…" com tipo novo (o arquivista, que tira print de tudo); não repete fantasma, tagarela, podcaster nem rei do kkkk. Conversa genérica sem etiqueta na tela (pedido do Gui de 04/12: "simulação"/"exemplo" são palavras proibidas na tela; nomes e números seguem fictícios, da Turma do Churras). Música de banco do R-R19 aprovado (S05), saída suave. Sem preço e sem promessa de função do produto.')

# -------------------------------------------------------------------------------------
# R-C18 · Carrossel CASAL (sex 18/12) · Natal na família de quem?
# -------------------------------------------------------------------------------------
JEITOS = [('two-hearts', 'Revezamento.', 'Um ano na família de cada um. Simples, até alguém esquecer de quem foi o ano passado.'),
          ('house-buildings', 'Dia 24 numa, dia 25 na outra.', 'Duas ceias, dois almoços, zero cochilo.'),
          ('house-with-garden', 'Ceia em casa, todo mundo convidado.', 'Coragem nível máximo. E muita cadeira emprestada.'),
          ('mobile-phone-with-rightwards-arrow-at-left', 'Cada um na sua, chamada à meia-noite.', 'Vale pra quem mora longe. Brinde pela tela.')]

def r_c18():
    pages = [page(f'''
      <div class="abs mono" style="left:80px;top:70px;font-size:28px;letter-spacing:.08em;color:var(--cereja)">CASAL · DEZEMBRO</div>
      <div class="abs t" style="left:80px;top:140px;width:920px;font-size:132px">Natal na família <span class="hl">de quem?</span></div>
      <div class="abs" style="left:80px;top:600px;width:900px;font-size:48px;font-weight:700;line-height:1.35">4 jeitos que os casais resolvem. E um jeito de acabar com a discussão.</div>
      <div class="abs" style="left:640px;top:860px">{icard('revolving-hearts', 230, 'var(--rosa1)', 'casal', r=6)}</div>
      <div class="abs" style="left:80px;top:1150px">{assinatura(330, 'casal')}</div>''', cls='casal')]
    for i, (ic, t, sub) in enumerate(JEITOS):
        pages.append(page(f'''
          <div class="abs mono" style="left:80px;top:70px;font-size:28px;letter-spacing:.08em;color:var(--cereja)">JEITO {i + 1} DE 4</div>
          <div class="abs" style="left:80px;top:170px">{icard(ic, 200, 'var(--rosa1)', 'casal', r=(-1) ** i * 4)}</div>
          <div class="abs t" style="left:80px;top:540px;width:920px;font-size:{110 if len(t) < 20 else 92}px">{t}</div>
          <div class="abs" style="left:80px;top:{720 if len(t) < 20 else 880}px;width:900px;font-size:48px;font-weight:700;line-height:1.35;color:var(--vinho2)">{sub}</div>''', cls='casal'))
    tela = (f'<div style="position:absolute;inset:0;background:#FFF8F4"><div style="height:110px;background:var(--vinho);color:#fff;display:flex;align-items:center;gap:18px;padding:0 26px">'
            f'<div style="width:70px;height:70px;border-radius:50%;background:var(--rosa1);display:flex;align-items:center;justify-content:center">{icon("two-hearts", 50, "casal")}</div>'
            f'<div style="font:800 34px/1.1 \'Bricolage Grotesque\'">Dani & Cris</div></div><div style="padding-top:20px">'
            + C.bubble('esse ano é na sua mãe, né?', nome='Dani', hora='20:10', fs=34)
            + C.bubble('foi ano passado 🙃', me=True, hora='20:11', bg_me='#FFD6E2', fs=34)
            + C.bubble('tem como provar?', nome='Dani', hora='20:11', fs=34)
            + C.bubble('a conversa prova.', me=True, hora='20:12', bg_me='#FFD6E2', fs=34) + '</div></div>')
    pages.append(page(f'''
      <div class="abs t" style="left:80px;top:80px;width:920px;font-size:88px">O jeito 1 tem um problema:</div>
      <div class="abs" style="left:190px;top:270px;transform:scale(.78);transform-origin:top left">{C.phone(tela, 900, 1100, screen='#FFF8F4', frame='#3A0A1C', status_color='#5E0B2B', hora='20:12')}</div>
      <div class="abs" style="left:80px;top:1180px;font-size:40px;font-weight:700;color:var(--cereja)">A conversa de vocês lembra de tudo.</div>''', cls='casal'))
    pages.append(C.endcard(END_RC))
    piece(id='R-C18', fmt='carrossel', day=4, slot='12h30', title='Casal: Natal na família de quem? (4 jeitos)', kind='engajamento', w=1080, h=1350,
          html=doc('R-C18', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('Natal na família de quem? 🎄❤️\n'
                   'Revezamento, dia 24 numa e 25 na outra, ceia em casa com todo mundo ou chamada à meia-noite. Qual é o de vocês?\n\n'
                   'Manda pro seu amor e decide antes do dia 24 👇\n'
                   'A retrospectiva de vocês dois: retrozap.com.br\n#retrozap #casal #natal #amor #retrospectiva2026'),
          notes='Casa Casal (Creme + Cereja/Vinho, sem roxo). Tema novo para o casal (não repete "te amo", recibo do amor, apostas nem "chegou?"). Conversa fictícia de Dani & Cris, sem etiqueta na tela (pedido do Gui de 04/12). Ícones oficiais da casa casal. Sem preço. Card final = CTA casal aprovado do S04 (R-C12-5). Motivo de envio: mandar pro parceiro e decidir.')

# -------------------------------------------------------------------------------------
# R-R23 · Reel TREND (sáb 19/12) · Descreve o seu grupo em 3 ícones
# -------------------------------------------------------------------------------------
TRES = [('Grupo da família', ['camera-with-flash', 'heart-hands', 'birthday-cake'], 'foto · "amém" · aniversário', 'var(--goiaba)'),
        ('Grupo dos amigos', ['clinking-beer-mugs', 'ghost', 'speaker-with-three-sound-waves'], 'saideira · sumido · áudio', 'var(--manga)'),
        ('Grupo da firma', ['briefcase', 'clipboard', 'eyes'], 'reunião · planilha · visualizou', 'var(--piscina)'),
        ('Casal', ['two-hearts', 'slice-of-pizza', 'crescent-moon'], 'amor · pizza · "vou dormir"', 'var(--chiclete)')]

def r_r23():
    T = 15.0; tl = TL(T)
    s0 = f'''<div {SC(tl, 0, 2.4)}>
      <div class="abs" style="inset:0;background:var(--acai2)"></div>
      <div class="abs t" style="left:90px;top:540px;width:900px;font-size:120px;{at(.05,'rise')}">Descreve o seu grupo em <span class="hl">3 ícones.</span></div>
    </div>'''
    sc = ''
    for k, (nome, ics, leg, cor) in enumerate(TRES):
        a, z = 2.4 + k * 2.6, 2.4 + (k + 1) * 2.6
        casa = 'casal' if nome == 'Casal' else 'grupo'
        sc += f'''<div {SC(tl, a, z)}>
          <div class="abs" style="inset:0;background:{cor}"></div>
          <div class="abs t" style="left:90px;top:360px;width:900px;font-size:110px;color:var(--noite);{at(a + .05,'fade')}">{nome}:</div>
          <div class="abs" style="left:90px;top:640px;width:900px;display:flex;justify-content:space-between">{''.join(f'<div style="{at(a + .35 + j * .4,"pop")}">{icard(ic, 200, "var(--areia)", casa, r=(-1) ** j * 5)}</div>' for j, ic in enumerate(ics))}</div>
          <div class="abs mono" style="left:90px;top:1080px;width:900px;font-size:44px;font-weight:500;color:var(--noite);{at(a + 1.6,'fade')}">{leg}</div>
        </div>'''
    e = 2.4 + 4 * 2.6
    s9 = f'''<div {SC(tl, e, T)}><div class="abs" style="inset:0;background:var(--noite)"></div>
      <div class="abs t" style="left:90px;top:300px;width:900px;font-size:76px;{at(e + .05,'rise')}">Manda os 3 do seu nos comentários.</div>
      {fim(e + .3, "e o seu grupo?", top=620)}</div>'''
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{sc}{s9}</section>'
    rows = ''.join(f'<div style="display:flex;align-items:center;justify-content:space-between;padding:18px 0;border-bottom:3px solid var(--linha)"><span class="t" style="font-size:52px">{n}</span>'
                   f'<span style="display:flex;gap:14px">{"".join(icard(ic, 74, c, "casal" if n == "Casal" else "grupo") for ic in ics)}</span></div>' for n, ics, l, c in TRES)
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--acai2)">
      <div class="abs t" style="left:80px;top:80px;width:920px;font-size:100px">Descreve o seu grupo em <span class="hl">3 ícones.</span></div>
      <div class="abs" style="left:80px;top:470px;width:920px">{rows}</div></div>'''
    piece(id='R-R23', fmt='reel', day=5, slot='19h45', title='Trend: descreve o seu grupo em 3 ícones', total=T, poster=.45, kind='trend',
          music='S05/retrozap/reels/R-R20.mp4',
          html=doc('R-R23', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, 'var(--acai2)'),
          caption=('Descreve o seu grupo em 3 ícones. 📱\n'
                   'Família: foto, "amém", aniversário. Amigos: saideira, sumido, áudio. Firma: reunião, planilha, visualizou.\n\n'
                   'Manda os 3 do seu grupo nos comentários (e manda o reel no grupo pra eles conferirem) 👇\n'
                   'A retrospectiva do seu grupo: retrozap.com.br\n#retrozap #grupodewhatsapp #amigos #familia #trend'),
          notes='Trend "descreve X em 3 emojis", feito só com os ícones oficiais do Retrozap (nenhum emoji de terceiros na arte). Uma cor da marca por grupo (Goiaba, Manga, Piscina, Chiclete). Música de banco do R-R20 aprovado (S05), saída suave. Sem preço. Motivo de envio: comentário com os 3 ícones do próprio grupo.')

# -------------------------------------------------------------------------------------
# R-C19 · Carrossel (dom 20/12) · 6 mensagens de fim de ano pro grupo, pra preencher
# -------------------------------------------------------------------------------------
MSGS_FIM = ['2026 foi o ano em que a gente ________. Que 2027 tenha mais ________.',
            'Obrigado, ________, por sempre lembrar o aniversário de todo mundo.',
            'Prometo responder em menos de ____ dias em 2027.',
            'Meta do grupo pra 2027: tirar do papel ________.',
            'Melhor momento do grupo em 2026: ________. Ninguém esquece.',
            'Feliz ano novo pra quem fez esse grupo existir: ________.']

def r_c19():
    pages = [page(f'''
      <div class="abs" style="inset:0;background:var(--manga)"></div>
      <div class="abs mono" style="left:80px;top:70px;font-size:28px;letter-spacing:.08em;color:var(--noite)">FIM DE ANO · 6 MODELOS</div>
      <div class="abs t" style="left:80px;top:140px;width:920px;font-size:118px;color:var(--noite)">Mensagem de fim de ano pro grupo.</div>
      <div class="abs t" style="left:80px;top:560px;width:920px;font-size:72px;color:var(--acai)">Pra preencher, não pra copiar.</div>
      <div class="abs note" style="left:120px;top:780px;width:840px;padding:44px 50px;transform:rotate(-2.5deg)"><div class="t" style="font-size:58px;line-height:1.3">2026 foi o ano em que a gente ________.</div></div>''')]
    for i, m in enumerate(MSGS_FIM):
        pages.append(page(f'''
          <div class="abs mono" style="left:80px;top:70px;font-size:28px;letter-spacing:.08em;color:var(--neblina)">MODELO {i + 1} DE 6</div>
          <div class="abs note" style="left:80px;top:220px;width:920px;height:654px;padding:22px 60px;transform:rotate({(-1) ** i * 1.5}deg)">
            <div class="t" style="font-size:66px;line-height:81px;letter-spacing:-.02em">{m}</div>
            <div class="abs mono" style="right:60px;top:526px;font-size:36px;line-height:81px">— assinado: __________</div></div>
          <div class="abs" style="left:{780 if i % 2 else 80}px;top:930px">{icard(['party-popper', 'heart-hands', 'speech-balloon', 'rocket', 'camera-with-flash', 'sparkles'][i], 110, 'var(--manga)', r=(-1) ** i * 6)}</div>
          <div class="abs" style="left:80px;top:1170px;font-size:42px;font-weight:700;color:var(--manga)">Tira print, preenche e manda no grupo.</div>'''))
    pages.append(C.endcard(END_RG))
    piece(id='R-C19', fmt='carrossel', day=6, slot='12h30', title='6 mensagens de fim de ano pro grupo (pra preencher)', kind='utilidade', w=1080, h=1350,
          html=doc('R-C19', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('Mensagem de fim de ano pro grupo: pra preencher, não pra copiar. ✍️\n'
                   '"2026 foi o ano em que a gente ____." "Prometo responder em menos de __ dias em 2027." 6 modelos pra completar com a história de vocês.\n\n'
                   'Salva, preenche e manda no grupo 👇\n'
                   'A retrospectiva do seu grupo: retrozap.com.br\n#retrozap #grupodewhatsapp #fimdeano #anonovo #amigos'),
          notes='Utilidade de fim de ano (modelos com lacunas), no bloco de notas da marca (Areia pautado). Capa Manga entre o Noite do R-R23 e o Piscina do R-R24 na grade. Sem preço. Card final = CTA aprovado do S04 (R-C10-6). Motivo de envio: preencher e mandar no grupo.')

# -------------------------------------------------------------------------------------
# R-R24 · Reel MEME (seg 21/12) · O grupo quando é foto × quando é a vaquinha da ceia
# -------------------------------------------------------------------------------------
def r_r24():
    T = 15.0; tl = TL(T)
    reacoes = ['que lindoooo', 'a cara do pai', '❤️❤️❤️', 'meu Deus que fofura', 'manda mais', 'tô chorando']
    fl = ''.join(f'<div style="{at(1.6 + k * .45,"rise",.3)}">{C.bubble(r, nome=n, hora="10:0" + str(k), fs=34)}</div>' for k, (r, n) in enumerate(zip(reacoes, ['Bia', 'Lu', 'Rafa', 'Caio', 'Bia', 'Lu'])))
    tela1 = f'<div style="position:absolute;inset:0;background:#F3EDE2">{chat_head()}<div style="padding-top:14px">{fl}</div></div>'
    s1 = f'''<div {SC(tl, 0, 6.4)}>
      <div class="abs" style="inset:0;background:var(--piscina)"></div>
      <div class="abs t" style="left:90px;top:250px;width:900px;font-size:76px;color:var(--noite);{at(.05,'fade')}">Quando alguém manda foto do bebê:</div>
      <div class="abs" style="left:150px;top:440px">{C.phone(tela1, 780, 940, screen='#F3EDE2', frame='#0B0414', status_color='#1A0B2E', hora='10:05')}</div>
      <div class="abs" style="left:90px;top:1430px;{at(4.6,'stamp')}"><span class="lbl" style="background:var(--noite);color:var(--manga);font-size:52px">32 respostas em 5 min</span></div>
    </div>'''
    tela2 = (f'<div style="position:absolute;inset:0;background:#F3EDE2">{chat_head()}<div style="padding-top:14px">'
             f'<div style="{at(6.8,"rise",.3)}">{C.bubble("gente, falta a parte de 6 pessoas na vaquinha da ceia 🙏", me=True, hora="18:30", bg_me="#FFE3A3", fs=34)}</div>'
             f'<div style="text-align:right;margin:6px 30px;font:500 26px/1 \'DM Sans\';color:#777;{at(8.0,"fade")}">visto por 14</div>'
             f'<div style="text-align:center;margin-top:120px;font:700 30px/1 \'DM Sans\';color:#999;{at(9.4,"fade")}">… silêncio …</div></div></div>')
    s2 = f'''<div {SC(tl, 6.4, 12.0)}>
      <div class="abs" style="inset:0;background:#2A2433"></div>
      <div class="abs t" style="left:90px;top:250px;width:900px;font-size:76px;color:var(--neblina);{at(6.45,'fade')}">Quando alguém pede a vaquinha:</div>
      <div class="abs" style="left:150px;top:440px">{C.phone(tela2, 780, 940, screen='#F3EDE2', frame='#0B0414', status_color='#1A0B2E', hora='18:31')}</div>
      <div class="abs" style="left:90px;top:1400px;{at(9.8,'pop')}">{icard('turtle', 120, 'var(--neblina)')}</div>
    </div>'''
    s3 = f'<div {SC(tl, 12.0, T)}><div class="abs" style="inset:0;background:var(--noite)"></div>{fim(12.0, "Marca quem ainda não pagou.")}</div>'
    body = f'<section class="page" style="width:1080px;height:1920px">{s1}{s2}{s3}</section>'
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--noite);color:var(--piscina)">
      <div class="abs" style="left:0;top:700px;width:1080px;height:650px;background:#2A2433"></div>
      <div class="abs t" style="left:80px;top:80px;width:920px;font-size:84px">Foto do bebê no grupo:</div>
      <div class="abs t" style="left:80px;top:300px;width:920px;font-size:170px">32</div>
      <div class="abs" style="left:80px;top:490px;font-size:46px;font-weight:700">respostas em 5 minutos</div>
      <div class="abs t" style="left:80px;top:770px;width:920px;font-size:84px;color:var(--neblina)">A vaquinha da ceia:</div>
      <div class="abs t" style="left:80px;top:990px;width:920px;font-size:120px;color:var(--areia)">visto por 14.</div>
      <div class="abs" style="left:800px;top:1130px">{icard('turtle', 110, 'var(--neblina)')}</div></div>'''
    piece(id='R-R24', fmt='reel', day=7, slot='19h45', title='Meme: o grupo quando é foto do bebê × quando é a vaquinha da ceia', total=T, poster=.62, kind='meme',
          music='S05/retrozap/reels/R-R21.mp4',
          html=doc('R-R24', FONTS, CSS + C.REC_CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, 'var(--noite)'),
          caption=('Foto do bebê no grupo: 32 respostas em 5 minutos. 👶\n'
                   'A vaquinha da ceia: "visto por 14". E silêncio.\n\n'
                   'Manda no grupo da ceia e marca quem ainda não pagou 👇\n'
                   'A retrospectiva do seu grupo: retrozap.com.br\n#retrozap #grupodewhatsapp #natal #ceia #meme'),
          notes='Meme de contraste (comportamento de grupo) com tema novo: a vaquinha da ceia. Conversa genérica e fictícia, sem etiqueta na tela (pedido do Gui de 04/12). Sem afirmar que a retrospectiva mede visualizações (não mede). Capa escura (Noite × cinza, número em Piscina) porque a coluna da esquerda da grade já tinha Creme e Areia. Música de banco do R-R21 aprovado (S05), saída suave. Sem preço.')

# -------------------------------------------------------------------------------------
# Stories (1 sequência de 3 por dia, 12h, sem adesivo): Frase pro grupo (layout aprovado no S05)
# -------------------------------------------------------------------------------------
FRASES6 = [
    (1, 'grupo', 'Todo grupo tem quem pergunta "que horas é a ceia?" três vezes no mesmo dia.', 'spiral-calendar-pad', 'Marca quem pergunta no seu.'),
    (2, 'casal', 'Casal em dezembro: "o que você quer de presente?" "Nada." (Era alguma coisa.)', 'face-with-pleading-eyes', 'Manda pro seu amor. E fala o que você quer.'),
    (3, 'grupo', 'O grupo da família em dezembro tem mais figurinha que mensagem.', 'sparkles', 'Quem manda mais figurinha no seu?'),
    (4, 'grupo', 'Todo grupo tem alguém que muda o nome do grupo em dezembro.', 'label', 'Qual é o nome do seu agora?'),
    (5, 'casal', 'Casal: "chego em 10 minutos" é uma unidade de medida, não de tempo.', 'hot-beverage', 'Manda pra quem diz "10 minutos".'),
    (6, 'grupo', 'Todo grupo tem quem manda a localização da festa, e mesmo assim alguém liga perguntando.', 'house-with-garden', 'Marca quem liga.'),
    (7, 'grupo', 'Todo grupo tem quem guarda o "feliz ano novo" pra mandar às 00h00 em ponto.', 'party-popper', 'Marca o pontual do seu grupo.'),
]

def r_stories():
    for n, (d, casa, frase, ic, prompt) in enumerate(FRASES6):
        sid = f'R-S{37 + n}'
        cs = casa == 'casal'
        bg = 'var(--creme)' if cs else 'var(--noite)'
        fg = 'var(--vinho)' if cs else 'var(--areia)'
        acc = 'var(--cereja)' if cs else 'var(--manga)'
        tk_bg = '#fff' if cs else 'var(--areia)'
        fs1 = 84 if len(frase) < 60 else (74 if len(frase) < 80 else 66)
        f1 = f'''<section class="page {'casal' if cs else ''}" style="width:1080px;height:1920px;background:{bg}">
          <div class="abs" style="left:90px;top:320px;width:880px;background:{tk_bg};color:{'var(--vinho)' if cs else 'var(--noite)'};border-radius:26px;padding:46px 50px 70px;transform:rotate(-2deg);box-shadow:0 30px 60px rgba(0,0,0,.3)">
            <div style="display:flex;justify-content:space-between;align-items:center"><span class="mono" style="font-size:26px;letter-spacing:.06em">{'CASAL' if cs else 'GRUPO'} · {C.DIAS[d].upper()}</span>
              <div style="width:110px;height:110px;border-radius:28px;background:{acc};display:flex;align-items:center;justify-content:center">{icon(ic, 84, casa)}</div></div>
            <div style="border-top:4px dashed {'var(--clinha)' if cs else 'var(--neblina)'};margin:28px 0"></div>
            <div class="t" style="font-size:{fs1}px;line-height:1.02">{frase}</div></div>
          <div class="abs" style="left:90px;top:1380px;font-size:46px;font-weight:700;color:{acc}">Tira print e manda {'pro seu amor' if cs else 'no grupo'}.</div>
          <div class="abs" style="left:90px;top:1480px">{assinatura(260, casa)}</div></section>'''
        f2 = f'''<section class="page {'casal' if cs else ''}" style="width:1080px;height:1920px;background:{bg};color:{fg}">
          <div class="abs t" style="left:90px;top:330px;width:900px;font-size:{76 if len(frase) < 80 else 68}px">{frase}</div>
          <div class="abs" style="left:90px;top:880px;width:320px;height:320px;border-radius:80px;background:{acc};display:flex;align-items:center;justify-content:center;transform:rotate(-4deg)">{icon(ic, 240, casa)}</div>
          <div class="abs t" style="left:90px;top:1300px;width:900px;font-size:70px;color:{acc}">{prompt}</div>
          <div class="abs" style="left:90px;top:1520px">{assinatura(240, casa)}</div></section>'''
        if cs:
            f3 = f'''<section class="page casal" style="width:1080px;height:1920px;background:var(--creme);color:var(--vinho)">
              <div class="abs" style="left:90px;top:300px">{assinatura(300, 'casal')}</div>
              <div class="abs t" style="left:90px;top:430px;width:900px;font-size:110px">A retrospectiva de <span class="hl">vocês dois.</span></div>
              <div class="abs" style="left:90px;top:860px;width:900px;font-size:46px;font-weight:700;line-height:1.5">✓ Troféus do casal, feitos da conversa<br>✓ Quem manda mais, quem responde mais rápido<br>✓ Nada sai do seu celular</div>
              <div class="abs" style="left:90px;top:1360px;width:900px;height:140px;border-radius:30px;background:var(--cereja);color:#fff;display:flex;align-items:center;justify-content:center;font:800 56px/1 'Bricolage Grotesque'">Fazer a de vocês →</div>
              <div class="abs mono" style="left:0;right:0;top:1550px;text-align:center;font-size:38px">retrozap.com.br</div></section>'''
        else:
            f3 = f'''<section class="page" style="width:1080px;height:1920px;background:var(--noite);color:var(--areia)">
              <div class="abs" style="left:90px;top:300px">{assinatura(300)}</div>
              <div class="abs t" style="left:90px;top:430px;width:900px;font-size:110px">A retrospectiva do seu grupo do WhatsApp.</div>
              <div class="abs" style="left:90px;top:900px;width:900px;font-size:46px;font-weight:700;line-height:1.5">✓ Um troféu pra cada um, feito da conversa do ano<br>✓ Quem fala mais, quem some, quem manda áudio<br>✓ Nada sai do seu celular</div>
              <div class="abs" style="left:90px;top:1360px;width:900px;height:140px;border-radius:30px;background:var(--manga);color:var(--noite);display:flex;align-items:center;justify-content:center;font:800 56px/1 'Bricolage Grotesque'">Fazer a do meu grupo →</div>
              <div class="abs mono" style="left:0;right:0;top:1550px;text-align:center;font-size:38px">retrozap.com.br</div></section>'''
        piece(id=sid, fmt='story', day=d, slot='12h', title=f'Frase pro grupo: {frase} · sequência de 3', w=1080, h=1920, frames=3,
              html=doc(sid, FONTS, CSS, f1 + f2 + f3, 1080, 1920), caption='(story, sem legenda; postar os 3 quadros em sequência, no mesmo horário)', sticker='', kind='story',
              notes=f'Sequência de 3 sem adesivo (layout aprovado no S05): frase em bilhete → pergunta de marcação → CTA ({casa}, mesmo quadro aprovado). Frase nova, sem repetir as das últimas 4 semanas. Sem preço. Motivo de envio: print no grupo.')

def build():
    r_c17(); r_r22(); r_c18(); r_r23(); r_c19(); r_r24(); r_stories()

build()

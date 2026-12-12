"""Retrozap · Pack Semanal 07 (22–29/12). Bricolage Grotesque 800 / DM Sans / DM Mono.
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


# =====================================================================================
# S07 · 22–29/12/2026 · semana do Natal e véspera do Réveillon. Oferta = a do lançamento aprovado (09/12):
# "Comece grátis" (o primeiro grupo é grátis; a retrospectiva do casal é gratuita). Sem preço em nenhuma peça.
# Sequência do feed: S06 terminou com reel (R-R24, seg 21/12, capa escura) → S07 começa com carrossel claro.
# Fora (últimas 4 semanas e reprovados): bingo, cerimônia, contra o Brasil, reações, antes × depois, fantasma, tagarela,
# bom dia, arquivista, vaquinha, tipos de grupo, 3 ícones, Natal na família de quem, mensagens pra preencher, apostas do casal.
# =====================================================================================
END_RG = AR / 'endcards' / 'R-LC-GRUPO-10-semnum.png'   # CTA aprovado no lançamento (09/12, R-LC-GRUPO-10), só sem o contador "10/10"
END_RC = AR / 'endcards' / 'R-LC-CASAL-09-semnum.png'   # CTA casal aprovado no lançamento (09/12, R-LC-CASAL-09), só sem o contador "9/9"
CTA_G = 'Comece grátis: retrozap.com.br (o primeiro grupo é grátis)'
CTA_C = 'Comece grátis: retrozap.com.br (a retrospectiva do casal é gratuita)'

CSS += """
.tier{display:flex;align-items:stretch;gap:0;border-radius:24px;overflow:hidden;background:var(--acai)}

.tier .l{flex:none;width:170px;display:flex;align-items:center;justify-content:center;font:800 96px/1 'Bricolage Grotesque';color:var(--noite)}

.tier .i{flex:1;padding:34px 32px;font-weight:700;font-size:46px;line-height:1.25;display:flex;align-items:center}
.ab{display:flex;align-items:center;gap:30px;border-radius:34px;padding:34px 40px;font-weight:700;font-size:52px;line-height:1.15}
.ab .k{flex:none;width:96px;height:96px;border-radius:26px;display:flex;align-items:center;justify-content:center;font:800 60px/1 'Bricolage Grotesque'}
"""

def num_tag(txt, casal=False):
    c = 'var(--cereja)' if casal else 'var(--neblina)'
    return f'<div class="abs mono" style="left:80px;top:70px;font-size:28px;letter-spacing:.08em;color:{c}">{txt}</div>'

# -------------------------------------------------------------------------------------
# R-C20 · Carrossel CASAL (ter 22/12) · 5 presentes de última hora que cabem no celular
# -------------------------------------------------------------------------------------
PRESENTES = [('headphone', 'A playlist do ano de vocês.', 'Uma música por mês de 2026. A de março vai dar briga.'),
             ('love-letter', 'Um print que você guardou.', 'Aquela mensagem que você nunca apagou. Manda de novo, com um "lembra?".'),
             ('frame-with-picture', '12 fotos, uma por mês.', 'Junta num álbum só. Vale foto torta e foto de comida.'),
             ('spiral-calendar-pad', 'Um vale-programa pra 2027.', '"Vale um dia inteiro sem celular." (Esse é o difícil.)'),
             ('revolving-hearts', 'A retrospectiva de vocês dois.', 'Os troféus do casal, feitos da conversa do ano. E é grátis.')]

def r_c20():
    pages = [page(f'''
      {num_tag('CASAL · ÚLTIMA HORA', True)}
      <div class="abs t" style="left:80px;top:140px;width:920px;font-size:124px">5 presentes de última hora <span class="hl">que cabem no celular.</span></div>
      <div class="abs" style="left:80px;top:720px;width:620px;font-size:46px;font-weight:700;line-height:1.35;color:var(--vinho2)">Faltam 2 dias. Nenhum precisa de frete.</div>
      <div class="abs" style="left:700px;top:690px">{icard('love-letter', 190, 'var(--rosa1)', 'casal', r=7)}</div>
      <div class="abs" style="left:80px;top:1150px">{assinatura(330, 'casal')}</div>''', cls='casal')]
    for i, (ic, t, sub) in enumerate(PRESENTES):
        pages.append(page(f'''
          {num_tag(f'PRESENTE {i + 1} DE 5', True)}
          <div class="abs" style="left:80px;top:170px">{icard(ic, 200, 'var(--rosa1)' if i % 2 == 0 else 'var(--pessego)', 'casal', r=(-1) ** i * 4)}</div>
          <div class="abs t" style="left:80px;top:540px;width:920px;font-size:{104 if len(t) < 26 else 92}px">{t}</div>
          <div class="abs" style="left:80px;top:{820 if len(t) < 26 else 920}px;width:900px;font-size:48px;font-weight:700;line-height:1.35;color:var(--vinho2)">{sub}</div>''', cls='casal'))
    pages.append(C.endcard(END_RC))
    piece(id='R-C20', fmt='carrossel', day=1, slot='12h30', title='Casal: 5 presentes de última hora que cabem no celular', kind='utilidade', w=1080, h=1350,
          html=doc('R-C20', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('5 presentes de última hora que cabem no celular. 🎁❤️\n'
                   'A playlist do ano de vocês, um print que você guardou, 12 fotos (uma por mês), um vale-programa pra 2027 e a retrospectiva de vocês dois.\n\n'
                   'Manda pro seu amor como indireta (ou salva pra copiar a ideia) 👇\n'
                   f'{CTA_C}\n#retrozap #casal #presentedenatal #natal #retrospectiva2026'),
          notes='Utilidade de casal (Casa Casal: Creme + Cereja/Vinho, sem roxo), capa clara depois do R-R24 escuro (21/12). Tema novo: presente de última hora; não repete "o que você quer de presente? Nada." (R-S38), que era piada de frase. Card final = CTA casal aprovado no lançamento (R-LC-CASAL-09, 09/12: "Comece grátis", "A retrospectiva do casal é gratuita"). Só ícones oficiais da casa casal. Sem preço. Motivo de envio: indireta pro parceiro.')

# -------------------------------------------------------------------------------------
# R-R25 · Reel MEME (qua 23/12) · A lista da ceia no grupo: 7 levam gelo, ninguém leva o prato principal
# -------------------------------------------------------------------------------------
def r_r25():
    T = 15.0; tl = TL(T)
    s0 = f'''<div {SC(tl, 0, 2.6)}>
      <div class="abs" style="inset:0;background:var(--noite)"></div>
      <div class="abs t" style="left:90px;top:520px;width:900px;font-size:112px;{at(.05,'rise')}">A lista da ceia <span class="hl">no grupo:</span></div>
      <div class="abs" style="left:90px;top:960px;{at(.6,'pop')}">{icard('clipboard', 200, r=-5)}</div>
    </div>'''
    itens = [('Lu', 'gelo'), ('Caio', 'gelo'), ('Pedrão', 'gelo e refri'), ('Bia', 'gelo'), ('Rafa', 'guardanapo'), ('Dona Cida', 'gelo'), ('você', 'gelo 🙃')]
    linhas = ''.join(f'<div style="display:flex;gap:16px;align-items:baseline;padding:10px 0;border-bottom:2px solid #E9D9BC;{at(3.2 + k * .62,"rise",.3)}">'
                     f'<span class="mono" style="font-size:30px;width:46px">{k + 1}.</span><span style="font-size:38px"><b>{n}:</b> {it}</span></div>' for k, (n, it) in enumerate(itens))
    nota = (f'<div style="background:#F3EDE2;position:absolute;inset:0">{chat_head()}<div style="padding:26px 34px;color:#111">'
            f'<div style="font:800 40px/1.1 \'Bricolage Grotesque\';margin-bottom:12px">CEIA DIA 24 · quem leva o quê</div>{linhas}</div></div>')
    s1 = f'''<div {SC(tl, 2.6, 8.6)}>
      <div class="abs" style="inset:0;background:var(--acai2)"></div>
      <div class="abs" style="left:150px;top:300px">{C.phone(nota, 780, 900, screen='#F3EDE2', frame='#0B0414', status_color='#1A0B2E', hora='18:12')}</div>
      <div class="abs" style="left:90px;top:1420px;{at(7.4,'stamp')}"><span class="lbl" style="background:var(--manga);color:var(--noite);font-size:56px">6 sacos de gelo</span></div>
    </div>'''
    s2 = f'''<div {SC(tl, 8.6, 12.0)}>
      <div class="abs" style="inset:0;background:var(--noite)"></div>
      <div class="abs t" style="left:90px;top:420px;width:900px;font-size:92px;{at(8.65,'rise')}">Prato principal:</div>
      <div class="abs t" style="left:90px;top:640px;width:900px;font-size:150px;color:var(--chiclete);{at(9.3,'stamp')}">ninguém.</div>
      <div class="abs" style="left:90px;top:1000px;width:900px;font-size:48px;font-weight:700;color:var(--neblina);{at(10.2,'fade')}">E a ceia é amanhã.</div>
    </div>'''
    s3 = f'<div {SC(tl, 12.0, T)}><div class="abs" style="inset:0;background:var(--noite)"></div>{fim(12.0, "Marca quem vai levar gelo.")}</div>'
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{s1}{s2}{s3}</section>'
    lst = ''.join(f'<div style="display:flex;gap:14px;padding:6px 0;border-bottom:2px solid #E9D9BC"><span class="mono" style="font-size:26px;width:38px">{k + 1}.</span><span style="font-size:32px"><b>{n}:</b> {it}</span></div>' for k, (n, it) in enumerate(itens[:5]))
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--noite)">
      <div class="abs t" style="left:80px;top:80px;width:920px;font-size:100px">A lista da ceia <span class="hl">no grupo:</span></div>
      <div class="abs note" style="left:120px;top:400px;width:600px;padding:30px 40px;transform:rotate(-3deg)">{lst}</div>
      <div class="abs" style="left:760px;top:430px">{icard('clipboard', 160, r=6)}</div>
      <div class="abs" style="left:80px;top:1010px"><span class="lbl" style="background:var(--chiclete);color:var(--noite);font-size:54px">prato principal: ninguém.</span></div></div>'''
    piece(id='R-R25', fmt='reel', day=2, slot='19h45', title='Meme: a lista da ceia no grupo (todo mundo leva gelo)', total=T, poster=.4, kind='meme',
          music='S06/retrozap/reels/R-R22.mp4',
          html=doc('R-R25', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, 'var(--noite)'),
          caption=('A lista da ceia no grupo: 🧊\n'
                   'Lu, gelo. Caio, gelo. Pedrão, gelo e refri. Bia, gelo. Prato principal: ninguém. E a ceia é amanhã.\n\n'
                   'Manda no grupo da ceia antes que seja tarde (e marca quem vai levar gelo) 👇\n'
                   f'{CTA_G}\n#retrozap #grupodewhatsapp #natal #ceia #meme'),
          notes='Meme de identidade (lista colaborativa da ceia), piada nova: todos escolhem o item mais fácil. Não repete a vaquinha (R-R24, dinheiro) nem "que horas é a ceia?" (R-S37). Conversa fictícia da Turma do Churras, sem etiqueta na tela. Capa escura (Noite) entre o R-C20 Creme e o R-C21 claro. Música de banco do R-R22 aprovado (S06), saída suave. Sem preço; legenda com "Comece grátis" do lançamento aprovado.')

# -------------------------------------------------------------------------------------
# R-C21 · Carrossel (qui 24/12) · Jogo da ceia: quem mandou essa mensagem?
# -------------------------------------------------------------------------------------
REGRAS = [('speaking-head-in-silhouette', 'Alguém lê em voz alta.', 'Uma mensagem do grupo da família, sem dizer quem mandou.'),
          ('eyes', 'A mesa chuta quem foi.', 'Vale apontar. Não vale olhar o celular.'),
          ('medalha-1', 'Acertou, ganha 1 ponto.', 'Se quem mandou negar, vale ponto dobrado.'),
          ('scroll', 'Rodada bônus: o áudio.', 'Toca 5 segundos de um áudio. Quem adivinha primeiro leva 2 pontos.'),
          ('party-popper', 'Quem fizer mais pontos…', '…escolhe quem lava a louça.')]

def r_c21():
    pages = [page(f'''
      <div class="abs" style="inset:0;background:var(--areia)"></div>
      <div class="abs mono" style="left:80px;top:70px;font-size:28px;letter-spacing:.08em;color:var(--acai)">JOGO DA CEIA · HOJE À NOITE</div>
      <div class="abs t" style="left:80px;top:140px;width:920px;font-size:128px;color:var(--noite)">Quem mandou <span style="color:var(--chiclete)">essa mensagem?</span></div>
      <div class="abs" style="left:80px;top:620px;width:900px;font-size:46px;font-weight:700;line-height:1.35;color:var(--acai)">Um jogo pra ceia que só precisa do grupo da família.</div>
      <div class="abs ticket" style="left:120px;top:860px;width:760px;padding:34px 40px;transform:rotate(-2deg)"><div style="font-size:40px;line-height:1.3">"alguém sabe se o pavê leva bolacha ou biscoito"</div><div class="mono" style="font-size:28px;margin-top:14px;opacity:.6">— ??? · 14:02</div></div>''')]
    for i, (ic, t, sub) in enumerate(REGRAS):
        bg = 'var(--noite)' if i % 2 == 0 else 'var(--acai2)'
        pages.append(page(f'''
          <div class="abs" style="inset:0;background:{bg}"></div>
          {num_tag(f'REGRA {i + 1} DE 5')}
          <div class="abs" style="left:80px;top:170px">{icard(ic, 210, 'var(--manga)' if i % 2 else 'var(--areia)', r=(-1) ** i * 4)}</div>
          <div class="abs t" style="left:80px;top:560px;width:920px;font-size:{110 if len(t) < 24 else 96}px">{t}</div>
          <div class="abs" style="left:80px;top:{830 if len(t) < 24 else 930}px;width:900px;font-size:50px;font-weight:700;line-height:1.3;color:var(--manga)">{sub}</div>'''))
    pages.append(C.endcard(END_RG))
    piece(id='R-C21', fmt='carrossel', day=3, slot='12h30', title='Jogo da ceia: quem mandou essa mensagem?', kind='utilidade', w=1080, h=1350,
          html=doc('R-C21', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('Jogo pra ceia de hoje: quem mandou essa mensagem? 🎄📱\n'
                   'Alguém lê uma mensagem do grupo da família em voz alta, a mesa chuta quem foi. Rodada bônus: 5 segundos de áudio. Quem fizer mais pontos escolhe quem lava a louça.\n\n'
                   'Salva e manda no grupo da família pra jogar hoje à noite 👇\n'
                   f'{CTA_G}\n#retrozap #natal #ceiadenatal #brincadeira #familia'),
          notes='Utilidade do dia 24 (brincadeira para a ceia com o próprio grupo). Capa clara (Areia) entre dois reels escuros. A mensagem da capa é fictícia e genérica, sem etiqueta. Card final = CTA aprovado do lançamento (R-LC-GRUPO-10, "Comece grátis", "O primeiro grupo é grátis"). Sem preço. Motivo de envio: jogar na ceia com o grupo.')

# -------------------------------------------------------------------------------------
# R-R26 · Reel TREND (sex 25/12) · Expectativa × realidade: o "Feliz Natal" no grupo da família
# -------------------------------------------------------------------------------------
def r_r26():
    T = 15.0; tl = TL(T)
    s0 = f'''<div {SC(tl, 0, 4.4)}>
      <div class="abs" style="inset:0;background:var(--acai2)"></div>
      <div class="abs mono" style="left:90px;top:300px;font-size:40px;letter-spacing:.1em;color:var(--manga);{at(.05,'fade')}">EXPECTATIVA</div>
      <div class="abs t" style="left:90px;top:380px;width:900px;font-size:96px;{at(.2,'rise')}">25/12, no grupo:</div>
      <div class="abs ticket" style="left:120px;top:760px;width:840px;padding:44px 48px;transform:rotate(-2deg);{at(1.2,'pop')}">
        <div style="font-size:46px;line-height:1.35">"Feliz Natal, turma. Obrigado por mais um ano juntos. Amo vocês."</div>
        <div class="mono" style="font-size:28px;margin-top:16px;opacity:.6">— uma mensagem. 40 corações.</div></div>
    </div>'''
    msgs = [('Lu', 'Feliz Natal'), ('Pedrão', 'FELIZ NATAL'), ('Bia', 'feliz natal!!'), ('Caio', 'Feliz Natal 🎄'), ('Rafa', 'Feliz Natal'), ('Lu', 'Feliz Natal (de novo, não sei se foi)')]
    fl = ''.join(f'<div style="{at(5.0 + k * .38,"rise",.25)}">{C.bubble(t, nome=n, hora="08:0" + str(k), fs=32)}</div>' for k, (n, t) in enumerate(msgs))
    tela = f'<div style="position:absolute;inset:0;background:#F3EDE2">{chat_head()}<div style="padding-top:10px">{fl}</div></div>'
    s1 = f'''<div {SC(tl, 4.4, 12.0)}>
      <div class="abs" style="inset:0;background:var(--noite)"></div>
      <div class="abs mono" style="left:90px;top:190px;font-size:40px;letter-spacing:.1em;color:var(--chiclete);{at(4.45,'fade')}">REALIDADE</div>
      <div class="abs" style="left:150px;top:290px">{C.phone(tela, 780, 980, screen='#F3EDE2', frame='#0B0414', status_color='#1A0B2E', hora='08:06')}</div>
      <div class="abs" style="left:90px;top:1330px;{at(8.0,'stamp')}"><span class="lbl" style="background:var(--manga);color:var(--noite);font-size:52px">47 "feliz natal" até 9h</span></div>
      <div class="abs" style="left:90px;top:1470px;{at(9.4,'stamp')}"><span class="lbl" style="background:var(--chiclete);color:var(--noite);font-size:46px">+ 1 áudio de 4 min do Pedrão</span></div>
    </div>'''
    s3 = f'<div {SC(tl, 12.0, T)}><div class="abs" style="inset:0;background:var(--noite)"></div>{fim(12.0, "Feliz Natal pro seu grupo.")}</div>'
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{s1}{s3}</section>'
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--acai2)">
      <div class="abs" style="left:0;top:675px;width:1080px;height:675px;background:var(--noite)"></div>
      <div class="abs mono" style="left:80px;top:90px;font-size:34px;letter-spacing:.1em;color:var(--manga)">EXPECTATIVA</div>
      <div class="abs t" style="left:80px;top:160px;width:920px;font-size:76px;line-height:1.05">"Feliz Natal, turma. Amo vocês." ❤️ ×40</div>
      <div class="abs mono" style="left:80px;top:760px;font-size:34px;letter-spacing:.1em;color:var(--chiclete)">REALIDADE</div>
      <div class="abs t" style="left:80px;top:830px;width:920px;font-size:120px">47 "feliz natal" até 9h.</div>
      <div class="abs" style="left:820px;top:1130px">{icard('speaker-with-three-sound-waves', 100, 'var(--chiclete)', r=6)}</div></div>'''
    piece(id='R-R26', fmt='reel', day=4, slot='19h45', title='Trend expectativa × realidade: o "Feliz Natal" no grupo', total=T, poster=.55, kind='trend',
          music='S06/retrozap/reels/R-R23.mp4',
          html=doc('R-R26', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, 'var(--acai2)'),
          caption=('Expectativa: uma mensagem linda de Natal no grupo. 🎄\n'
                   'Realidade: 47 "feliz natal" até as 9h, alguém mandando de novo porque não sabe se foi, e um áudio de 4 minutos.\n\n'
                   'Manda no grupo (vai ser o 48º, mas vale) 👇\n'
                   f'{CTA_G}\n#retrozap #natal #feliznatal #grupodewhatsapp #trend'),
          notes='Trend "expectativa × realidade" no dia 25. Tema novo: a enxurrada de "feliz natal" de manhã (não repete o "feliz Natal copiado de outro grupo" do R-S34, que era sobre cópia, nem o "feliz ano novo às 00h00" do R-S43). Conversa fictícia e genérica, sem etiqueta. Capa escura (Açaí + Noite). Música de banco do R-R23 aprovado (S06). Sem preço; legenda com "Comece grátis" do lançamento.')

# -------------------------------------------------------------------------------------
# R-C22 · Carrossel (sáb 26/12) · A semana entre o Natal e o Réveillon: 5 coisas pra fazer no grupo
# -------------------------------------------------------------------------------------
IDEIAS = [('spiral-calendar-pad', 'Fechar o Réveillon.', 'Uma enquete com 3 opções e prazo até amanhã. Quem não votar, aceita.'),
          ('camera-with-flash', 'Eleger a foto oficial do ano.', 'Cada um manda 1. Vale a mais torta.'),
          ('microphone', 'Escolher o áudio do ano.', 'Aquele que ninguém esquece. Toca de novo no grupo.'),
          ('marca', 'Fazer a retrospectiva do grupo.', 'Um troféu pra cada um, feito da conversa do ano. O primeiro grupo é grátis.'),
          ('rocket', 'Marcar o 1º encontro de 2027.', 'Data no grupo antes de dia 31. Senão vira março.')]

def r_c22():
    pages = [page(f'''
      <div class="abs" style="inset:0;background:var(--piscina)"></div>
      <div class="abs mono" style="left:80px;top:70px;font-size:28px;letter-spacing:.08em;color:var(--noite)">26/12 A 31/12 · ARRASTA</div>
      <div class="abs t" style="left:80px;top:140px;width:920px;font-size:118px;color:var(--noite)">A semana entre o Natal e o Réveillon:</div>
      <div class="abs t" style="left:80px;top:610px;width:920px;font-size:84px;color:var(--acai)">5 coisas pra fazer no grupo.</div>
      <div class="abs" style="left:80px;top:900px;display:flex;gap:22px">{''.join(icard(t[0], 110, 'var(--areia)', r=(-1) ** k * 5) for k, t in enumerate(IDEIAS))}</div>''')]
    for i, (ic, t, sub) in enumerate(IDEIAS):
        bg = 'var(--noite)' if i % 2 == 0 else 'var(--acai2)'
        pages.append(page(f'''
          <div class="abs" style="inset:0;background:{bg}"></div>
          {num_tag(f'{i + 1} DE 5')}
          <div class="abs" style="left:80px;top:170px">{icard(ic, 210, 'var(--piscina)' if i % 2 else 'var(--areia)', r=(-1) ** i * 4)}</div>
          <div class="abs t" style="left:80px;top:560px;width:920px;font-size:{108 if len(t) < 24 else 94}px">{t}</div>
          <div class="abs" style="left:80px;top:{830 if len(t) < 24 else 930}px;width:900px;font-size:50px;font-weight:700;line-height:1.3;color:var(--piscina)">{sub}</div>'''))
    pages.append(C.endcard(END_RG))
    piece(id='R-C22', fmt='carrossel', day=5, slot='12h30', title='Entre o Natal e o Réveillon: 5 coisas pra fazer no grupo', kind='utilidade', w=1080, h=1350,
          html=doc('R-C22', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('A semana entre o Natal e o Réveillon: 5 coisas pra fazer no grupo. 📅\n'
                   'Fechar o Réveillon (com prazo), eleger a foto oficial do ano, escolher o áudio do ano, fazer a retrospectiva do grupo e marcar o 1º encontro de 2027.\n\n'
                   'Manda no grupo e começa pela enquete 👇\n'
                   f'{CTA_G}\n#retrozap #grupodewhatsapp #reveillon #fimdeano #amigos'),
          notes='Utilidade da "semana morta" (26 a 31/12), checklist para o grupo. Capa Piscina (clara) entre o R-R26 escuro e o R-R27 escuro. Não repete o bolão 2027 (R-C15) nem as mensagens pra preencher (R-C19). Item 4 usa só o que o lançamento aprovado diz ("um troféu pra cada um", "o primeiro grupo é grátis"). Card final = CTA do lançamento (R-LC-GRUPO-10). Sem preço. Motivo de envio: organizar o grupo.')

# -------------------------------------------------------------------------------------
# R-R27 · Reel TREND (dom 27/12) · Tier list das mensagens de fim de ano no grupo
# -------------------------------------------------------------------------------------
TIERS = [('S', 'var(--manga)', 'Áudio de 3 min chorando, às 00h04.'),
         ('A', 'var(--goiaba)', 'Textão com foto antiga do grupo.'),
         ('B', 'var(--piscina)', '"Feliz ano novo, família!" com nome de todo mundo.'),
         ('C', 'var(--uva)', 'Figurinha de fogos. Só.'),
         ('D', 'var(--neblina)', 'Corrente copiada com "repassa pra 10 grupos".')]

def r_r27():
    T = 15.0; tl = TL(T)
    s0 = f'''<div {SC(tl, 0, 2.6)}>
      <div class="abs" style="inset:0;background:var(--noite)"></div>
      <div class="abs t" style="left:90px;top:500px;width:900px;font-size:112px;{at(.05,'rise')}">Tier list: mensagens de <span class="hl">fim de ano</span> no grupo.</div>
    </div>'''
    rows = ''.join(f'<div class="tier" style="margin-bottom:24px;{at(3.0 + (4 - k) * 1.3,"slideL")}"><div class="l" style="background:{c}">{l}</div><div class="i">{t}</div></div>'
                   for k, (l, c, t) in enumerate(TIERS))
    s1 = f'''<div {SC(tl, 2.6, 11.4)}>
      <div class="abs" style="inset:0;background:var(--acai2)"></div>
      <div class="abs" style="left:70px;top:300px;width:940px">{rows}</div>
      <div class="abs" style="left:90px;top:1400px;width:900px;font-size:44px;font-weight:700;color:var(--neblina);{at(9.8,'fade')}">E você, manda qual?</div>
    </div>'''
    s3 = f'<div {SC(tl, 11.4, T)}><div class="abs" style="inset:0;background:var(--noite)"></div>{fim(11.4, "Diz o seu tier nos comentários.")}</div>'
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{s1}{s3}</section>'
    rows_c = ''.join(f'<div class="tier" style="margin-bottom:14px"><div class="l" style="background:{c};width:120px;font-size:64px">{l}</div><div class="i" style="font-size:32px;padding:16px 22px">{t}</div></div>' for l, c, t in TIERS)
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--noite)">
      <div class="abs t" style="left:80px;top:70px;width:920px;font-size:84px">Tier list: mensagens de <span class="hl">fim de ano.</span></div>
      <div class="abs" style="left:80px;top:360px;width:920px">{rows_c}</div></div>'''
    piece(id='R-R27', fmt='reel', day=6, slot='19h45', title='Trend tier list: as mensagens de fim de ano no grupo', total=T, poster=.62, kind='trend',
          music='S06/retrozap/reels/R-R24.mp4',
          html=doc('R-R27', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, 'var(--noite)'),
          caption=('Tier list das mensagens de fim de ano no grupo. 🏆\n'
                   'S: áudio de 3 minutos chorando às 00h04. A: textão com foto antiga. B: "feliz ano novo" com o nome de todo mundo. C: figurinha de fogos. D: corrente copiada.\n\n'
                   'Manda no grupo e cada um diz em que tier tá 👇\n'
                   f'{CTA_G}\n#retrozap #grupodewhatsapp #anonovo #tierlist #trend'),
          notes='Trend "tier list" (formato do Playbook), só com tipografia e cores da marca. Tema novo: tipos de mensagem de fim de ano (não repete o "feliz ano novo às 00h00" do R-S43 nem as mensagens pra preencher do R-C19). Capa escura (Noite) entre R-C22 Piscina e R-C23 Creme. Música de banco do R-R24 aprovado (S06). Sem preço; legenda com "Comece grátis".')

# -------------------------------------------------------------------------------------
# R-C23 · Carrossel CASAL (seg 28/12) · Quiz do casal 2026: quem disse isso?
# -------------------------------------------------------------------------------------
FRASES_C = [('"Tô saindo." (Ainda não tinha saído do banho.)', 'face-with-tears-of-joy'),
            ('"Escolhe você o filme." (E recusou os 6.)', 'clapper-board'),
            ('"Não tô com fome." (Comeu metade da pizza do outro.)', 'slice-of-pizza'),
            ('"Vou dormir cedo hoje." (2h14, ainda mandando vídeo.)', 'crescent-moon'),
            ('"Tanto faz onde a gente passa o Réveillon." (Não fazia.)', 'party-popper')]

def r_c23():
    pages = [page(f'''
      {num_tag('CASAL · QUIZ DE FIM DE ANO', True)}
      <div class="abs t" style="left:80px;top:140px;width:920px;font-size:130px">Quiz do casal 2026: <span class="hl">quem disse isso?</span></div>
      <div class="abs" style="left:80px;top:620px;width:900px;font-size:46px;font-weight:700;line-height:1.35;color:var(--vinho2)">5 frases. Cada um responde no seu celular, sem olhar o do outro. Depois comparem.</div>
      <div class="abs" style="left:80px;top:930px;display:flex;gap:26px">{icard('two-hearts', 130, 'var(--rosa1)', 'casal', r=-5)}{icard('right-pointing-magnifying-glass', 130, 'var(--pessego)', 'casal', r=4)}</div>
      <div class="abs" style="left:620px;top:1180px">{assinatura(330, 'casal')}</div>''', cls='casal')]
    for i, (f, ic) in enumerate(FRASES_C):
        pages.append(page(f'''
          {num_tag(f'FRASE {i + 1} DE 5', True)}
          <div class="abs" style="left:80px;top:170px">{icard(ic, 170, 'var(--rosa1)' if i % 2 == 0 else 'var(--pessego)', 'casal', r=(-1) ** i * 4)}</div>
          <div class="abs t" style="left:80px;top:460px;width:920px;font-size:{88 if len(f) < 50 else 78}px;line-height:1.02">{f}</div>
          <div class="abs" style="left:80px;top:1010px;width:920px;display:flex;gap:28px">
            <div class="ab" style="flex:1;background:var(--rosa1)"><div class="k" style="background:var(--cereja);color:#fff">A</div>Eu</div>
            <div class="ab" style="flex:1;background:var(--rosa1)"><div class="k" style="background:var(--vinho);color:#fff">B</div>Você</div></div>''', cls='casal'))
    pages.append(C.endcard(END_RC))
    piece(id='R-C23', fmt='carrossel', day=7, slot='12h30', title='Casal: quiz de 2026, quem disse isso? (5 frases)', kind='engajamento', w=1080, h=1350,
          html=doc('R-C23', FONTS, CSS, ''.join(pages), 1080, 1350),
          caption=('Quiz do casal 2026: quem disse isso? 💬❤️\n'
                   '"Tô saindo" (ainda no banho), "escolhe você o filme" (e recusou os 6), "não tô com fome" (comeu metade da pizza do outro)…\n\n'
                   'Manda pro seu amor, cada um responde sem olhar e depois comparem 👇\n'
                   f'{CTA_C}\n#retrozap #casal #quizdecasal #anonovo #retrospectiva2026'),
          notes='Engajamento de casal (Casa Casal), quiz "quem disse isso?" com respostas Eu × Você. Frases novas (não repete "tanto faz" do R-S16 como piada: aqui é sobre o Réveillon, e nenhuma das apostas do R-C8). Capa clara (Creme) entre dois reels escuros. Card final = CTA casal do lançamento (R-LC-CASAL-09). Sem preço. Motivo de envio: jogar com o parceiro.')

# -------------------------------------------------------------------------------------
# R-R28 · Reel MEME (ter 29/12) · O grupo tentando decidir o Réveillon
# -------------------------------------------------------------------------------------
def r_r28():
    T = 15.0; tl = TL(T)
    s0 = f'''<div {SC(tl, 0, 2.6)}>
      <div class="abs" style="inset:0;background:var(--noite)"></div>
      <div class="abs t" style="left:90px;top:500px;width:900px;font-size:108px;{at(.05,'rise')}">O grupo decidindo <span class="hl">onde vai ser o Réveillon:</span></div>
    </div>'''
    dias = [('01/12', '"bora fazer algo esse ano?"', '14 👍'), ('10/12', '"praia ou casa de alguém?"', '0 respostas'), ('18/12', '"faz uma enquete"', 'enquete criada'),
            ('26/12', 'enquete: praia 4 · casa 4 · tanto faz 4', 'empate'), ('29/12', '"então… onde vai ser?"', '41 mensagens, 0 decisões')]
    blocos = ''.join(f'<div style="display:flex;gap:26px;align-items:center;margin-bottom:40px;{at(3.0 + k * 1.45,"slideL")}">'
                     f'<span class="lbl" style="flex:none;background:{"var(--chiclete)" if k == 4 else "var(--manga)"};color:var(--noite);font-size:40px">{d}</span>'
                     f'<div class="flux" style="flex:1;text-align:left;font-size:44px;padding:30px 32px">{t}<div class="mono" style="font-size:32px;color:var(--neblina);margin-top:6px">{r}</div></div></div>' for k, (d, t, r) in enumerate(dias))
    s1 = f'''<div {SC(tl, 2.6, 11.6)}>
      <div class="abs" style="inset:0;background:var(--acai2)"></div>
      <div class="abs" style="left:70px;top:280px;width:940px">{blocos}</div>
    </div>'''
    s3 = f'<div {SC(tl, 11.6, T)}><div class="abs" style="inset:0;background:var(--noite)"></div>{fim(11.6, "Manda no grupo. Faltam 2 dias.")}</div>'
    body = f'<section class="page" style="width:1080px;height:1920px">{s0}{s1}{s3}</section>'
    cover = f'''<div class="page" style="width:1080px;height:1350px;background:var(--noite)">
      <div class="abs t" style="left:80px;top:80px;width:920px;font-size:96px">Onde vai ser <span class="hl">o Réveillon?</span></div>
      <div class="abs" style="left:80px;top:420px;width:920px;display:flex;flex-direction:column;gap:18px">
        <div class="flux" style="text-align:left">praia · 4 votos</div><div class="flux" style="text-align:left">casa de alguém · 4 votos</div><div class="flux" style="text-align:left">tanto faz · 4 votos</div></div>
      <div class="abs" style="left:80px;top:960px"><span class="lbl" style="background:var(--chiclete);color:var(--noite);font-size:50px">41 mensagens, 0 decisões</span></div></div>'''
    piece(id='R-R28', fmt='reel', day=8, slot='19h45', title='Meme: o grupo tentando decidir onde vai ser o Réveillon', total=T, poster=.7, kind='meme',
          music='S05/retrozap/reels/R-R19.mp4',
          html=doc('R-R28', FONTS, CSS + tl.style(), body, 1080, 1920, reel=True, total=T),
          cover=cover_from_feed(cover, 'var(--noite)'),
          caption=('O grupo decidindo onde vai ser o Réveillon: 🎆\n'
                   '01/12 "bora fazer algo?". 10/12 "praia ou casa?" (0 respostas). 18/12 "faz uma enquete". 26/12 empate triplo. 29/12: 41 mensagens, 0 decisões.\n\n'
                   'Manda no grupo e decide hoje (faltam 2 dias) 👇\n'
                   f'{CTA_G}\n#retrozap #grupodewhatsapp #reveillon #anonovo #meme'),
          notes='Meme de linha do tempo (o grupo que não decide). Piada nova: indecisão do Réveillon (a "confra em votação desde outubro" do R-R8 tem mais de 4 semanas e era outra piada). Conversa genérica sem nomes. Capa escura (Noite) fecha a semana. Música de banco do R-R19 aprovado (S05). Sem preço; legenda com "Comece grátis".')

# -------------------------------------------------------------------------------------
# Stories R-S44..R-S51 (1 sequência de 3 por dia, 12h, sem adesivo): "Isso ou aquilo de fim de ano" (enquete desenhada)
# Quadro 1: pergunta + A/B · Quadro 2: "responde no direct" + manda no grupo · Quadro 3: CTA "Comece grátis" (lançamento)
# -------------------------------------------------------------------------------------
ENQ = [(1, 'grupo', 'Ceia da família:', 'Dia 24 à noite', 'Almoço do dia 25', 'house-with-garden'),
       (2, 'casal', 'Natal a dois:', 'Pijama combinando', 'Nem pensar', 'two-hearts'),
       (3, 'grupo', 'Na mesa da ceia:', 'Celular liberado', 'Cesta de celulares', 'mobile-phone-with-rightwards-arrow-at-left'),
       (4, 'grupo', 'Sobra da ceia no dia 25:', 'Requenta tudo', 'Pede pizza', 'slice-of-pizza'),
       (5, 'casal', 'Réveillon a dois:', 'Praia lotada', 'Sofá e fogos pela janela', 'couch-and-lamp'),
       (6, 'grupo', 'Retrospectiva do grupo:', 'Revela hoje no grupo', 'Guarda pra revelar na virada', 'marca'),
       (7, 'grupo', 'Roupa da virada:', 'Branco, como sempre', 'Cor da sorte de 2027', 'sparkles'),
       (8, 'casal', 'Meia-noite:', 'Beijo primeiro', 'Mensagem pra família primeiro', 'heavy-black-heart')]

def r_stories():
    for n, (d, casa, perg, a, b, ic) in enumerate(ENQ):
        sid = f'R-S{44 + n}'
        cs = casa == 'casal'
        cls = 'casal' if cs else ''
        bg = 'var(--creme)' if cs else 'var(--noite)'
        fg = 'var(--vinho)' if cs else 'var(--areia)'
        acc = 'var(--cereja)' if cs else 'var(--manga)'
        box = 'var(--rosa1)' if cs else 'var(--acai)'
        kA, kB = ('var(--cereja)', 'var(--vinho)') if cs else ('var(--manga)', 'var(--chiclete)')
        kfg = '#fff' if cs else 'var(--noite)'
        opt = lambda k, t, kc: f'<div class="ab" style="background:{box};color:{fg}"><div class="k" style="background:{kc};color:{kfg}">{k}</div>{t}</div>'
        f1 = f'''<section class="page {cls}" style="width:1080px;height:1920px;background:{bg};color:{fg}">
          <div class="abs mono" style="left:90px;top:250px;font-size:30px;letter-spacing:.08em;color:{acc}">ISSO OU AQUILO · {C.DIAS[d].upper()}</div>
          <div class="abs" style="left:780px;top:220px">{icard(ic, 120, box, casa, r=6)}</div>
          <div class="abs t" style="left:90px;top:440px;width:900px;font-size:{104 if len(perg) < 20 else 92}px">{perg}</div>
          <div class="abs" style="left:90px;top:820px;width:900px;display:grid;gap:30px">{opt('A', a, kA)}{opt('B', b, kB)}</div>
          <div class="abs" style="left:90px;top:1300px;width:900px;font-size:48px;font-weight:700;color:{acc}">Responde no direct: A ou B?</div>
          <div class="abs" style="left:90px;top:1500px">{assinatura(240, casa)}</div></section>'''
        f2 = f'''<section class="page {cls}" style="width:1080px;height:1920px;background:{bg};color:{fg}">
          <div class="abs t" style="left:90px;top:380px;width:900px;font-size:96px">{'Agora pergunta pro seu amor.' if cs else 'Agora faz a votação no grupo.'}</div>
          <div class="abs" style="left:90px;top:760px;width:320px;height:320px;border-radius:80px;background:{acc};display:flex;align-items:center;justify-content:center;transform:rotate(-4deg)">{icon(ic, 240, casa)}</div>
          <div class="abs" style="left:90px;top:1200px;width:900px;font-size:52px;font-weight:700;line-height:1.3">{'Tira print e manda: "A ou B?" Quem perder escolhe o próximo filme.' if cs else 'Tira print e manda no grupo. Quem ficar no lado perdedor organiza a próxima.'}</div>
          <div class="abs" style="left:90px;top:1520px">{assinatura(240, casa)}</div></section>'''
        if cs:
            f3 = f'''<section class="page casal" style="width:1080px;height:1920px;background:var(--creme);color:var(--vinho)">
              <div class="abs" style="left:90px;top:300px">{assinatura(300, 'casal')}</div>
              <div class="abs t" style="left:90px;top:430px;width:900px;font-size:110px">A retrospectiva de <span class="hl">vocês dois.</span></div>
              <div class="abs" style="left:90px;top:860px;width:900px;font-size:46px;font-weight:700;line-height:1.5">✓ Um troféu pra cada um, um contra o outro<br>✓ Feita da conversa de vocês<br>✓ As mensagens não saem do seu celular</div>
              <div class="abs" style="left:90px;top:1300px;width:900px;font-size:44px;font-weight:700;color:var(--cereja)">A retrospectiva do casal é gratuita.</div>
              <div class="abs" style="left:90px;top:1400px;width:900px;height:140px;border-radius:30px;background:var(--cereja);color:#fff;display:flex;align-items:center;justify-content:center;font:800 56px/1 'Bricolage Grotesque'">Comece grátis →</div>
              <div class="abs mono" style="left:0;right:0;top:1590px;text-align:center;font-size:38px">retrozap.com.br</div></section>'''
        else:
            f3 = f'''<section class="page" style="width:1080px;height:1920px;background:var(--noite);color:var(--areia)">
              <div class="abs" style="left:90px;top:300px">{assinatura(300)}</div>
              <div class="abs t" style="left:90px;top:430px;width:900px;font-size:110px">A retrospectiva do seu grupo do WhatsApp.</div>
              <div class="abs" style="left:90px;top:900px;width:900px;font-size:46px;font-weight:700;line-height:1.5">✓ Um troféu pra cada um, feito da conversa do ano<br>✓ Os números do ano do grupo<br>✓ As mensagens não saem do seu celular</div>
              <div class="abs" style="left:90px;top:1300px;width:900px;font-size:44px;font-weight:700;color:var(--manga)">O primeiro grupo é grátis.</div>
              <div class="abs" style="left:90px;top:1400px;width:900px;height:140px;border-radius:30px;background:var(--manga);color:var(--noite);display:flex;align-items:center;justify-content:center;font:800 56px/1 'Bricolage Grotesque'">Comece grátis →</div>
              <div class="abs mono" style="left:0;right:0;top:1590px;text-align:center;font-size:38px">retrozap.com.br</div></section>'''
        piece(id=sid, fmt='story', day=d, slot='12h', title=f'Isso ou aquilo ({casa}): {perg} {a} × {b} · sequência de 3', w=1080, h=1920, frames=3,
              html=doc(sid, FONTS, CSS, f1 + f2 + f3, 1080, 1920), caption='(story, sem legenda; postar os 3 quadros em sequência, no mesmo horário)', sticker='Sem adesivo: o CTA já está na arte. Agendar no Business Suite.', kind='story',
              notes=f'Formato novo no lugar do "Frase pro grupo" do S06: enquete "isso ou aquilo" desenhada na arte (sem adesivo), pedindo resposta no direct → pedido de print e votação {"com o parceiro" if cs else "no grupo"} → CTA com a oferta do lançamento aprovado ("Comece grátis", {"a retrospectiva do casal é gratuita" if cs else "o primeiro grupo é grátis"}). Sem preço. Motivo de envio: votação.')

def build():
    r_c20(); r_r25(); r_c21(); r_r26(); r_c22(); r_r27(); r_c23(); r_r28(); r_stories()

build()

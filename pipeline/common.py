"""Framework do Pack Semanal: peças como HTML autocontido (editável) + render PNG/MP4."""
import base64, hashlib, json, os, re, subprocess, shutil
from pathlib import Path

ROOT = Path(__file__).parent
A = ROOT / 'assets'
FONTS = ROOT / 'fonts'
OUT = ROOT / 'out'
PACK = 'S07'  # Pack Semanal 07
NUM = '07'
SEMANA = '22–29/12'
SEMANA_LONGA = '22 a 29/12/2026'
PREV = 'S06'  # pack anterior (para a grade)

# Datas do pack (grade de dezembro: S07 = ter 22/12 a ter 29/12; dia 1 = terça 22/12/2026)
DIAS = {1: 'ter 22/12', 2: 'qua 23/12', 3: 'qui 24/12', 4: 'sex 25/12', 5: 'sáb 26/12', 6: 'dom 27/12', 7: 'seg 28/12', 8: 'ter 29/12'}
DATAS = {1: '22/12/2026 (ter)', 2: '23/12/2026 (qua)', 3: '24/12/2026 (qui)', 4: '25/12/2026 (sex)',
         5: '26/12/2026 (sáb)', 6: '27/12/2026 (dom)', 7: '28/12/2026 (seg)', 8: '29/12/2026 (ter)'}

def b64(p):
    return base64.b64encode(Path(p).read_bytes()).decode()

def font_face(family, file, weight='400', style='normal'):
    return (f"@font-face{{font-family:'{family}';src:url(data:font/woff2;base64,{b64(FONTS/file)}) format('woff2');"
            f"font-weight:{weight};font-style:{style};font-display:block}}")

def svg(path, **attrs):
    """SVG oficial inline (sem XML header), com atributos extras no <svg>."""
    s = Path(path).read_text()
    s = re.sub(r'<\?xml[^>]*>', '', s).strip()
    if attrs:
        extra = ' '.join(f'{k.replace("_", "-")}="{v}"' for k, v in attrs.items())
        s = re.sub(r'<svg\b', f'<svg {extra}', s, count=1)
        # remove width/height originais quando passamos novos
        if 'width' in attrs or 'height' in attrs:
            s = re.sub(r'(<svg[^>]*?)\s(width|height)="[^"]*"(?=[^>]*\b\2=)', r'\1', s, count=2)
    return s

def svg_sized(path, w=None, h=None, cls='', style=''):
    s = Path(path).read_text()
    s = re.sub(r'<\?xml[^>]*>', '', s).strip()
    m = re.search(r'<svg\b[^>]*>', s)
    tag = m.group(0)
    new = re.sub(r'\s(width|height)="[^"]*"', '', tag)
    add = ''
    if w: add += f' width="{w}"'
    if h: add += f' height="{h}"'
    if cls: add += f' class="{cls}"'
    if style: add += f' style="{style}"'
    new = new.replace('<svg', '<svg' + add, 1)
    return s.replace(tag, new, 1)

# ---------------------------------------------------------------- timeline (reels)
class TL:
    """Cenas com tempo absoluto. Gera @keyframes por cena (entra/sai) sobre a duração total."""
    def __init__(self, total):
        self.T = total
        self.css = []
        self.n = 0
        self.scenes = []  # (start,end,words)

    def scene(self, start, end, fade=0.18, fin=True, fout=True, kind='fade'):
        self.n += 1
        name = f'sc{self.n}'
        T = self.T
        p = lambda t: max(0, min(100, t / T * 100))
        a, b = start, start + (fade if fin else 0.001)
        c, d = end - (fade if fout else 0.001), end
        if end >= T - 0.01:
            c, d = T, T
        if kind == 'fade':
            k0, k1 = 'opacity:0', 'opacity:1'
        elif kind == 'up':
            k0, k1 = 'opacity:0;transform:translateY(40px)', 'opacity:1;transform:none'
        else:
            k0, k1 = 'opacity:0', 'opacity:1'
        frames = f'0%{{{k0}}}' if start > 0 else ''
        frames += f'{p(a):.4f}%{{{k0 if start>0 else k1}}}{p(b):.4f}%{{{k1}}}{p(c):.4f}%{{{k1}}}'
        if d < T:
            frames += f'{p(d):.4f}%{{opacity:0}}100%{{opacity:0}}'
        else:
            frames += '100%{' + k1 + '}'
        self.css.append(f'@keyframes {name}{{{frames}}}')
        self.scenes.append((start, end))
        return f'class="sc" style="animation:{name} {T}s linear 0s 1 both"'

    def style(self):
        return '\n'.join(self.css)

def at(t, anim='pop', dur=None, extra=''):
    """Atributo style para entrada de um elemento no tempo absoluto t."""
    d = dur or {'pop': .42, 'rise': .45, 'drop': .55, 'fade': .3, 'grow': .9, 'type': .5, 'slideL': .45, 'slideR': .45, 'stamp': .5, 'draw': .9, 'count': 1.0, 'wipe': .5}.get(anim, .45)
    return f'animation:{anim} {d}s var(--ease-{anim}, cubic-bezier(.34,1.56,.64,1)) {t:.3f}s 1 both;{extra}'

BASE_KEYFRAMES = """
@keyframes pop{0%{opacity:0;transform:scale(.4) rotate(var(--r,0deg))}60%{opacity:1;transform:scale(1.08) rotate(var(--r,0deg))}100%{opacity:1;transform:scale(1) rotate(var(--r,0deg))}}
@keyframes rise{0%{opacity:0;transform:translateY(46px) rotate(var(--r,0deg))}100%{opacity:1;transform:translateY(0) rotate(var(--r,0deg))}}
@keyframes drop{0%{opacity:0;transform:translateY(-220px) rotate(calc(var(--r,0deg) - 10deg))}70%{opacity:1;transform:translateY(10px) rotate(var(--r,0deg))}85%{transform:translateY(-6px) rotate(var(--r,0deg))}100%{opacity:1;transform:translateY(0) rotate(var(--r,0deg))}}
@keyframes fade{0%{opacity:0}100%{opacity:1}}
@keyframes slideL{0%{opacity:0;transform:translateX(-80px)}100%{opacity:1;transform:none}}
@keyframes slideR{0%{opacity:0;transform:translateX(80px)}100%{opacity:1;transform:none}}
@keyframes grow{0%{transform:scaleX(0)}100%{transform:scaleX(1)}}
@keyframes growY{0%{transform:scaleY(0)}100%{transform:scaleY(1)}}
@keyframes stamp{0%{opacity:0;transform:scale(1.8) rotate(-8deg)}70%{opacity:1;transform:scale(.96) rotate(var(--r,-3deg))}100%{opacity:1;transform:scale(1) rotate(var(--r,-3deg))}}
@keyframes wipe{0%{clip-path:inset(0 100% 0 0)}100%{clip-path:inset(0 0 0 0)}}
@keyframes draw{0%{stroke-dashoffset:var(--len,1000)}100%{stroke-dashoffset:0}}
@keyframes blink{0%,100%{opacity:1}50%{opacity:.25}}
@keyframes dots{0%,100%{transform:translateY(0)}30%{transform:translateY(-14px)}}
"""

# ---------------------------------------------------------------- documento
def doc(title, fonts_css, css, body, w, h, reel=False, total=0):
    js = ''
    if reel:
        # No navegador: toca sozinho e clique para recomeçar. No render: tempo controlado de fora.
        js = f"""<script>
window.__T={total};
window.seek=function(t){{document.getAnimations().forEach(function(a){{a.pause();a.currentTime=t*1000;}});}};
if(!/render=1/.test(location.search)){{document.addEventListener('click',function(){{document.getAnimations().forEach(function(a){{a.currentTime=0;a.play();}});}});}}
else{{document.documentElement.classList.add('render');}}
</script>"""
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>{title}</title>
<meta name="viewport" content="width={w}">
<style>
{fonts_css}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#222}}
.page{{width:{w}px;height:{h}px;position:relative;overflow:hidden}}
.page+.page{{margin-top:40px}}
.sc{{position:absolute;inset:0}}
.abs{{position:absolute}}
{BASE_KEYFRAMES}
{css}
</style></head><body>
{body}
{js}
</body></html>"""

# ---------------------------------------------------------------- registro de peças
PIECES = []

def add(piece):
    PIECES.append(piece)
    return piece

def words(s):
    return len(re.findall(r"[\wÀ-ÿ%$'’-]+", re.sub(r'<[^>]+>', ' ', s)))

# ---------------------------------------------------------------- stories sem adesivo
def cta_block(kind, y, opts, txt, st):
    """Bloco desenhado no lugar do adesivo do Instagram (o agendamento perde adesivos).
    st: estilo da marca — bgs (lista de fundos dos botões), fg, tfont, bfont, border, radius, shadow, txt_color."""
    btn = lambda i, o, extra='': (f'<div style="background:{st["bgs"][i % len(st["bgs"])]};color:{st["fg"]};border:{st["border"]};border-radius:{st["radius"]};'
                                  f'box-shadow:{st["shadow"]};font-family:{st["tfont"]};font-weight:{st.get("tw", 800)};font-size:{st.get("fs", 48)}px;padding:24px 32px;{extra}">'
                                  f'{"ABCD"[i] + " · " if kind in ("enquete", "quiz") and len(opts) > 2 or kind == "quiz" else ""}{o}</div>')
    if kind in ('enquete', 'quiz'):
        if len(opts) == 2:
            inner = f'<div style="display:grid;gap:20px">{btn(0, opts[0])}{btn(1, opts[1])}</div>'
        else:
            inner = f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">{"".join(btn(i, o) for i, o in enumerate(opts))}</div>'
    elif kind == 'slider':
        inner = (f'<div style="background:{st["bgs"][0]};border:{st["border"]};border-radius:{st["radius"]};padding:34px 40px;color:{st["fg"]};font-family:{st["tfont"]};font-weight:800;font-size:48px">'
                 f'0 <span style="display:inline-block;vertical-align:middle;width:640px;height:14px;border-radius:7px;background:{st["fg"]};opacity:.35;margin:0 24px"></span> 10</div>')
    else:  # caixa / link: só o texto em destaque
        inner = ''
    tsz = st.get('ts', 40) if inner else st.get('ts_big', 56)
    t = f'<div style="margin-top:{24 if inner else 0}px;font-family:{st["bfont"]};font-weight:800;font-size:{tsz}px;line-height:1.25;color:{st["txt_color"]}">{txt}</div>'
    if not inner:
        t = f'<div style="display:inline-block;background:{st["bgs"][0]};color:{st["fg"]};border:{st["border"]};border-radius:{st["radius"]};box-shadow:{st["shadow"]};padding:26px 34px;font-family:{st["tfont"]};font-weight:800;font-size:{tsz}px;line-height:1.2">{txt}</div>'
    return f'<div class="abs" style="left:80px;top:{y}px;width:920px">{inner}{t}</div>'

def apply_ctas(table, st_for):
    """Desenha o CTA no lugar do adesivo e troca a instrução do adesivo, peça a peça."""
    for p in PIECES:
        if p['id'] in table:
            kind, y, opts, txt = table[p['id']]
            st = st_for(p['id'])
            blk = cta_block(kind, y, opts, txt, st)
            i = p['html'].rfind('</section>')
            p['html'] = p['html'][:i] + blk + p['html'][i:]
            p['sticker'] = 'Sem adesivo: o CTA já está na arte. Agendar no Business Suite.'

# ---------------------------------------------------------------- celular genérico (sem marca de aparelho ou de app)
def phone(inner, w=760, h=1340, screen='#fff', frame='#111', status_color='#111', hora='12:00'):
    """Moldura de celular genérica. inner é posicionado dentro da tela (largura w-44)."""
    sw = w - 44
    return (f'<div style="position:relative;width:{w}px;height:{h}px;border-radius:96px;background:{frame};padding:22px;box-shadow:0 40px 80px rgba(0,0,0,.28)">'
            f'<div style="position:relative;width:{sw}px;height:{h-44}px;border-radius:76px;background:{screen};overflow:hidden">'
            f'<div style="position:absolute;left:0;right:0;top:0;height:86px;display:flex;align-items:center;justify-content:space-between;padding:0 54px;font:700 28px/1 \'DM Sans\',sans-serif;color:{status_color};z-index:3">'
            f'<span>{hora}</span><span style="width:150px;height:40px;border-radius:20px;background:{frame}"></span><span style="letter-spacing:2px">●●● ▮</span></div>'
            f'<div style="position:absolute;left:0;right:0;top:86px;bottom:0;overflow:hidden">{inner}</div></div></div>')

def bubble(txt, me=False, nome='', hora='', bg_me='#D9FDD3', bg='#fff', fg='#111', fs=34):
    al = 'flex-end' if me else 'flex-start'
    n = f'<div style="font-weight:700;font-size:{fs-8}px;color:#C2185B;margin-bottom:4px">{nome}</div>' if nome and not me else ''
    return (f'<div style="display:flex;justify-content:{al};margin:10px 22px"><div style="max-width:80%;background:{bg_me if me else bg};color:{fg};border-radius:22px;padding:14px 20px 10px;font:500 {fs}px/1.3 \'DM Sans\',sans-serif;box-shadow:0 2px 0 rgba(0,0,0,.08)">'
            f'{n}{txt}<div style="text-align:right;font-size:{fs-12}px;opacity:.55;margin-top:4px">{hora}</div></div></div>')

# ---------------------------------------------------------------- gravação de tela (reels "como se fosse real")
REC_CSS = """
@keyframes tapk{0%{opacity:0;transform:translate(-50%,-50%) scale(.4)}15%{opacity:.9;transform:translate(-50%,-50%) scale(1)}100%{opacity:0;transform:translate(-50%,-50%) scale(1.6)}}
@keyframes recblink{0%,100%{opacity:1}50%{opacity:.35}}
@keyframes fadeOut{to{opacity:0}}
"""

def rec_bar(url, hora='21:40', dark=True):
    """Barra de status com o indicador de gravação de tela + barra de endereço genérica (sem marca de navegador)."""
    fg = '#fff' if dark else '#111'
    bg = '#000' if dark else '#F2F2F2'
    ub = '#1C1C1E' if dark else '#fff'
    return (f'<div class="abs" style="left:0;right:0;top:0;height:96px;background:{bg};display:flex;align-items:center;justify-content:space-between;padding:0 48px;font:700 34px/1 \'DM Sans\',sans-serif;color:{fg};z-index:20">'
            f'<span style="display:inline-flex;align-items:center;gap:12px;background:#FF3B30;color:#fff;border-radius:22px;padding:8px 18px"><span style="width:16px;height:16px;border-radius:50%;background:#fff;animation:recblink 1.2s linear infinite"></span>{hora}</span>'
            f'<span style="letter-spacing:3px;font-size:28px">●●●● ▮</span></div>'
            f'<div class="abs" style="left:0;right:0;top:96px;height:104px;background:{bg};display:flex;align-items:center;justify-content:center;z-index:20">'
            f'<div style="width:960px;height:76px;border-radius:22px;background:{ub};display:flex;align-items:center;justify-content:center;gap:12px;font:500 32px/1 \'DM Sans\',sans-serif;color:{fg};opacity:.92">'
            f'<svg width="22" height="26" viewBox="0 0 22 26" style="opacity:.6"><rect x="2" y="11" width="18" height="14" rx="3" fill="currentColor"/><path d="M6 11V7a5 5 0 0 1 10 0v4" stroke="currentColor" stroke-width="3" fill="none"/></svg>{url}</div></div>')

def tap(x, y, t, size=110):
    """Indicador de toque (como no 'mostrar toques' da gravação de tela)."""
    return (f'<div class="abs" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px;border-radius:50%;background:rgba(255,255,255,.55);border:4px solid rgba(0,0,0,.25);'
            f'opacity:0;animation:tapk .6s ease-out {t:.2f}s 1 both;z-index:30"></div>')

def legenda(txt, t0, t1, y=1430, total=0):
    """Legenda curta por cima da gravação (texto do reel)."""
    return (f'<div class="abs" style="left:60px;right:60px;top:{y}px;text-align:center;z-index:40;opacity:0;animation:fade .25s linear {t0:.2f}s 1 both{f",fadeOut .25s linear {t1:.2f}s 1 forwards" if t1 else ""}">'
            f'<span style="display:inline-block;background:#fff;color:#111;border-radius:18px;padding:16px 28px;font:800 46px/1.2 \'DM Sans\',sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.35)">{txt}</span></div>')

# ---------------------------------------------------------------- S05: card final aprovado e trilha de banco
def endcard(path, w=1080, h=1350):
    """Card final de CTA já aprovado na Mesa (mesma arte, reaproveitada como último card do carrossel)."""
    return (f'<section class="page" style="width:{w}px;height:{h}px;background:#000">'
            f'<img src="data:image/png;base64,{b64(path)}" style="display:block;width:{w}px;height:{h}px"></section>')

PACKS = ROOT.parent / 'packs'

def trilha(src_mp4, total, out_m4a):
    """Música de banco (Mixkit) tirada de um reel já aprovado, sem voz. Duas cópias com crossfade de 1,5 s
    para cobrir a duração, entrada de 0,4 s e saída suave de 2 s (nada de corte seco no fim)."""
    fo = max(0.5, total - 2.0)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(src_mp4), '-i', str(src_mp4), '-filter_complex',
                    f'[0:a]aresample=48000[a0];[1:a]aresample=48000[a1];[a0][a1]acrossfade=d=1.5:c1=tri:c2=tri,atrim=0:{total},'
                    f'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,afade=t=in:st=0:d=0.4,afade=t=out:st={fo}:d=2.0[a]',
                    '-map', '[a]', '-c:a', 'aac', '-b:a', '160k', str(out_m4a)], check=True)

"""Kit S08 (SPORT DNA, 'Tática em 30 segundos' e dicas de SURF/RUN): temas por esporte, diagramas de SURF e RUN,
e os renderizadores de story (3 quadros), carrossel 4:5 e reel 9:16 (quadro a quadro, música Mixkit)."""
import base64, asyncio, subprocess, shutil
from pathlib import Path
from playwright.async_api import async_playwright
import court as C
H = Path(__file__).resolve().parent; S = H.parent / 'social'; OUT = H / 'out'; OUT.mkdir(exist_ok=True)
MK = H.parent / 'rk/mk'
INK, RED, GREEN, LIME = C.INK, C.RED, C.GREEN, C.LIME
FPS = 30
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(Path(p).read_bytes()).decode()
def font(fam, f, w): return f"@font-face{{font-family:'{fam}';src:url({b64(S / 'pipeline/fonts' / f, 'font/woff2')}) format('woff2');font-weight:{w}}}"
FONTS = font('Archivo', 'Archivo-800.woff2', 800) + font('DM Sans', 'DMSans-var.woff2', '100 900') + font('JB', 'JBMono-var.woff2', '100 900') + font('Syne', 'Syne-800.woff2', 800)
A = S / 'pipeline/assets/sportdna'
def logo(n): return b64(A / f'{n}-logo-fundo-escuro.svg', 'image/svg+xml')
TH = {
 'racket': dict(acc=LIME, logo=logo('racketdna'), nome='RACKET DNA', bridge='Seu estilo de jogo muda a raquete ideal.', cta='Teste grátis em 3 minutos. Link na bio.'),
 'surf': dict(acc='#6CCFF6', logo=logo('surfdna'), nome='SURF DNA', bridge='O SURF DNA calcula a prancha pro seu peso, o seu nível e o seu mar.', cta='Link na bio.'),
 'run': dict(acc='#FF8A3D', logo=logo('rundna'), nome='RUN DNA', bridge='O RUN DNA mostra o tênis certo pro seu jeito de correr.', cta='Link na bio.'),
}
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)

# ---------------- diagramas de SURF e RUN (mesma proporção da quadra) ----------------
VW, VH = C.VB[2], C.VB[3]
def frame(inner, width=960):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VW:.2f} {VH:.2f}" width="{width}" height="{width * VH / VW:.0f}" style="display:block">{inner}</svg>'

PEAK = (13.0, 6.2)
def sea():
    return f'''<defs><linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#062A3D"/><stop offset="1" stop-color="#0E4D64"/></linearGradient></defs>
<rect width="{VW}" height="{VH}" fill="url(#sea)"/>
<rect x="23.6" y="0" width="{VW - 23.6}" height="12.4" fill="#04202F" opacity=".7"/>
<text x="{(23.6 + VW) / 2}" y="1.4" text-anchor="middle" font-family="JB" font-weight="700" font-size=".7" fill="#8FB8C8" letter-spacing=".05em">CANAL</text>
<path d="M2,8.9 Q8,8.2 13,6.2 Q18,8.0 22.6,8.7 L22.6,10.6 Q18,9.9 13,8.3 Q8,10.0 2,10.8 Z" fill="#FFFFFF" opacity=".16"/>
<path d="M2,8.9 Q8,8.2 13,6.2 Q18,8.0 22.6,8.7" fill="none" stroke="#FFFFFF" stroke-width=".22" stroke-linecap="round"/>
<path d="M3,10.2 Q8,9.6 13,7.6 Q18,9.4 22,10.0" fill="none" stroke="#FFFFFF" stroke-width=".07" stroke-dasharray=".2 .25" opacity=".6"/>
<rect x="0" y="12.4" width="{VW}" height="{VH - 12.4}" fill="#3B3426"/>
<text x="1.2" y="13.7" font-family="JB" font-weight="700" font-size=".62" fill="#BFB39A" letter-spacing=".05em">AREIA</text>
<text x="{PEAK[0] + .6}" y="{PEAK[1] - .3}" text-anchor="start" font-family="JB" font-weight="700" font-size=".72" fill="#fff" letter-spacing=".05em">PICO</text>'''

def scale(val=None, t0=None, t1=None, frm=1, acc='#FF8A3D'):
    """escala de esforço 1–10; val = posição do ponteiro (anima de frm até val entre t0 e t1)."""
    x0, w, y = 2.2, 24.6, 6.6; seg = w / 10
    cols = ['#3DDC84', '#3DDC84', '#3DDC84', '#3DDC84', '#F5C24B', '#F5C24B', acc, acc, RED, RED]
    s = ''.join(f'<rect x="{x0 + i * seg + .06:.2f}" y="{y}" width="{seg - .12:.2f}" height="1.8" rx=".2" fill="{c}"/>'
                f'<text x="{x0 + (i + .5) * seg:.2f}" y="{y + 3.0}" text-anchor="middle" font-family="JB" font-weight="700" font-size=".8" fill="#C9C9C4">{i + 1}</text>' for i, c in enumerate(cols))
    lab = lambda a, b, t, c: f'<text x="{x0 + (a + b) / 2 * seg:.2f}" y="{y - .8}" text-anchor="middle" font-family="JB" font-weight="700" font-size=".78" fill="{c}" letter-spacing=".05em">{t}</text>'
    s += lab(0, 4, 'LEVE', '#3DDC84') + lab(4, 6, 'MODERADO', '#F5C24B') + lab(6, 10, 'FORTE', acc)
    s += f'<text x="{x0}" y="{y + 4.6}" font-family="JB" font-weight="700" font-size=".62" fill="#8E8A85" letter-spacing=".04em">ESFORÇO PERCEBIDO, DE 1 A 10</text>'
    if val is not None:
        X = lambda v: x0 + (v - .5) * seg
        needle = f'<polygon points="0,0 -.55,-1 .55,-1" fill="#fff"/><rect x="-.08" y="0" width=".16" height="1.8" fill="#fff"/>'
        if t0 is None:
            s += f'<g style="transform:translate({X(val):.2f}px,{y}px)">{needle}</g>'
        else:
            nm = f'nd{abs(hash((val, t0))) % 10**7}'
            s += (f'<style>@keyframes {nm}{{from{{transform:translate({X(frm):.2f}px,{y}px)}}to{{transform:translate({X(val):.2f}px,{y}px)}}}}</style>'
                  f'<g style="transform:translate({X(frm):.2f}px,{y}px);animation:{nm} {t1 - t0:.2f}s cubic-bezier(.3,.7,.2,1) {t0:.2f}s both">{needle}</g>')
    return f'<rect width="{VW}" height="{VH}" fill="#141414"/>' + s


def pace(lines, t0=None, acc='#FF8A3D'):
    """gráfico de ritmo por km (1 a 10); lines: [(lista de ritmos em s/km, cor, rótulo)]. Mais alto = mais rápido."""
    x0, x1, y0, y1 = 3.0, 27.0, 2.0, 11.0; lo, hi = 300, 360
    X = lambda i: x0 + (x1 - x0) * i / 9; Y = lambda v: y0 + (y1 - y0) * (v - lo) / (hi - lo)
    s = f'<rect width="{VW}" height="{VH}" fill="#141414"/>'
    s += ''.join(f'<text x="{X(i):.2f}" y="12.6" text-anchor="middle" font-family="JB" font-weight="700" font-size=".62" fill="#8E8A85">{i + 1}</text>' for i in range(10))
    s += f'<text x="{x0}" y="13.9" font-family="JB" font-weight="700" font-size=".6" fill="#8E8A85" letter-spacing=".04em">KM DA PROVA</text>'
    s += f'<text x="1.0" y="2.2" font-family="JB" font-weight="700" font-size=".6" fill="#8E8A85">RÁPIDO</text><text x="1.0" y="11.2" font-family="JB" font-weight="700" font-size=".6" fill="#8E8A85">LENTO</text>'
    s += f'<line x1="{x0}" y1="{y1 + .3}" x2="{x1}" y2="{y1 + .3}" stroke="#3A3A38" stroke-width=".06"/>'
    for k_, (vals, cor, lab) in enumerate(lines):
        d = 'M' + ' L'.join(f'{X(i):.2f},{Y(v):.2f}' for i, v in enumerate(vals))
        an = f'stroke-dasharray:1 1;stroke-dashoffset:1;animation:draw 1.2s ease {t0 + k_ * .6:.2f}s both' if t0 is not None else ''
        s += f'<path d="{d}" pathLength="1" fill="none" stroke="{cor}" stroke-width=".22" stroke-linecap="round" stroke-linejoin="round" style="{an}"/>'
        s += f'<text x="{X(9) - .2:.2f}" y="{Y(vals[-1]) - .5:.2f}" text-anchor="end" font-family="JB" font-weight="700" font-size=".66" fill="{cor}">{lab}</text>'
    return s

DIAS = ['SEG', 'TER', 'QUA', 'QUI', 'SEX', 'SÁB', 'DOM']
def week(plan, t0=None, acc='#FF8A3D', legend=True):
    """plan: 7 itens (altura 0–8, tipo 'leve'|'forte'|'off'|'erro', texto)."""
    base, cw = 11.6, 3.2
    cor = {'leve': '#3DDC84', 'forte': acc, 'off': '#3A3A38', 'erro': RED}
    s = f'<rect width="{VW}" height="{VH}" fill="#141414"/><line x1="1.4" y1="{base}" x2="{VW - 1.4}" y2="{base}" stroke="#3A3A38" stroke-width=".08"/>'
    for i, (h, k, txt) in enumerate(plan):
        x = 2.4 + i * 3.6; hh = max(h, .35)
        an = f'transform-box:fill-box;transform-origin:50% 100%;animation:growY .45s cubic-bezier(.3,.7,.2,1) {t0 + i * .1:.2f}s both' if t0 is not None else ''
        s += f'<rect x="{x:.2f}" y="{base - hh:.2f}" width="{cw}" height="{hh:.2f}" rx=".3" fill="{cor[k]}" style="{an}"/>'
        s += f'<text x="{x + cw / 2:.2f}" y="{base + 1.3}" text-anchor="middle" font-family="JB" font-weight="700" font-size=".72" fill="#C9C9C4">{DIAS[i]}</text>'
        if txt:
            fa = f'animation:fade .3s {t0 + i * .1 + .3:.2f}s both' if t0 is not None else ''
            s += f'<text x="{x + cw / 2:.2f}" y="{base - hh - .45:.2f}" text-anchor="middle" font-family="JB" font-weight="700" font-size=".6" fill="{cor[k] if k != "off" else "#8E8A85"}" style="{fa}">{txt}</text>'
    return s

# ---------------- CSS comum ----------------
def css(acc, W=1080, Hh=1920):
    return FONTS + f"""*{{margin:0;padding:0;box-sizing:border-box}}body{{background:#222}}
.pg{{width:{W}px;height:{Hh}px;position:relative;overflow:hidden;background:{INK};color:#fff;font-family:'DM Sans',sans-serif}}
.pg+.pg{{margin-top:40px}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.05) 2px,transparent 2px);background-size:60px 60px}}
.a{{position:absolute}} .sc{{position:absolute;inset:0;visibility:hidden}}
.t{{font-family:Archivo,sans-serif;font-weight:800;letter-spacing:-.03em;line-height:1.02}}
.m{{font-family:JB,monospace;font-weight:700;letter-spacing:.1em;text-transform:uppercase}}
.hl{{color:{acc}}} .acc{{background:{acc};color:{INK}}} .acc .hl{{color:{INK};text-decoration:underline;text-decoration-thickness:8px;text-underline-offset:10px}}
.w{{display:inline-block;opacity:0}}
.tag{{display:inline-block;font-family:JB;font-weight:700;font-size:30px;letter-spacing:.08em;padding:10px 22px;border-radius:12px;color:{INK}}}
.body{{font-size:44px;line-height:1.32;color:#E8E8E4}} .body b{{color:#fff;font-weight:700}}
.dg{{border-radius:22px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.45)}}
.opt{{display:flex;align-items:center;gap:26px;border:3px solid #3A3A38;border-radius:22px;padding:22px 28px;font-size:44px;font-weight:700;background:#151515}}
.opt i{{font-style:normal;flex:none;width:70px;height:70px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:{acc};color:{INK};font-family:Archivo;font-size:40px}}
.opt.win{{border-color:{acc};background:rgba(255,255,255,.06)}}
@keyframes on{{from{{visibility:visible}}to{{visibility:visible}}}}
@keyframes pop{{0%{{opacity:0;transform:translateY(30px) scale(.9)}}70%{{opacity:1;transform:translateY(-3px) scale(1.03)}}100%{{opacity:1;transform:none}}}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
@keyframes pulse{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.04)}}}}
@keyframes zin{{from{{transform:scale(.94);opacity:0}}to{{transform:none;opacity:1}}}}
@keyframes bout{{to{{opacity:0}}}} @keyframes dim{{to{{opacity:.22}}}}
@keyframes growY{{from{{transform:scaleY(0)}}to{{transform:scaleY(1)}}}}
"""

def words(lines, d0, acc, step=.08):
    out = []; i = 0
    for ln in lines:
        ws = []; on = False
        for w in ln.split(' '):
            if w.startswith('*'): on = True
            en = w.rstrip('.,?!:').endswith('*')
            col = f';color:{acc}' if on else ''
            ws.append(f'<span class="w" style="animation:pop .42s cubic-bezier(.2,.8,.2,1) {d0 + i * step:.2f}s both{col}">{w.replace("*", "")}</span>'); i += 1
            if en: on = False
        out.append(' '.join(ws))
    return '<br>'.join(out)
def hl(s):
    import re
    return re.sub(r'\*(.+?)\*', r'<span class="hl">\1</span>', s)

def diag(sport, inner, width=960):
    return C.svg(inner, width) if sport == 'racket' else frame(inner, width)

async def shots(html, sel, paths, W, Hh):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        pg = await b.new_page(viewport={'width': W, 'height': Hh})
        await pg.set_content(html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        for el, pth in zip(await pg.query_selector_all(sel), paths):
            await el.screenshot(path=str(pth))
        await b.close()

# ---------------- STORY (3 quadros 1080×1920; zona livre 250 topo / 340 base) ----------------
def story(pid, sport, label, q, d1, opts, win, ans, d2, body, bridge_head):
    th = TH[sport]; acc = th['acc']
    def head(txt): return f'<div class="a m" style="left:60px;top:270px;font-size:28px;color:{acc}">{txt}</div><div class="a m" style="right:60px;top:270px;font-size:28px;color:#8E8A85">{th["nome"]}</div>'
    f1 = (head(label) + f'<div class="a t" style="left:60px;right:60px;top:340px;font-size:80px">{hl(q)}</div>'
          f'<div class="a dg" style="left:60px;top:680px">{diag(sport, d1)}</div>'
          + ''.join(f'<div class="a opt" style="left:60px;right:60px;top:{1215 + k * 150}px"><i>{"AB"[k]}</i>{o}</div>' for k, o in enumerate(opts))
          + '<div class="a m" style="left:0;right:0;top:1525px;text-align:center;font-size:26px;color:#A3A3A0">A resposta está no próximo story →</div>')
    f2 = (head('RESPOSTA') + f'<div class="a t" style="left:60px;right:60px;top:340px;font-size:96px">{hl(ans)}</div>'
          f'<div class="a dg" style="left:60px;top:640px">{diag(sport, d2)}</div>'
          f'<div class="a body" style="left:60px;right:60px;top:1170px">{body}</div>')
    f3 = (f'<div class="a" style="inset:0;background:radial-gradient(circle at 25% 30%,#0E4D64 0,transparent 60%)"></div>' + head(label)
          + f'<div class="a t" style="left:60px;right:60px;top:420px;font-size:92px">{hl(bridge_head)}</div>'
          + f'<div class="a" style="left:60px;right:60px;top:900px;border-top:3px solid #2E2E2C;padding-top:44px;font-size:52px;line-height:1.3;color:#E8E8E4">{th["bridge"]} <b style="color:{acc}">{th["cta"]}</b></div>'
          + f'<img class="a" src="{th["logo"]}" style="left:60px;top:1380px;height:76px">')
    pages = ''.join(f'<section class="pg"><div class="grid"></div>{f}</section>' for f in (f1, f2, f3))
    html = f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{pid}</title><style>{css(acc)}</style><body>{pages}</body></html>'
    (OUT / f'{pid}.html').write_text(html)
    asyncio.run(shots(html, 'section.pg', [OUT / f'{pid}-{i}.png' for i in (1, 2, 3)], 1080, 1920))

# ---------------- CARROSSEL 4:5 ----------------
def carousel(pid, sport, slides):
    """slides: lista de dicts: kind 'capa'|'diag'|'texto'|'fecho' com campos."""
    th = TH[sport]; acc = th['acc']; N = len(slides)
    L_ = b64(A / f'{ {"racket": "racketdna", "surf": "surfdna", "run": "rundna"}[sport]}-logo-fundo-claro.svg', 'image/svg+xml')
    serie = 'TÁTICA EM 30 SEGUNDOS' if sport == 'racket' else ('DICA DE SURF' if sport == 'surf' else 'DICA DE CORRIDA')
    out = []
    for i, s in enumerate(slides, 1):
        light = s['kind'] in ('capa', 'fecho')
        c = INK if light else '#A3A3A0'
        hd = (f'<div class="a m" style="left:60px;top:58px;font-size:26px;color:{c}">{serie} · {th["nome"]}</div>'
              f'<div class="a m" style="right:60px;top:58px;font-size:26px;color:{c}">{i}/{N}</div>')
        ft = f'<img class="a" src="{L_ if light else th["logo"]}" style="left:60px;bottom:56px;height:46px">'
        if s['kind'] == 'capa':
            inner = (f'<div class="a t" style="left:60px;top:150px;width:960px;font-size:{s.get("fs", 140)}px">{s["title"]}</div>'
                     f'<div class="a" style="left:60px;top:{s.get("subtop", 470)}px;width:900px;font-size:44px;font-weight:700;line-height:1.25">{s["sub"]}</div>'
                     f'<div class="a dg" style="left:60px;top:610px">{diag(sport, s["d"])}</div>'
                     f'<div class="a" style="right:60px;bottom:62px;font-size:40px;font-weight:700">Arrasta →</div>')
        elif s['kind'] == 'diag':
            inner = (f'<div class="a tag" style="left:60px;top:150px;background:{s.get("tagc", acc)}">{s["tag"]}</div>'
                     f'<div class="a t" style="left:60px;top:230px;width:960px;font-size:{s.get("fs", 88)}px">{hl(s["title"])}</div>'
                     f'<div class="a dg" style="left:60px;top:470px">{diag(sport, s["d"])}</div>'
                     f'<div class="a body" style="left:60px;top:1000px;width:960px;font-size:42px">{s["body"]}</div>')
        elif s['kind'] == 'texto':
            inner = (f'<div class="a tag" style="left:60px;top:150px;background:{s.get("tagc", acc)}">{s["tag"]}</div>'
                     f'<div class="a" style="left:60px;top:250px;font-family:Syne;font-weight:800;font-size:{s.get("bigfs", 220)}px;line-height:.9;color:{acc}">{s["big"]}</div>'
                     f'<div class="a t" style="left:60px;top:520px;width:960px;font-size:88px">{hl(s["title"])}</div>'
                     f'<div class="a body" style="left:60px;top:900px;width:960px;font-size:44px">{s["body"]}</div>')
        else:
            inner = (f'<div class="a t" style="left:60px;top:150px;width:960px;font-size:{s.get("fs", 116)}px">{s["title"]}</div>'
                     f'<div class="a" style="left:60px;top:{s.get("qtop", 660)}px;width:960px;font-size:46px;font-weight:700;line-height:1.25">{s["q"]}</div>'
                     f'<div class="a m" style="left:60px;top:{s.get("qtop", 660) + 170}px;font-size:30px">↓ Salve pra lembrar no próximo {s.get("prox", "jogo")}</div>'
                     f'<div class="a" style="left:60px;right:60px;top:{s.get("qtop", 660) + 270}px;border-top:3px solid {INK};padding-top:36px;font-size:40px;line-height:1.3">{th["bridge"]} <b>{th["cta"]}</b></div>')
        out.append(f'<section class="pg{" acc" if light else ""}">{"" if light else "<div class=grid></div>"}{hd}{inner}{ft}</section>')
    html = f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>{pid}</title><style>{css(acc, 1080, 1350)}</style><body>{"".join(out)}</body></html>'
    (OUT / f'{pid}.html').write_text(html)
    asyncio.run(shots(html, 'section.pg', [OUT / f'{pid}-{i}.png' for i in range(1, N + 1)], 1080, 1350))

# ---------------- REEL 9:16 ----------------
def scene(t0, t1, body, svg=False):
    tg = 'g' if svg else 'div'
    return f'<{tg} class="sc" style="animation:on {t1 - t0:.2f}s linear {t0:.2f}s 1 none">{body}</{tg}>'

def reel(pid, sport, hook, base0, scenes, end_q, T, mus, ss, only=None, label='TÁTICA EM 30 SEGUNDOS'):
    """scenes: [(t0, t1, tag, tagc, head_lines, body, t_body, svg_inner)]"""
    th = TH[sport]; acc = th['acc']; CT = 700
    S1 = scenes[0][0]; S4 = scenes[-1][1]
    dg = scene(0, S1, base0, True) + ''.join(scene(s[0], s[1], s[7], True) for s in scenes)
    crt = f'<div class="a dg" style="left:40px;top:{CT}px;width:1000px;animation:zin .5s .15s both">{diag(sport, dg, 1000)}</div>'
    hk = scene(0, S1, f'''<div class="a m" style="left:60px;top:262px;font-size:32px;color:{acc};animation:fade .3s 0s both">{label}</div>
        <div class="a t" style="left:60px;right:40px;top:330px;font-size:{hook[1]}px;line-height:.98">{words(hook[0], .1, acc, .1)}</div>''')
    txt = ''.join(scene(t0, t1, f'<div class="a tag" style="left:60px;top:260px;background:{tc};font-size:34px;animation:pop .35s {t0 + .05:.2f}s both">{tg}</div>'
                       f'<div class="a t" style="left:60px;right:60px;top:350px;font-size:92px">{words(hd, t0 + .15, acc)}</div>'
                       f'<div class="a body" style="left:60px;right:60px;top:{CT + 560}px;font-size:50px;line-height:1.3;opacity:0;animation:fade .4s {tb:.2f}s both">{bd}</div>')
                  for t0, t1, tg, tc, hd, bd, tb, _ in scenes)
    end = scene(S4, T + .5, f'''<div class="a" style="inset:0;background:{INK};animation:fade .35s {S4:.2f}s both"></div><div class="grid" style="animation:fade .35s {S4:.2f}s both"></div>
        <div class="a m" style="left:60px;top:300px;font-size:32px;color:{acc};animation:fade .3s {S4:.2f}s both">E VOCÊ?</div>
        <div class="a t" style="left:60px;right:60px;top:370px;font-size:120px">{words(end_q, S4 + .1, acc, .09)}</div>
        <div class="a" style="left:60px;top:700px;font-size:52px;font-weight:700;animation:fade .4s {S4 + .7:.2f}s both">Conta nos comentários ↓</div>
        <div class="a" style="left:60px;right:60px;top:900px;border-top:3px solid #2E2E2C;padding-top:44px;font-size:50px;line-height:1.3;color:#E8E8E4;animation:fade .4s {S4 + 1.1:.2f}s both">{th["bridge"]} <b style="color:{acc}">{th["cta"].replace("Link na bio.", "Link na bio.")}</b></div>
        <img class="a" src="{th["logo"]}" style="left:60px;top:1230px;height:70px;animation:fade .4s {S4 + 1.3:.2f}s both">''')
    js = "<script>window.seek=t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000});</script>"
    html = f'<!doctype html><meta charset="utf-8"><style>{css(acc)}html,body{{width:1080px;height:1920px;overflow:hidden;background:{INK};color:#fff;font-family:"DM Sans"}}</style><div class="grid"></div>{crt}{hk}{txt}{end}{js}'
    (OUT / f'{pid}.html').write_text(html)
    tmp = H / f'tmp_{pid}'; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir()
    async def go():
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
            pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
            await pg.set_content(html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
            for i in (only if only is not None else range(round(T * FPS))):
                await pg.evaluate(f'seek({i / FPS})'); await pg.screenshot(path=str(tmp / f'{i:04d}.png'))
            await b.close()
    asyncio.run(go())
    if only is not None: return tmp
    ff('-framerate', FPS, '-i', tmp / '%04d.png', '-ss', ss, '-i', MK / f'{mus}.mp3',
       '-filter_complex', f'[0:v]format=yuv420p[v];[1:a]atrim=0:{T},asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,afade=t=in:st=0:d=0.6,afade=t=out:st={T - 2.5}:d=2.5[a]',
       '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-r', FPS, '-c:a', 'aac', '-b:a', '192k', '-t', T, '-movflags', '+faststart', OUT / f'{pid}.mp4')
    ff('-ss', 2.4, '-i', OUT / f'{pid}.mp4', '-frames:v', 1, '-q:v', 2, OUT / f'{pid}-capa.jpg')
    ff('-i', OUT / f'{pid}-capa.jpg', '-vf', 'crop=1080:1350:0:200', '-q:v', 2, OUT / f'{pid}-capa45.jpg')
    shutil.rmtree(tmp)

"""Quadra de tênis vista de cima (horizontal: você à esquerda, adversário à direita), em metros oficiais (ITF).
Comprimento 23,77 m · largura de duplas 10,97 m · simples 8,23 m · linha de saque a 6,40 m da rede.
Elementos (setas, bola, jogadores, zonas) em coordenadas da quadra; com anim=True saem com CSS animation."""
import math
L, W, SGL = 23.77, 10.97, 1.37          # comprimento, largura, recuo da lateral de simples
NET = L / 2; SV = 6.40
VB = (-2.6, -1.9, L + 5.2, W + 3.8)    # viewBox
LIME, INK, PET, PET2, GREEN, RED = '#DDF247', '#0A0A0A', '#0E4D64', '#0A3A4C', '#3DDC84', '#FF5A4E'

def base(lines='#FFFFFF'):
    s1, s2 = SGL, W - SGL
    ln = f'stroke="{lines}" stroke-width=".09" fill="none"'
    return f'''<rect x="{VB[0]}" y="{VB[1]}" width="{VB[2]}" height="{VB[3]}" rx=".6" fill="{PET2}"/>
<rect x="0" y="0" width="{L}" height="{W}" fill="{PET}"/>
<rect x="0" y="0" width="{L}" height="{W}" {ln}/>
<line x1="0" y1="{s1}" x2="{L}" y2="{s1}" {ln}/><line x1="0" y1="{s2}" x2="{L}" y2="{s2}" {ln}/>
<line x1="{NET - SV}" y1="{s1}" x2="{NET - SV}" y2="{s2}" {ln}/><line x1="{NET + SV}" y1="{s1}" x2="{NET + SV}" y2="{s2}" {ln}/>
<line x1="{NET - SV}" y1="{W / 2}" x2="{NET + SV}" y2="{W / 2}" {ln}/>
<line x1="0" y1="{W / 2}" x2=".3" y2="{W / 2}" {ln}/><line x1="{L - .3}" y1="{W / 2}" x2="{L}" y2="{W / 2}" {ln}/>
<line x1="{NET}" y1="-.914" x2="{NET}" y2="{W + .914}" stroke="#FFFFFF" stroke-width=".16" stroke-dasharray=".05 .12"/>
<line x1="{NET}" y1="-.914" x2="{NET}" y2="{W + .914}" stroke="#FFFFFF" stroke-width=".05"/>
<circle cx="{NET}" cy="-.914" r=".16" fill="#fff"/><circle cx="{NET}" cy="{W + .914}" r=".16" fill="#fff"/>'''

def _a(anim, kind, dur, t0, extra=''):
    return f'animation:{kind} {dur:.2f}s cubic-bezier(.3,.7,.2,1) {t0:.2f}s both{extra}' if anim is not None else ''

def arrow(pts, color=LIME, dashed=False, t0=None, dur=.7, w=.22, curve=None, head=True):
    """pts: [(x,y),(x,y)] ou com curve=(cx,cy) para curva (lob)."""
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    d = f'M{x1},{y1} Q{curve[0]},{curve[1]} {x2},{y2}' if curve else 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
    tx, ty = (curve if curve else pts[-2])
    ang = math.atan2(y2 - ty, x2 - tx); hl = .75
    p1 = (x2 - hl * math.cos(ang - .45), y2 - hl * math.sin(ang - .45)); p2 = (x2 - hl * math.cos(ang + .45), y2 - hl * math.sin(ang + .45))
    dash = 'stroke-dasharray:.35 .3;' if dashed else ''
    if t0 is None:
        path = f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" style="{dash}"/>'
        hd = f'<polygon points="{x2},{y2} {p1[0]:.2f},{p1[1]:.2f} {p2[0]:.2f},{p2[1]:.2f}" fill="{color}"/>' if head else ''
        return path + hd
    # animado: desenha com uma máscara (o traço tracejado continua tracejado)
    mid = f'm{abs(hash((d, t0))) % 10**8}'
    path = (f'<mask id="{mid}"><path d="{d}" fill="none" stroke="#fff" stroke-width="{w * 3}" pathLength="1" '
            f'style="stroke-dasharray:1 1;stroke-dashoffset:1;animation:draw {dur:.2f}s cubic-bezier(.4,0,.2,1) {t0:.2f}s both"/></mask>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" mask="url(#{mid})" style="{dash}"/>')
    hd = (f'<polygon points="{x2},{y2} {p1[0]:.2f},{p1[1]:.2f} {p2[0]:.2f},{p2[1]:.2f}" fill="{color}" '
          f'style="animation:fade .15s linear {t0 + dur - .08:.2f}s both"/>') if head else ''
    return path + hd

def player(x, y, label, color=LIME, t0=None, moves=None, tc=INK, below=False):
    """moves: [(t, x, y), ...] em segundos absolutos; precisa de t0 para aparecer."""
    ly = 1.25 if below else -.95
    g = (f'<circle r=".62" fill="{color}" stroke="{INK}" stroke-width=".12"/>'
         f'<text y="{ly}" text-anchor="middle" font-family="JB" font-weight="700" font-size=".78" fill="#fff" '
         f'style="paint-order:stroke;stroke:{PET2};stroke-width:.22">{label}</text>')
    if not moves:
        an = f'animation:pop .35s {t0:.2f}s both;' if t0 is not None else ''
        return f'<g style="transform:translate({x}px,{y}px)"><g style="transform-box:fill-box;transform-origin:center;{an}">{g}</g></g>'
    name = f'mv{abs(hash((label, tuple(moves)))) % 10**8}'
    T0, T1 = moves[0][0], moves[-1][0]
    kf = ''.join(f'{(t - T0) / (T1 - T0) * 100:.1f}%{{transform:translate({mx}px,{my}px)}}' for t, mx, my in moves)
    return (f'<style>@keyframes {name}{{{kf}}}</style>'
            f'<g style="transform:translate({moves[0][1]}px,{moves[0][2]}px);animation:{name} {T1 - T0:.2f}s ease-in-out {T0:.2f}s both">{g}</g>')

def ball(path, t0, dur, curve=None, r=.3):
    """bola andando de path[0] a path[-1] (reta ou curva quadrática), com sombra de brilho."""
    (x1, y1), (x2, y2) = path[0], path[-1]
    n = 12; pts = []
    for i in range(n + 1):
        u = i / n
        if curve:
            x = (1 - u) ** 2 * x1 + 2 * (1 - u) * u * curve[0] + u * u * x2; y = (1 - u) ** 2 * y1 + 2 * (1 - u) * u * curve[1] + u * u * y2
        else:
            x = x1 + (x2 - x1) * u; y = y1 + (y2 - y1) * u
        pts.append((x, y))
    name = f'b{abs(hash((tuple(pts), t0))) % 10**8}'
    kf = ''.join(f'{i / n * 100:.1f}%{{transform:translate({x:.2f}px,{y:.2f}px)}}' for i, (x, y) in enumerate(pts))
    return (f'<style>@keyframes {name}{{{kf}}}</style>'
            f'<g style="animation:bout .2s linear {t0 + dur + .3:.2f}s both"><g style="transform:translate({x1}px,{y1}px);animation:{name} {dur:.2f}s linear {t0:.2f}s both">'
            f'<circle r="{r * 2.2}" fill="{LIME}" opacity=".25"/><circle r="{r}" fill="{LIME}" stroke="{INK}" stroke-width=".06"/></g></g>')

def zone(x, y, w, h, color, label='', t0=None, lsize=.8, lpos=None):
    st = f'animation:fade .35s {t0:.2f}s both' if t0 is not None else ''
    lx, ly = lpos or (x + w / 2, y + h / 2 + lsize * .35)
    lab = (f'<text x="{lx}" y="{ly}" text-anchor="middle" font-family="JB" font-weight="700" font-size="{lsize}" fill="{color}" '
           f'style="paint-order:stroke;stroke:{PET2};stroke-width:.2;letter-spacing:.05em">{label}</text>') if label else ''
    return (f'<g style="{st}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx=".25" fill="{color}" fill-opacity=".22" '
            f'stroke="{color}" stroke-width=".08" stroke-dasharray=".3 .2"/>{lab}</g>')

def xmark(x, y, color=RED, t0=None, s=.7):
    st = f'animation:pop .3s {t0:.2f}s both;transform-box:fill-box;transform-origin:center' if t0 is not None else ''
    return (f'<g style="{st}"><path d="M{x - s},{y - s} L{x + s},{y + s} M{x + s},{y - s} L{x - s},{y + s}" stroke="{color}" '
            f'stroke-width=".32" stroke-linecap="round"/></g>')

def label(x, y, txt, color='#fff', size=.8, t0=None, anchor='middle'):
    st = f'animation:fade .3s {t0:.2f}s both' if t0 is not None else ''
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="JB" font-weight="700" font-size="{size}" fill="{color}" '
            f'style="paint-order:stroke;stroke:{PET2};stroke-width:.22;letter-spacing:.04em;{st}">{txt}</text>')

def svg(inner, width=960, extra_style=''):
    vb = ' '.join(f'{v:.2f}' for v in VB)
    h = width * VB[3] / VB[2]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{width}" height="{h:.0f}" style="display:block;{extra_style}">{base()}{inner}</svg>'

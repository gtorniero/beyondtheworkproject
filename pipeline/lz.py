"""Lançamento Retrozap (09/12): motor de vídeo 9:16 e quadros estáticos.
Tela REAL do produto (gravação do site com o grupo/casal de demonstração, selo de teste escondido), cards reais exportados do app,
vídeo real "como exportar" do site. Sem voz, sem rosto, música de banco Mixkit. Até 7 palavras por tela.
Uso: import lz; lz.video(spec, out_mp4); lz.still(html_body, out_png, w, h)"""
import asyncio, subprocess, sys, json, hashlib
from pathlib import Path
L = Path(__file__).resolve().parent; W = L.parent; sys.path.insert(0, str(W / 'n1')); _argv = sys.argv; sys.argv = sys.argv[:1]
import kvx
sys.argv = _argv
K = kvx.K; MK = W.parent / 'mk'; RZOUT = W / 'rz' / 'out'
REC = {'grupo': L / 'rec2-grupo' / 'rec.webm', 'casal': L / 'rec2-casal' / 'rec.webm'}
EXP = Path('/home/user/gtorniero/retrozap/public/assets/como-exportar-v1.mp4')
LOGO = K.svg(W / 'n1' / 'rz-logo-g.svg', h=54)
NOITE, MANGA, CHICLETE, UVA, ACAI, PISCINA = '#1A0B2E', '#FFC23C', '#FF4F8B', '#A98BFF', '#3D1A5C', '#2EC4F1'
CSS = K.FONTS + """*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent;overflow:hidden;font-family:'DM Sans',sans-serif;color:#fff}
.a{position:absolute}.hd{font-family:'Bricolage Grotesque',sans-serif;font-weight:800;letter-spacing:-.035em;line-height:1.02}
.blob{position:absolute;border-radius:50%;filter:blur(150px)}"""
# celular: tela 640 x 1385 (proporção 390x844), borda 18
PX, PY, PW, PH = 220, 520, 640, 1386

def hl(s, c=MANGA):
    return s.replace('*', f'<span style="color:{c}">', 1).replace('*', '</span>', 1)

def bg_html(w=1080, h=1920, tint=CHICLETE):
    return (f'<div class="a" style="inset:0;background:{NOITE}"></div><div class="blob" style="left:-360px;top:-300px;width:900px;height:900px;background:{UVA};opacity:.35"></div>'
            f'<div class="blob" style="right:-380px;bottom:-260px;width:980px;height:980px;background:{tint};opacity:.30"></div>')

def frame_html(cap, sub='', phone=True, top=150, size=92):
    b = f'<div class="a" style="left:64px;top:62px">{LOGO}</div>'
    b += f'<div class="a hd" style="left:64px;right:64px;top:{top}px;font-size:{size}px">{hl(cap)}</div>'
    if sub: b += f'<div class="a" style="left:64px;right:64px;top:{top + (size * 2.15 if len(cap) > 22 else size * 1.15) + 18}px;font-size:40px;font-weight:600;color:#E9DDF7">{sub}</div>'
    if phone:
        b += (f'<div class="a" style="left:{PX - 18}px;top:{PY - 18}px;width:{PW + 36}px;height:{PH + 36}px;border-radius:78px;border:18px solid #0B0614;'
              f'box-shadow:0 0 0 3px rgba(255,255,255,.22),0 60px 140px rgba(0,0,0,.6)"></div>'
              f'<div class="a" style="left:{PX + PW // 2 - 90}px;top:{PY + 14}px;width:180px;height:40px;border-radius:24px;background:#0B0614"></div>')
    return b

def cta_html(cap, btn, url='retrozap.com.br', small='', tint=CHICLETE):
    return (bg_html(tint=tint) + f'<div class="a" style="left:64px;top:62px">{LOGO}</div>'
            f'<div class="a hd" style="left:64px;right:64px;top:520px;font-size:118px;text-align:center">{hl(cap)}</div>'
            f'<div class="a" style="left:110px;right:110px;top:1150px;height:170px;border-radius:40px;background:{MANGA};color:{NOITE};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:64px">{btn}</div>'
            f'<div class="a" style="left:0;right:0;top:1360px;text-align:center;font-family:\'JetBrains Mono\',monospace;font-weight:700;font-size:40px;letter-spacing:.06em">{url}</div>'
            + (f'<div class="a" style="left:90px;right:90px;top:1460px;text-align:center;font-size:40px;font-weight:600;color:#E9DDF7">{small}</div>' if small else ''))

async def _shots(jobs):
    async with K.async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        for html, out, w, h, transparent in jobs:
            await pg.set_viewport_size({'width': w, 'height': h})
            await pg.set_content(f'<!doctype html><meta charset="utf-8"><style>{CSS}body{{width:{w}px;height:{h}px}}</style><div class="a" style="inset:0">{html}</div>')
            await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(120)
            await pg.screenshot(path=str(out), omit_background=transparent)
        await b.close()

def shots(jobs): asyncio.run(_shots(jobs))

def run(cmd): subprocess.run(cmd, check=True)

def media_clip(m, dur, out):
    """gera um mp4 1080x1920 só com a mídia já posicionada (fundo transparente não existe em mp4: usamos chroma preto e overlay depois)."""
    kind = m[0]
    if kind == 'rec':  # ('rec', 'grupo', t0)
        vf = f'crop=390:844:0:0,scale={PW}:{PH}:flags=lanczos,unsharp=5:5:0.6,fps=30'
        run(['ffmpeg', '-y', '-v', 'error', '-ss', str(m[2]), '-i', str(REC[m[1]]), '-t', str(dur), '-vf', vf, '-an', '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', str(out)])
    elif kind == 'exp':  # ('exp', t0): vídeo real "como exportar", recortado na região do celular
        vf = f'crop=314:680:203:450,scale={PW}:{PH}:flags=lanczos,fps=30'
        run(['ffmpeg', '-y', '-v', 'error', '-ss', str(m[1]), '-i', str(EXP), '-t', str(dur), '-vf', vf, '-an', '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', str(out)])
    elif kind == 'img':  # ('img', path, zoom_ate)
        z = m[2] if len(m) > 2 else 1.06; n = int(dur * 30)
        from PIL import Image
        im = Image.open(m[1]).convert('RGB'); px = im.getpixel((4, 4)); col = '0x%02X%02X%02X' % px
        vf = f"scale={PW * 2}:-2,pad={PW * 2}:{PH * 2}:0:(oh-ih)/2:color={col},zoompan=z='1+({z}-1)*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={PW}x{PH}:fps=30"
        run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', str(m[1]), '-t', str(dur), '-vf', vf, '-an', '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', str(out)])

def video(spec, out, music='1063', mstart=0.0, tmp=None):
    """spec: lista de cenas {dur, cap, sub?, media?(tupla) | cta:(cap,btn,small)}"""
    out = Path(out); tmp = Path(tmp or (L / 'tmp' / out.stem)); tmp.mkdir(parents=True, exist_ok=True)
    jobs = []
    for i, s in enumerate(spec):
        if 'cta' in s:
            jobs.append((cta_html(*s['cta']), tmp / f'c{i}.png', 1080, 1920, False))
        else:
            jobs.append((bg_html(tint=s.get('tint', CHICLETE)), tmp / f'b{i}.png', 1080, 1920, False))
            jobs.append((frame_html(s['cap'], s.get('sub', ''), size=s.get('size', 92)), tmp / f'f{i}.png', 1080, 1920, True))
    shots(jobs); segs = []
    for i, s in enumerate(spec):
        d = s['dur']; seg = tmp / f's{i}.mp4'
        if 'cta' in s:
            run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', str(tmp / f'c{i}.png'), '-t', str(d), '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-crf', '16', str(seg)])
        else:
            mc = tmp / f'm{i}.mp4'; media_clip(s['media'], d, mc)
            fc = (f'[0:v][1:v]overlay={PX}:{PY}[a];[a][2:v]overlay=0:0,fps=30,format=yuv420p[v]')
            run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-t', str(d), '-i', str(tmp / f'b{i}.png'), '-i', str(mc), '-loop', '1', '-t', str(d), '-i', str(tmp / f'f{i}.png'),
                 '-filter_complex', fc, '-map', '[v]', '-t', str(d), '-c:v', 'libx264', '-crf', '16', str(seg)])
        segs.append(seg)
    lst = tmp / 'list.txt'; lst.write_text(''.join(f"file '{p}'\n" for p in segs))
    silent = tmp / 'v.mp4'; run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(silent)])
    T = sum(s['dur'] for s in spec)
    run(['ffmpeg', '-y', '-v', 'error', '-i', str(silent), '-ss', str(mstart), '-i', str(MK / f'{music}.mp3'), '-map', '0:v', '-map', '1:a', '-t', str(T),
         '-af', f'volume=0.85,afade=t=in:d=0.3,afade=t=out:st={T - 1.2}:d=1.2', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(out)])
    return out

def still(html, out, w=1080, h=1920):
    shots([(html, out, w, h, False)]); return out

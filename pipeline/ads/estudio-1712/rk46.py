"""Briefing compra do relatório (16/12), pares 2 e 3, montados SEM pessoa (Gui, 17/12: "monta sem pessoa").
ADC-RK-46 "No corredor da loja" (15 s) e ADC-RK-47 "A raquete que já está na bolsa" (12 s), cada um P (com preço) e S (sem preço).
Cenas de quadra: vídeos Mixkit (licença livre). Telas: captura real do teste e da prévia grátis (sportdna.com.br/racket), marcas borradas, sem preço na tela.
Sem voz (legendas grandes); música Mixkit gerada à parte e colada no vídeo pronto (áudio inteiro).
Formatos: 9:16, 4:5, 1:1 e 16:9. Uso: python3 rk46.py [RK-46|RK-47] [P|S] [fmt]"""
import sys, asyncio, base64, subprocess, shutil
from pathlib import Path
from PIL import Image
from playwright.async_api import async_playwright
H = Path(__file__).resolve().parent; S = H.parent / 'social'; OUT = H / 'out46'; OUT.mkdir(exist_ok=True); TMP = H / 'tmp46'; TMP.mkdir(exist_ok=True)
CAP = H.parent / 'cap'; CL = H / 'clips'; MK2 = H.parent / 'mk2'; MUS = H / 'mk'
FPS = 30; LIME, INK = '#DDF247', '#0A0A0A'
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(Path(p).read_bytes()).decode()
def font(fam, f, w): return f"@font-face{{font-family:'{fam}';src:url({b64(S / 'pipeline/fonts' / f, 'font/woff2')}) format('woff2');font-weight:{w}}}"
FONTS = font('Archivo', 'Archivo-800.woff2', 800) + font('DM Sans', 'DMSans-var.woff2', '100 900') + font('JB', 'JBMono-var.woff2', '100 900')
LOGO = b64(S / 'pipeline/assets/sportdna/racketdna-logo-fundo-escuro.svg', 'image/svg+xml')
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
FECHO = {'P': 'Prévia grátis. Relatório completo opcional por R$&nbsp;24,99, pagamento único.', 'S': 'Prévia grátis. Relatório completo opcional, pago uma só vez.'}
FMT = {'9x16': (1080, 1920), '4x5': (1080, 1350), '1x1': (1080, 1080), '16x9': (1920, 1080)}
SUF = {'9x16': 'reels-stories-9x16', '4x5': 'video-feed-4x5', '1x1': 'video-feed-coluna-1x1', '16x9': 'video-instream-16x9'}
IMG = {'jogo': CAP / 'v4/jogo.png', 'raq': CAP / 'v4/raq.png', 'raq2': CAP / 'v4/raq2.png', 'prev': CAP / 'v3/v3_raq.png', 'traz': CAP / 'v3/v3_traz.png'}
# alvo do toque (px da captura 2,5x) e foco vertical (px)
TAP = {'jogo': (450, 1050), 'raq': (650, 1130)}
FOCUS = {'jogo': 860, 'raq': 1000, 'raq2': 900, 'prev': 560, 'traz': 180}

AD = {
 'RK-46': dict(T=15.0, mus='349', ss=8,
   clips=[(0, 2.0, CL / '45495.mp4', 0.2), (2.0, 3.5, CL / '869.mp4', 2.0), (3.5, 5.0, CL / '880.mp4', 1.0)],
   caps=[(0.15, 2.0, 'Qual raquete você *levaria?*'), (2.15, 5.0, 'Você joga no fundo *ou sobe pra rede?*'), (5.1, 11.0, 'O RACKET DNA compara seu perfil com *183 raquetes medidas.*')],
   screens=[(5.0, 7.2, 'jogo', True), (7.2, 9.0, 'raq', True), (9.0, 11.0, 'prev', False)], close=11.0, close_line_from=11.0),
 'RK-47': dict(T=12.0, mus='33', ss=6,
   clips=[(0, 2.0, MK2 / 'v14057.mp4', 4.0)],
   caps=[(0.15, 2.0, 'E se você já tiver *a raquete certa?*'), (2.15, 5.0, 'Comece pela que *você já usa.*'), (5.1, 9.0, 'Veja o que ela traz *pro seu jogo.*')],
   screens=[(2.0, 3.6, 'raq', True), (3.6, 5.0, 'raq2', False), (5.0, 9.0, 'prev', 'hl')], close=9.0, close_line_from=8.0),
}

def hl(s):
    import re
    return re.sub(r'\*(.+?)\*', rf'<span style="color:{LIME}">\1</span>', s)

def lay(fmt):
    W, Hh = FMT[fmt]
    if fmt == '16x9':
        return dict(W=W, H=Hh, cap=(80, 300, 820, 64), card=(1000, 60, 840, 960), close=(80, 120, 900), fs=64)
    if fmt == '1x1':
        return dict(W=W, H=Hh, cap=(60, 50, 960, 54), card=(225, 170, 630, 720), close=(60, 90, 960), fs=54)
    if fmt == '4x5':
        return dict(W=W, H=Hh, cap=(60, 60, 960, 64), card=(200, 330, 680, 800), close=(60, 120, 960), fs=64)
    return dict(W=W, H=Hh, cap=(60, 250, 960, 76), card=(90, 540, 900, 880), close=(60, 340, 960), fs=76)

def layer(ad, var, fmt):
    a = AD[ad]; L = lay(fmt); W, Hh = L['W'], L['H']; cx, cy, cw, ch = L['card']; T = a['T']
    sc = ''
    # telas reais
    for t0, t1, key, act in a['screens']:
        im = Image.open(IMG[key]); iw, ih = im.size; s = cw / iw; vh = ch / s
        fy = FOCUS[key]; top = max(0, min(ih - vh, fy - vh / 2)) if ih > vh else 0
        dh = min(ch, ih * s)
        body = f'<img src="{b64(IMG[key], "image/png")}" style="position:absolute;left:0;top:{-top * s:.0f}px;width:{cw}px">'
        if act is True and key in TAP:
            px, py = TAP[key]; x, y = px * s, (py - top) * s
            body += (f'<div class="ptr" style="left:{x:.0f}px;top:{y:.0f}px;animation:ptrin .5s {t0 + .25:.2f}s both,tap .35s {t0 + .9:.2f}s both"></div>')
        if act == 'hl':
            body += f'<div style="position:absolute;left:{40 * s:.0f}px;right:{40 * s:.0f}px;top:{(470 - top) * s:.0f}px;height:{295 * s:.0f}px;border:5px solid {LIME};border-radius:14px;box-shadow:0 0 0 9999px rgba(10,10,10,.35);animation:fade .4s {t0 + .8:.2f}s both"></div>'
        sc += scene(t0, t1, f'<div class="card" style="left:{cx}px;top:{cy + (ch - dh) / 2:.0f}px;width:{cw}px;height:{dh:.0f}px;animation:pop .45s {t0 + .05:.2f}s both">{body}</div>')
    # legendas grandes
    x, y, w, fs = L['cap']
    for t0, t1, txt in a['caps']:
        sc += scene(t0, t1, f'<div class="cap" style="left:{x}px;top:{y}px;width:{w}px;font-size:{fs}px;animation:rise .35s {t0:.2f}s both">{hl(txt)}</div>')
    # fechamento
    c0 = a['close']; xx, bot, ww = L['close']
    big = fmt in ('9x16', '4x5')
    sc += scene(c0, T + .5, f'''<div class="a" style="inset:0;background:radial-gradient(circle at 30% 30%,#0E4D64 0,transparent 60%),{INK};animation:fade .3s {c0:.2f}s both"></div>
      <img class="a" src="{LOGO}" style="left:{xx}px;top:{bot if fmt != '16x9' else 80}px;height:{70 if big else 56}px;animation:fade .3s {c0:.2f}s both">
      <div class="a t" style="left:{xx}px;width:{ww}px;top:{(bot + 140) if fmt != '16x9' else 200}px;font-size:{110 if big else 84}px;animation:rise .4s {c0 + .1:.2f}s both">Faça o teste <span style="color:{LIME}">grátis.</span></div>
      <div class="a btn" style="left:{xx}px;top:{(bot + (420 if big else 330)) if fmt != '16x9' else 440}px;font-size:{56 if big else 46}px;animation:pop .45s {c0 + .4:.2f}s both,pulse 1s ease-in-out {c0 + 1.1:.2f}s 2">Fazer o teste grátis →</div>
      <div class="a m" style="left:{xx}px;top:{(bot + (590 if big else 470)) if fmt != '16x9' else 600}px;font-size:28px;color:{LIME};animation:fade .4s {c0 + .6:.2f}s both">SPORTDNA.COM.BR/RACKET</div>''')
    # linha de preço/fechamento: legível desde close_line_from, na base
    lf = a['close_line_from']
    sc += scene(lf, T + .5, f'<div class="fecho" style="left:{xx}px;width:{ww if fmt != "16x9" else 860}px;bottom:{bot if fmt == "9x16" else 60}px;font-size:{40 if big else 34}px;animation:fade .3s {lf:.2f}s both">{FECHO[var]}</div>', z=5)
    css = FONTS + f'''*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{Hh}px;overflow:hidden;background:transparent;font-family:'DM Sans',sans-serif;color:#fff}}
.a{{position:absolute}}.sc{{position:absolute;inset:0;visibility:hidden}}
.t{{font-family:Archivo;font-weight:800;letter-spacing:-.03em;line-height:1.02}}
.m{{font-family:JB;font-weight:700;letter-spacing:.1em}}
.cap{{position:absolute;font-family:Archivo;font-weight:800;letter-spacing:-.02em;line-height:1.08;text-shadow:0 4px 24px rgba(0,0,0,.65);background:rgba(10,10,10,.55);padding:18px 24px;border-radius:20px}}
.card{{position:absolute;overflow:hidden;border-radius:30px;background:#EEF3F5;box-shadow:0 40px 90px rgba(0,0,0,.6);border:6px solid #fff}}
.ptr{{position:absolute;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;background:rgba(221,242,71,.55);border:4px solid #0A0A0A}}
.btn{{background:{LIME};color:{INK};font-family:Archivo;font-weight:800;border-radius:24px;padding:24px 38px;white-space:nowrap}}
.fecho{{position:absolute;background:rgba(10,10,10,.82);border-left:8px solid {LIME};padding:18px 22px;font-weight:700;line-height:1.3;border-radius:12px}}
@keyframes on{{from{{visibility:visible}}to{{visibility:visible}}}}
@keyframes pop{{0%{{opacity:0;transform:translateY(30px) scale(.94)}}100%{{opacity:1;transform:none}}}}
@keyframes rise{{0%{{opacity:0;transform:translateY(24px)}}100%{{opacity:1;transform:none}}}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes ptrin{{from{{opacity:0;transform:translate(120px,160px)}}to{{opacity:1;transform:none}}}}
@keyframes tap{{0%{{transform:scale(1)}}50%{{transform:scale(.7)}}100%{{transform:scale(1)}}}}
@keyframes pulse{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.04)}}}}
'''
    js = "<script>window.seek=t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000});</script>"
    return f'<!doctype html><meta charset="utf-8"><style>{css}</style>{sc}{js}'

def scene(t0, t1, body, z=1):
    return f'<div class="sc" style="z-index:{z};animation:on {t1 - t0:.2f}s linear {t0:.2f}s 1 none">{body}</div>'

def bg(ad, fmt, d):
    a = AD[ad]; W, Hh = FMT[fmt]; T = a['T']; segs = []
    for i, (t0, t1, clip, ss) in enumerate(a['clips']):
        o = d / f'c{i}.mp4'; n = round((t1 - t0) * FPS)
        ff('-ss', ss, '-t', t1 - t0 + .6, '-i', clip, '-vf', f"fps={FPS},scale={W}:{Hh}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{Hh},eq=brightness=-0.08:saturation=1.05",
           '-c:v', 'libx264', '-preset', 'medium', '-crf', 17, '-pix_fmt', 'yuv420p', '-an', '-frames:v', n, o); segs.append(o)
    rest = T - a['clips'][-1][1]
    o = d / 'dark.mp4'; ff('-f', 'lavfi', '-i', f'color=c=0x0F1A1F:s={W}x{Hh}:d={rest + 1}:r={FPS}', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-frames:v', round(rest * FPS), o); segs.append(o)
    (d / 'l.txt').write_text(''.join(f"file '{s}'\n" for s in segs))
    ff('-f', 'concat', '-safe', '0', '-i', d / 'l.txt', '-c', 'copy', d / 'bg.mp4')

async def render(ad, var, fmt, only=None):
    a = AD[ad]; W, Hh = FMT[fmt]; T = a['T']; v = f'ADC-{ad}-{var}-v1'
    d = TMP / f'{v}-{fmt}'; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True); fr = d / 'fr'; fr.mkdir()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = await b.new_page(viewport={'width': W, 'height': Hh})
        await pg.set_content(layer(ad, var, fmt)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        for i in (only if only is not None else range(round(T * FPS))):
            await pg.evaluate(f'seek({i / FPS})'); await pg.screenshot(path=str(fr / f'{i:04d}.png'), omit_background=True)
        await b.close()
    if only is not None: return fr
    bg(ad, fmt, d)
    silent = d / 'v.mp4'
    ff('-i', d / 'bg.mp4', '-framerate', FPS, '-i', fr / '%04d.png', '-filter_complex', '[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v]', '-map', '[v]',
       '-c:v', 'libx264', '-crf', 18, '-preset', 'medium', '-r', FPS, '-t', T, silent)
    wav = d / 'a.wav'
    ff('-ss', a['ss'], '-i', MUS / f"{a['mus']}.mp3", '-filter_complex', f'[0:a]atrim=0:{T},asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,afade=t=in:st=0:d=0.4,afade=t=out:st={T - 1.8}:d=1.8[a]', '-map', '[a]', wav)
    outp = OUT / f'{v}_{SUF[fmt]}.mp4'
    ff('-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', outp)
    if fmt in ('9x16', '4x5'):
        ff('-ss', 0.9, '-i', outp, '-frames:v', 1, '-q:v', 2, OUT / f'{v}_capa-{fmt.replace("x", "x")}.jpg')
    shutil.rmtree(fr)
    print('ok', v, fmt, flush=True)

if __name__ == '__main__':
    ads = [sys.argv[1]] if len(sys.argv) > 1 and sys.argv[1] != 'all' else list(AD)
    vs = [sys.argv[2]] if len(sys.argv) > 2 else ['P', 'S']
    fs = [sys.argv[3]] if len(sys.argv) > 3 else list(FMT)
    for ad in ads:
        for var in vs:
            for f in fs: asyncio.run(render(ad, var, f))

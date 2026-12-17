"""Briefs do Growth de 17/12 (revisão semanal), formato principal para a Mesa:
B1 ADC-RK-20-D-v1 / ADC-RK-20-E-v1: vídeo 9:16 de 15 s, ganchos novos sobre o corpo do RK-20-A, com a prévia NOVA do site (DNA de jogo + as 10 raquetes do perfil).
B2 ADC-RK-20-F-v1: estático 1:1 "Não compre antes do teste".
B3 ADC-RK-02-v3: o mesmo motion do RK-02-v2 com os números de hoje (R$ 24,99, 776 avaliações, 3 min). O v2 ainda mostra R$ 19,99 e 670.
B4 ADC-SF-13-v3: o SF-13-v2 com a oferta "Relatório completo R$ 19,99" na última cena.
Uso: python3 b17.py [rk20d rk20e rk20f rk02 sf13]"""
import sys, asyncio, base64, subprocess, shutil, re
from pathlib import Path
from playwright.async_api import async_playwright
H = Path(__file__).resolve().parent; SC = H.parent; S = SC / 'social'; OUT = H / 'out17'; OUT.mkdir(exist_ok=True); TMP = H / 'tmp17'; TMP.mkdir(exist_ok=True)
CAP = SC / 'cap'; CL = H / 'clips'; MUS = H / 'mk'; AP = S / 'ads/aprovados/sportdna'
FPS = 30; LIME, INK, PET = '#DDF247', '#0A0A0A', '#0E4D64'
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(Path(p).read_bytes()).decode()
def font(fam, f, w): return f"@font-face{{font-family:'{fam}';src:url({b64(S / 'pipeline/fonts' / f, 'font/woff2')}) format('woff2');font-weight:{w}}}"
FONTS = font('Archivo', 'Archivo-800.woff2', 800) + font('DM Sans', 'DMSans-var.woff2', '100 900') + font('JB', 'JBMono-var.woff2', '100 900') + font('Syne', 'Syne-800.woff2', 800)
LOGO = b64(S / 'pipeline/assets/sportdna/racketdna-logo-fundo-escuro.svg', 'image/svg+xml')
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
def dur(p, st): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', st, '-show_entries', 'stream=duration', '-of', 'csv=p=0', str(p)]).decode().split()[0])
BASE_CSS = FONTS + f'''*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;background:transparent;font-family:'DM Sans',sans-serif;color:#fff}}
.a{{position:absolute}}.sc{{position:absolute;inset:0;visibility:hidden}}
.t{{font-family:Archivo;font-weight:800;letter-spacing:-.025em;line-height:1.16}}
.m{{font-family:JB;font-weight:700;letter-spacing:.1em}}
.cx{{display:inline-block;background:{INK};color:#fff;padding:2px 22px 8px;margin:0 0 10px;opacity:0;animation:pop .32s cubic-bezier(.2,.8,.2,1) var(--d) both}}
.cxa{{background:{LIME};color:{INK}}}
.card{{position:absolute;overflow:hidden;border-radius:34px;background:#EEF3F5;box-shadow:0 40px 100px rgba(0,0,0,.6);border:6px solid #fff}}
.btn{{background:{LIME};color:{INK};font-family:Archivo;font-weight:800;border-radius:999px;display:flex;align-items:center;justify-content:center}}
@keyframes on{{from{{visibility:visible}}to{{visibility:visible}}}}
@keyframes pop{{0%{{opacity:0;transform:translateY(26px) scale(.92)}}70%{{opacity:1;transform:translateY(-3px) scale(1.03)}}100%{{opacity:1;transform:none}}}}
@keyframes rise{{0%{{opacity:0;transform:translateY(40px)}}100%{{opacity:1;transform:none}}}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes zoomin{{from{{transform:scale(1)}}to{{transform:scale(1.06)}}}}
@keyframes pulse{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.04)}}}}
'''
JS = "<script>window.seek=t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000});</script>"
def scene(t0, t1, body, z=1): return f'<div class="sc" style="z-index:{z};animation:on {t1 - t0:.2f}s linear {t0:.2f}s 1 none">{body}</div>'
def words(lines, t0, step=.11):
    """lines: [(texto, destaque)]; cada palavra numa caixa, entrando uma a uma."""
    out = []; i = 0
    for txt, hl in lines:
        ws = []
        for w in txt.split(' '):
            ws.append(f'<span class="cx{" cxa" if hl else ""}" style="--d:{t0 + i * step:.2f}s">{w}</span>'); i += 1
        out.append(' '.join(ws))
    return '<br>'.join(out)
async def frames(html, d, n, W=1080, Hh=1920, transp=True):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = await b.new_page(viewport={'width': W, 'height': Hh})
        await pg.set_content(html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        for i in (n if isinstance(n, list) else range(n)):
            await pg.evaluate(f'seek({i / FPS})'); await pg.screenshot(path=str(d / f'{i:04d}.png'), omit_background=transp)
        await b.close()
def music(mus, ss, T, wav):
    ff('-ss', ss, '-i', MUS / f'{mus}.mp3', '-filter_complex', f'[0:a]atrim=0:{T},asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,afade=t=in:st=0:d=0.3,afade=t=out:st={T - 1.8}:d=1.8[a]', '-map', '[a]', wav)

# ---------------- B1 · RK-20-D / RK-20-E ----------------
def card(img, x, y, w, t0, top=0, h=None, rot=0):
    hh = f'height:{h}px;' if h else ''
    return (f'<div class="card" style="left:{x}px;top:{y}px;width:{w}px;{hh}transform:rotate({rot}deg);animation:rise .5s cubic-bezier(.2,.8,.2,1) {t0:.2f}s both">'
            f'<img src="{b64(img, "image/png")}" style="display:block;width:100%;margin-top:{-top}px"></div>')
def endcard(t0, T, l1, l2):
    return scene(t0, T + .5, f'''<div class="a" style="inset:0;background:{INK};animation:fade .25s {t0:.2f}s both"></div>
      <div class="a" style="width:900px;height:900px;border-radius:50%;filter:blur(160px);background:{PET};opacity:.85;left:-300px;top:-250px;animation:fade .25s {t0:.2f}s both"></div>
      <div class="a" style="left:0;right:0;top:330px;display:flex;justify-content:center;animation:fade .3s {t0:.2f}s both"><img src="{LOGO}" style="height:78px"></div>
      <div class="a t" style="left:70px;right:70px;top:520px;font-size:124px;line-height:1.02;text-align:center;animation:rise .45s {t0 + .1:.2f}s both">{l1}<br><span style="color:{LIME}">{l2}</span></div>
      <div class="a btn" style="left:110px;right:110px;top:1010px;height:170px;font-size:62px;animation:rise .45s {t0 + .5:.2f}s both,pulse 1s ease-in-out {t0 + 1.2:.2f}s 2">Fazer o teste de 3 min →</div>
      <div class="a m" style="left:0;right:0;top:1250px;text-align:center;font-size:40px;color:{LIME};animation:fade .3s {t0 + .8:.2f}s both">PRÉVIA GRÁTIS · SEM CADASTRO</div>
      <div class="a m" style="left:0;right:0;top:1330px;text-align:center;font-size:36px;color:#9aa;animation:fade .3s {t0 + .9:.2f}s both">SPORTDNA.COM.BR/RACKET</div>''', z=3)
RK20 = {
 'ADC-RK-20-D': dict(hook=[('R$ 2.000', True), ('numa raquete', False), ('errada?', True)], clip1=(CL / '869.mp4', 2.0), clip2=(CL / '880.mp4', 1.0), mus='1001', ss=6,
                     end=('Antes de comprar,', 'faça o teste.')),
 'ADC-RK-20-E': dict(hook=[('Teste', True), ('antes de', False), ('comprar.', True)], clip1=(CL / '45496.mp4', 1.0), clip2=(CL / '879.mp4', 1.0), mus='162', ss=8,
                     end=('Descubra a raquete', 'do seu jogo.')),
}
T20 = 15.0; A1, A2, A3, A4 = 3.2, 6.2, 9.4, 12.0
def rk20(name):
    c = RK20[name]; d = TMP / name; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True); fr = d / 'fr'; fr.mkdir()
    html = f'<!doctype html><meta charset="utf-8"><style>{BASE_CSS}</style>'
    html += scene(0, A1, f'<div class="a t" style="left:70px;right:70px;top:330px;font-size:128px">{words(c["hook"], .05, .16)}</div>')
    html += scene(A1, A2, f'<div class="a t" style="left:70px;right:70px;top:330px;font-size:104px">{words([("Peso.", False), ("Cabeça.", False), ("Corda.", True), ("Tensão.", True)], A1 + .05, .22)}</div>'
                  f'<div class="a" style="left:70px;right:70px;top:1180px;font-size:56px;font-weight:700;line-height:1.25;background:rgba(10,10,10,.78);padding:22px 30px;border-radius:22px;animation:rise .4s {A1 + 1.1:.2f}s both">Cada uma muda o seu jogo.<br><span style="color:{LIME}">E o seu braço.</span></div>')
    # recompensa: DNA de jogo (prévia grátis) e as 10 raquetes (relatório)
    html += scene(A2, A4, f'<div class="a" style="inset:0;background:{INK};animation:fade .2s {A2:.2f}s both"></div><div class="a" style="width:900px;height:900px;border-radius:50%;filter:blur(160px);background:{PET};opacity:.7;right:-300px;bottom:-150px"></div>')
    html += scene(A2, A3, f'<div class="a t" style="left:70px;right:70px;top:260px;font-size:92px">{words([("Seu DNA de jogo,", False), ("na prévia grátis.", True)], A2 + .1, .1)}</div>'
                  + card(CAP / 'v3/v3_dna_card.png', 150, 620, 780, A2 + .3, top=40, h=1000))
    html += scene(A3, A4, f'<div class="a t" style="left:70px;right:70px;top:260px;font-size:92px">{words([("E as 10 raquetes", False), ("do seu perfil.", True)], A3 + .05, .1)}</div>'
                  + card(CAP / 'v3/v3_rank.png', 150, 620, 780, A3 + .2, top=0, h=1000)
                  + f'<div class="a m" style="left:150px;right:150px;top:1660px;font-size:34px;color:{LIME};text-align:center;animation:fade .3s {A3 + .8:.2f}s both">ENTRE 183 RAQUETES MEDIDAS</div>')
    html += endcard(A4, T20, *c['end']) + JS
    (d / 'p.html').write_text(html)
    asyncio.run(frames(html, fr, round(T20 * FPS)))
    segs = []
    for k, (clip, ss), t0, t1 in ((0, c['clip1'], 0, A1), (1, c['clip2'], A1, A2)):
        o = d / f'c{k}.mp4'; n = round((t1 - t0) * FPS)
        ff('-ss', ss, '-t', t1 - t0 + .5, '-i', clip, '-vf', f"fps={FPS},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,eq=brightness=-0.07,zoompan=z='1+0.0008*on':d=1:s=1080x1920:fps={FPS}",
           '-c:v', 'libx264', '-crf', 17, '-pix_fmt', 'yuv420p', '-an', '-frames:v', n, o); segs.append(o)
    o = d / 'dk.mp4'; ff('-f', 'lavfi', '-i', f'color=c=0x0A0A0A:s=1080x1920:d={T20 - A2 + 1}:r={FPS}', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-frames:v', round((T20 - A2) * FPS), o); segs.append(o)
    (d / 'l.txt').write_text(''.join(f"file '{s}'\n" for s in segs)); ff('-f', 'concat', '-safe', '0', '-i', d / 'l.txt', '-c', 'copy', d / 'bg.mp4')
    ff('-i', d / 'bg.mp4', '-framerate', FPS, '-i', fr / '%04d.png', '-filter_complex', '[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v]', '-map', '[v]', '-c:v', 'libx264', '-crf', 18, '-r', FPS, '-t', T20, d / 'v.mp4')
    music(c['mus'], c['ss'], T20, d / 'a.wav')
    out = OUT / f'{name}-v1_reels-stories-9x16.mp4'
    ff('-i', d / 'v.mp4', '-i', d / 'a.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out)
    ff('-ss', 1.4, '-i', out, '-frames:v', 1, '-q:v', 2, OUT / f'{name}-v1_capa-9x16.jpg')
    shutil.rmtree(fr); print('ok', name, dur(out, 'v:0'), dur(out, 'a:0'), flush=True)

# ---------------- B2 · RK-20-F estático 1:1 ----------------
def rk20f():
    html = f'''<!doctype html><meta charset="utf-8"><style>{BASE_CSS}html,body{{width:1080px;height:1080px;background:{INK}}}.cx{{opacity:1;animation:none}}</style>
    <div class="a" style="width:800px;height:800px;border-radius:50%;filter:blur(150px);background:{PET};opacity:.9;right:-260px;top:-200px"></div>
    <div class="a" style="left:60px;top:58px;display:flex;align-items:center;gap:22px"><img src="{LOGO}" style="height:54px"></div>
    <div class="a m" style="right:60px;top:74px;font-size:26px;color:#9aa">TESTE DE 3 MIN</div>
    <div class="a t" style="left:60px;top:170px;width:580px;font-size:82px;line-height:1.1">{words([("Não compre", False), ("antes do", False), ("teste.", True)], 0)}</div>
    <div class="a" style="left:60px;top:560px;width:520px;font-size:38px;font-weight:700;line-height:1.3;color:#E8E8E4">Peso, cabeça, corda e tensão mudam o seu jogo. <span style="color:{LIME}">Veja o seu DNA de jogo grátis.</span></div>
    <div class="card" style="left:640px;top:180px;width:380px;height:520px;transform:rotate(3deg)"><img src="{b64(CAP / 'v3/v3_dna_card.png', 'image/png')}" style="width:100%;margin-top:-20px"></div>
    <div class="card" style="left:600px;top:560px;width:400px;height:330px;transform:rotate(-2deg)"><img src="{b64(CAP / 'v3/v3_rank.png', 'image/png')}" style="width:100%"></div>
    <div class="a btn" style="left:60px;top:870px;width:500px;height:110px;font-size:40px">Fazer o teste grátis →</div>
    <div class="a m" style="left:60px;top:1004px;font-size:24px;color:{LIME}">PRÉVIA GRÁTIS · SEM CADASTRO · SPORTDNA.COM.BR/RACKET</div>'''
    async def go():
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = await b.new_page(viewport={'width': 1080, 'height': 1080})
            await pg.set_content(html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(OUT / 'ADC-RK-20-F-v1_feed-1x1.png')); await b.close()
    asyncio.run(go()); print('ok RK-20-F')

# ---------------- B3 · RK-02-v3 (motion mudo de 6 s, números de hoje) ----------------
def rk02():
    T = 6.0; d = TMP / 'rk02'; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True); fr = d / 'fr'; fr.mkdir()
    tiles = [('183', 'raquetes com specs medidas', 70, 962), ('379', 'casos de especialistas', 555, 962), ('776', 'avaliações lidas', 70, 1242), ('R$ 24,99', 'relatório completo, pagamento único', 555, 1242)]
    html = f'''<!doctype html><meta charset="utf-8"><style>{BASE_CSS}html,body{{background:{LIME};color:{INK}}}</style>
    <div class="a m" style="left:70px;top:276px;font-size:30px;font-weight:500;letter-spacing:.16em">RACKET DNA · 3 MIN</div>
    <div class="a" style="right:70px;top:260px;background:{INK};border-radius:14px;padding:14px 22px"><img src="{LOGO}" style="height:36px;display:block"></div>
    <div class="a t" style="left:70px;top:350px;width:960px;font-size:122px;line-height:.99;letter-spacing:-.035em">A raquete certa para o seu jogo e para o seu braço.</div>
    <div class="a" style="left:70px;top:880px;font-size:38px;animation:fade .4s .2s both">Parece simples. Não é. Prévia grátis antes de pagar.</div>''' + ''.join(
        f'<div class="a" style="left:{x}px;top:{y}px;width:455px;height:250px;background:#fff;border-radius:26px;padding:56px 26px 0;animation:pop .4s cubic-bezier(.2,.8,.2,1) {.5 + k * .45:.2f}s both">'
        f'<div style="font-family:Syne;font-weight:800;font-size:{112 if len(n) < 6 else 56}px;line-height:.8;letter-spacing:-.02em;white-space:nowrap">{n}</div><div style="font-size:30px;margin-top:22px;line-height:1.15">{l}</div></div>'
        for k, (n, l, x, y) in enumerate(tiles)) + f'''
    <div class="a" style="left:70px;top:1536px;background:{INK};color:#fff;border-radius:14px;padding:22px 40px;font-family:'DM Sans';font-weight:700;font-size:40px;animation:pop .4s 2.4s both">Fazer o teste</div>''' + JS
    asyncio.run(frames(html, fr, round(T * FPS), transp=False))
    out = OUT / 'ADC-RK-02-v3_video-stories-reels-9x16.mp4'
    ff('-framerate', FPS, '-i', fr / '%04d.png', '-c:v', 'libx264', '-crf', 18, '-pix_fmt', 'yuv420p', '-r', FPS, '-an', '-movflags', '+faststart', out)
    shutil.copy(fr / f'{round(5.5 * FPS):04d}.png', OUT / 'ADC-RK-02-v3_stories-reels-9x16.png')
    ff('-ss', 5.5, '-i', out, '-frames:v', 1, '-q:v', 2, OUT / 'ADC-RK-02-v3_capa-9x16.jpg')
    shutil.rmtree(fr); print('ok RK-02-v3', dur(out, 'v:0'), flush=True)

# ---------------- B4 · SF-13-v3 (oferta na última cena) ----------------
def sf13():
    src = AP / 'ADC-SF-13-v2/ADC-SF-13-v2_reels-stories-9x16.mp4'; d = TMP / 'sf13'; d.mkdir(exist_ok=True)
    SURF = '#6CCFF6'
    html = f'''<!doctype html><meta charset="utf-8"><style>{BASE_CSS}</style>
    <div class="a" style="left:52px;top:1232px;height:96px;border-radius:22px;background:#0B2230;border:3px solid {SURF};display:inline-flex;align-items:center;padding:0 26px;gap:16px">
      <div style="font-family:Archivo;font-weight:800;font-size:40px;color:#fff;white-space:nowrap">Relatório <span style="color:{SURF}">R$&nbsp;19,99</span></div></div>'''
    async def go():
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
            await pg.set_content(html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(d / 'offer.png'), omit_background=True); await b.close()
    asyncio.run(go())
    out = OUT / 'ADC-SF-13-v3_reels-stories-9x16.mp4'
    # a oferta entra junto com a linha "Prévia grátis" (6 s) e fica até o fim; a legenda pequena do site sobre a ilustração é desfocada
    ff('-i', src, '-loop', 1, '-t', 12, '-i', d / 'offer.png', '-filter_complex',
       "[0:v]split[a][b];[b]crop=300:70:680:1215,boxblur=8:2[bl];[a][bl]overlay=680:1215:enable='gte(t,1.2)'[v0];"
       "[1:v]format=rgba,fade=t=in:st=6.0:d=0.35:alpha=1[o];[v0][o]overlay=0:0:enable='gte(t,6.0)',format=yuv420p[v]",
       '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-crf', 18, '-c:a', 'copy', '-movflags', '+faststart', out)
    ff('-ss', 11.5, '-i', out, '-frames:v', 1, '-q:v', 2, OUT / 'ADC-SF-13-v3_capa-9x16.jpg')
    print('ok SF-13-v3', dur(out, 'v:0'), dur(out, 'a:0'), flush=True)

if __name__ == '__main__':
    jobs = sys.argv[1:] or ['rk20d', 'rk20e', 'rk20f', 'rk02', 'sf13']
    for j in jobs:
        {'rk20d': lambda: rk20('ADC-RK-20-D'), 'rk20e': lambda: rk20('ADC-RK-20-E'), 'rk20f': rk20f, 'rk02': rk02, 'sf13': sf13}[j]()

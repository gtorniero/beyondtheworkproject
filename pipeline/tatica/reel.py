"""D-R30 · Tática em 30 segundos #T1: Subo na rede agora? (prova de conceito do S08, pedido do Gui via Growth 16/12)
Reel 9:16 de 18,5 s, diagrama animado da quadra vista de cima (court.py). Sem voz; música Mixkit (rk/mk/859.mp3).
Roteiro: gancho → quando subir (bola funda e forte + resposta curta) → erro comum (subir atrás de bola curta sua)
→ dica (aproximar na paralela, ficar no meio dos ângulos) → pergunta + ponte para o teste.
Uso: python3 reel.py  → out/D-R30.mp4, out/D-R30-capa.jpg, out/D-R30-capa45.jpg"""
import base64, asyncio, subprocess, shutil
from pathlib import Path
from playwright.async_api import async_playwright
import court as C
H = Path(__file__).resolve().parent; S = H.parent / 'social'; OUT = H / 'out'; TMP = H / 'tmp_r30'
MUS = H.parent / 'rk/mk/859.mp3'
FPS, T = 30, 18.5
LIME, INK, RED, GREEN = C.LIME, C.INK, C.RED, C.GREEN
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(Path(p).read_bytes()).decode()
def font(fam, f, w): return f"@font-face{{font-family:'{fam}';src:url({b64(S / 'pipeline/fonts' / f, 'font/woff2')}) format('woff2');font-weight:{w}}}"
FONTS = font('Archivo', 'Archivo-800.woff2', 800) + font('DM Sans', 'DMSans-var.woff2', '100 900') + font('JB', 'JBMono-var.woff2', '100 900') + font('Syne', 'Syne-800.woff2', 800)
LOGO = b64(S / 'pipeline/assets/sportdna/racketdna-logo-fundo-escuro.svg', 'image/svg+xml')
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)

CSS = FONTS + f"""*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;overflow:hidden;font-family:'DM Sans',sans-serif;color:#fff;background:{INK}}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.05) 2px,transparent 2px);background-size:60px 60px}}
.a{{position:absolute}}.sc{{position:absolute;inset:0;visibility:hidden}} svg .sc{{position:static}}
.t{{font-family:Archivo,sans-serif;font-weight:800;letter-spacing:-.03em;line-height:1.02}}
.m{{font-family:JB,monospace;font-weight:700;letter-spacing:.12em}}
.w{{display:inline-block;opacity:0}}
.tag{{display:inline-block;font-family:JB;font-weight:700;font-size:34px;letter-spacing:.08em;padding:12px 24px;border-radius:12px;color:{INK}}}
.body{{font-size:50px;line-height:1.3;color:#E8E8E4}} .body b{{color:#fff}}
@keyframes on{{from{{visibility:visible}}to{{visibility:visible}}}}
@keyframes pop{{0%{{opacity:0;transform:translateY(30px) scale(.9)}}70%{{opacity:1;transform:translateY(-3px) scale(1.03)}}100%{{opacity:1;transform:none}}}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
@keyframes blink{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
@keyframes pulse{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.04)}}}}
@keyframes bout{{to{{opacity:0}}}}@keyframes dim{{to{{opacity:.22}}}}@keyframes zin{{from{{transform:scale(.94);opacity:0}}to{{transform:none;opacity:1}}}}
"""
def words(lines, d0, step=.08):
    out = []; i = 0
    for ln in lines:
        ws = []; on = False
        for w in ln.split(' '):
            if w.startswith('*'): on = True
            en = w.rstrip('.,?!').endswith('*')
            col = f';color:{LIME}' if on else ''
            ws.append(f'<span class="w" style="animation:pop .42s cubic-bezier(.2,.8,.2,1) {d0 + i * step:.2f}s both{col}">{w.replace("*", "")}</span>'); i += 1
            if en: on = False
        out.append(' '.join(ws))
    return '<br>'.join(out)
def scene(t0, t1, body, svg=False):
    tag = 'g' if svg else 'div'
    return f'<{tag} class="sc" style="animation:on {t1 - t0:.2f}s linear {t0:.2f}s 1 none">{body}</{tag}>'

S0, S1, S2, S3, S4 = 0, 2.8, 7.6, 12.0, 15.4
CT = 700   # topo da quadra (px)

def txt(t0, tag, tagc, head, body, tb):
    return (f'<div class="a tag" style="left:60px;top:260px;background:{tagc};animation:pop .35s {t0 + .05:.2f}s both">{tag}</div>'
            f'<div class="a t" style="left:60px;right:60px;top:350px;font-size:92px">{words(head, t0 + .15)}</div>'
            f'<div class="a body" style="left:60px;right:60px;top:{CT + 560}px;opacity:0;animation:fade .4s {tb:.2f}s both">{body}</div>')

def layer():
    # quadra (sempre na tela; entra no começo)
    c0 = scene(S0, S1, C.player(-1.1, 5.5, 'VOCÊ', LIME, t0=.5) + C.player(25.0, 5.5, 'ADV.', '#FFF', t0=.65), True)
    # S1 · quando subir
    c1 = scene(S1, S2,
        C.arrow([(-.4, 3.0), (21.5, 2.6)], LIME, t0=S1 + .3, dur=.7) + C.ball([(-.4, 3.0), (21.5, 2.6)], S1 + .3, .7)
        + C.label(6.5, 2.1, 'FUNDA E FORTE', LIME, .75, t0=S1 + .8)
        + C.player(0, 0, 'ADV.', '#FFF', moves=[(S1, 25.0, 5.5), (S1 + .9, 25.3, 2.6)])
        + C.arrow([(24.4, 2.9), (8.6, 4.6)], '#FFFFFF', dashed=True, t0=S1 + 1.3, dur=.65) + C.ball([(24.4, 2.9), (8.6, 4.6)], S1 + 1.3, .65)
        + C.label(17.5, 5.0, 'CURTA E FRACA', '#fff', .75, t0=S1 + 1.8)
        + C.zone(7.4, C.SGL, C.NET - 7.4, C.W - 2 * C.SGL, GREEN, 'VOLEIO', t0=S1 + 2.7, lsize=.9, lpos=(9.6, 8.6))
        + C.player(0, 0, 'VOCÊ', LIME, moves=[(S1, -1.1, 3.0), (S1 + 1.2, -1.1, 3.0), (S1 + 2.1, 8.0, 4.3), (S1 + 2.8, 10.3, 4.4)]), True)
    # S2 · erro comum
    c2 = scene(S2, S3,
        f'<g style="animation:dim .3s {S2 + 2.0:.2f}s both">' + C.arrow([(-.4, 3.2), (15.0, 3.6)], LIME, t0=S2 + .3, dur=.6) + C.label(12.0, 2.5, 'CURTA', LIME, .75, t0=S2 + .8) + '</g>'
        + C.ball([(-.4, 3.2), (15.0, 3.6)], S2 + .3, .6)
        + C.player(0, 0, 'ADV.', '#FFF', moves=[(S2, 25.0, 5.5), (S2 + .6, 25.0, 5.5), (S2 + 1.5, 16.6, 3.9)])
        + C.player(0, 0, 'VOCÊ', LIME, below=True, moves=[(S2, -1.1, 3.2), (S2 + .7, -1.1, 3.2), (S2 + 1.8, 10.2, 4.6)])
        + C.arrow([(16.2, 4.2), (1.0, 9.2)], RED, dashed=True, t0=S2 + 2.1, dur=.6) + C.label(6.0, 10.5, 'PASSADA', RED, .75, t0=S2 + 2.6)
        + C.arrow([(16.2, 3.6), (1.4, 3.0)], RED, dashed=True, t0=S2 + 2.5, dur=.7) + C.label(4.5, 2.4, 'LOB', RED, .75, t0=S2 + 3.0), True)
    # S3 · dica: aproximar na paralela
    c3 = scene(S3, S4,
        C.arrow([(-.4, 2.6), (21.6, 2.6)], '#FFFFFF', dashed=True, t0=S3 + .2, dur=.6, w=.14) + C.label(6.0, 1.05, 'SUBIU NA PARALELA', '#fff', .7, t0=S3 + .5)
        + C.player(0, 0, 'ADV.', '#FFF', moves=[(S3, 25.0, 5.5), (S3 + .8, 23.7, 2.6)])
        + f'<polygon points="23.4,2.6 0,1.37 5.0,9.6" fill="{RED}" fill-opacity=".16" stroke="{RED}" stroke-width=".07" stroke-dasharray=".3 .2" style="animation:fade .4s {S3 + 1.1:.2f}s both"/>'
        + C.label(3.4, 7.1, 'ÂNGULOS DELE', RED, .7, t0=S3 + 1.3)
        + C.player(0, 0, 'VOCÊ', LIME, moves=[(S3, -1.1, 2.6), (S3 + .4, -1.1, 2.6), (S3 + 1.4, 9.8, 4.4)])
        + f'<circle cx="9.8" cy="4.4" r="1.6" fill="none" stroke="{GREEN}" stroke-width=".12" style="transform-box:fill-box;transform-origin:center;animation:fade .3s {S3 + 1.6:.2f}s both,pulse .8s ease-in-out {S3 + 1.9:.2f}s 2"/>', True)
    crt = f'<div class="a" style="left:40px;top:{CT}px;width:1000px;border-radius:24px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.5);animation:zin .5s .15s both">{C.svg(c0 + c1 + c2 + c3, width=1000)}</div>'
    hook = scene(S0, S1, f'''<div class="a m" style="left:60px;top:262px;font-size:32px;color:{LIME};animation:fade .3s 0s both">TÁTICA EM 30 SEGUNDOS · #1</div>
        <div class="a t" style="left:60px;right:40px;top:330px;font-size:150px;line-height:.98">{words(['Subo na', '*rede agora?*'], .1, .1)}</div>''')
    t1 = scene(S1, S2, txt(S1, 'QUANDO SUBIR', GREEN, ['Bola funda e forte', 'sua? *Sobe.*'], 'Se a resposta dele vier <b>curta e fraca</b>, é a hora de ir pra rede.', S1 + 1.9))
    t2 = scene(S2, S3, txt(S2, 'ERRO COMUM', RED, ['Bola curta sua', 'e subiu? *Perigo.*'], 'Ele chega perto, com <b>tempo e ângulo</b> pra passar ou encobrir você.', S2 + 2.2))
    t3 = scene(S3, S4, txt(S3, 'DICA', LIME, ['Suba com a bola', '*na paralela.*'], 'Você chega <b>no meio dos ângulos dele</b>: fica mais fácil cobrir a passada.', S3 + 1.5))
    end = scene(S4, T + .5, f'''<div class="a" style="inset:0;background:{INK};animation:fade .35s {S4:.2f}s both"></div><div class="grid" style="animation:fade .35s {S4:.2f}s both"></div>
        <div class="a m" style="left:60px;top:300px;font-size:32px;color:{LIME};animation:fade .3s {S4:.2f}s both">E VOCÊ?</div>
        <div class="a t" style="left:60px;right:60px;top:370px;font-size:128px">{words(['Sobe ou fica', '*no fundo?*'], S4 + .1, .09)}</div>
        <div class="a" style="left:60px;top:700px;font-size:52px;font-weight:700;animation:fade .4s {S4 + .7:.2f}s both">Conta nos comentários ↓</div>
        <div class="a" style="left:60px;right:60px;top:900px;border-top:3px solid #2E2E2C;padding-top:44px;font-size:50px;line-height:1.3;color:#E8E8E4;animation:fade .4s {S4 + 1.1:.2f}s both">Seu estilo de jogo muda a raquete ideal. <b style="color:{LIME}">Teste grátis no link da bio.</b></div>
        <img class="a" src="{LOGO}" style="left:60px;top:1230px;height:70px;animation:fade .4s {S4 + 1.3:.2f}s both">''')
    js = "<script>window.seek=t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000});</script>"
    return f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><div class="grid"></div>{crt}{hook}{t1}{t2}{t3}{end}{js}'

async def main(only=None):
    html = layer(); (OUT / 'D-R30.html').write_text(html)
    shutil.rmtree(TMP, ignore_errors=True); TMP.mkdir()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.set_content(html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        frames = only if only is not None else range(round(T * FPS))
        for i in frames:
            await pg.evaluate(f'seek({i / FPS})'); await pg.screenshot(path=str(TMP / f'{i:04d}.png'))
        await b.close()
    if only is not None: return
    ff('-framerate', FPS, '-i', TMP / '%04d.png', '-ss', 12, '-i', MUS,
       '-filter_complex', f'[0:v]format=yuv420p[v];[1:a]atrim=0:{T},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.3,afade=t=out:st={T - 1.2}:d=1.2,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]',
       '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-r', FPS, '-c:a', 'aac', '-b:a', '192k', '-t', T, '-movflags', '+faststart', OUT / 'D-R30.mp4')
    ff('-ss', 2.4, '-i', OUT / 'D-R30.mp4', '-frames:v', 1, '-q:v', 2, OUT / 'D-R30-capa.jpg')
    ff('-i', OUT / 'D-R30-capa.jpg', '-vf', 'crop=1080:1350:0:200', '-q:v', 2, OUT / 'D-R30-capa45.jpg')

if __name__ == '__main__':
    import sys
    only = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else None
    asyncio.run(main(only))

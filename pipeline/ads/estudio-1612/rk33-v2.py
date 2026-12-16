"""RACKET DNA · lote "dor" (16/12, pedido do Gui via Growth): no molde do RK-20-A (aviso antes de gastar).
Cada peça abre com UMA dor na voz do jogador, explica o porquê em uma frase e termina na tela real do relatório
(DNA Score + as 3 raquetes), com CTA claro. Sem número ilustrativo apresentado como se fosse da pessoa; sem duplo sentido.
Vídeo 9:16 de 13 s (Mixkit, sem voz) + estático 4:5 e 9:16. Telas reais do site, marcas borradas.
Uso: python3 rk33.py video|static [IDs]"""
import sys, asyncio, subprocess, base64, shutil
from pathlib import Path
from playwright.async_api import async_playwright
H = Path(__file__).resolve().parent; S = H.parent / 'social'; CAP = H.parent / 'cap'; CL = H / 'clips'; MK = H / 'mk'
OUT = H / 'out'; TMP = H / 'tmp'; OUT.mkdir(exist_ok=True); TMP.mkdir(exist_ok=True)
FPS = 30; T = 13.0; C1, C2, C3 = 3.2, 6.4, 10.4
LIME, INK = '#DDF247', '#0A0A0A'
EXE = '/opt/pw-browsers/chromium'
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(Path(p).read_bytes()).decode()
def font(fam, f, w): return f"@font-face{{font-family:'{fam}';src:url({b64(S / 'pipeline/fonts' / f, 'font/woff2')}) format('woff2');font-weight:{w}}}"
FONTS = font('Archivo', 'Archivo-800.woff2', 800) + font('DM Sans', 'DMSans-var.woff2', '100 900') + font('JB', 'JBMono-var.woff2', '100 900') + font('Syne', 'Syne-800.woff2', 800)
LOGO = b64(S / 'pipeline/assets/sportdna/racketdna-logo-fundo-escuro.svg', 'image/svg+xml')
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']

ADS = [
 dict(id='ADC-RK-33', es='ADC-RK-39', dor='joga tênis', kick='JOGA TÊNIS?', lab='O TESTE', hook=['Joga tênis?', 'Descubra a raquete que', '*mais combina com o seu jogo.*'],
      why='Peso, cabeça e equilíbrio na medida do seu jeito de jogar.', end=['Descubra a raquete', '*do seu jogo.*'],
      cta='Fazer o teste', a=('869', 1.0), b=('873', 2.0), c=('880', 6.0), scr='tall_res.jpg', mus='830'),
 dict(id='ADC-RK-34', es='ADC-RK-40', dor='performance', kick='JOGUE MELHOR', lab='COMO', hook=['Quer jogar melhor?', 'Comece pela *raquete certa.*'],
      why='A raquete certa tira mais de cada golpe: potência, controle e conforto.', end=['Melhore o seu jogo.', '*Faça o teste.*'],
      cta='Fazer o teste', a=('45496', 3.0), b=('880', 2.0), c=('869', 6.0), scr='tall_rank.jpg', mus='859'),
 dict(id='ADC-RK-35', es='ADC-RK-41', dor='custa caro', kick='ANTES DE COMPRAR', lab='POR ISSO', hook=['Raquete custa R$\u00a02.000.', '*Errar custa caro.*'],
      why='Antes de comprar, veja qual raquete combina com o seu jogo.', end=['Antes de comprar,', '*faça o teste.*'],
      cta='Fazer o teste antes', a=('878', 2.0), b=('879', 2.0), c=('45496', 6.0), scr='tall_res.jpg', mus='830'),
 dict(id='ADC-RK-36', es='ADC-RK-42', dor='não erre', kick='ANTES DE COMPRAR', lab='O TESTE', hook=['Não erre na sua', '*próxima raquete.*'],
      why='Escolher pelo nome ou pela vitrine é chute. O teste usa o seu jogo.', end=['Não erre.', '*Faça o teste.*'],
      cta='Fazer o teste', a=('869', 8.0), b=('878', 3.0), c=('873', 1.0), scr='tall_rank.jpg', mus='859'),
 dict(id='ADC-RK-37', es='ADC-RK-43', dor='melhor raquete', kick='TESTE DE 3 MINUTOS', lab='O TESTE', hook=['A melhor raquete', '*pro seu jogo.*', 'Em 3 minutos.'],
      why='183 raquetes medidas, comparadas com o seu perfil de jogo.', end=['Descubra a sua', '*em 3 minutos.*'],
      cta='Descobrir a minha', a=('878', 6.0), b=('869', 3.0), c=('880', 4.0), scr='tall_res.jpg', mus='830'),
 dict(id='ADC-RK-38', es='ADC-RK-44', dor='render mais', kick='JOGUE MELHOR', lab='COMO', hook=['Seu jogo pode render mais.', '*A raquete certa ajuda.*'],
      why='Potência, controle e conforto na medida do seu jogo.', end=['Descubra a raquete', '*do seu jogo.*'],
      cta='Fazer o teste', a=('45496', 9.0), b=('873', 6.0), c=('879', 5.0), scr='tall_rank.jpg', mus='859'),
]
def hl(s): return s.replace('*', f'<span style="color:{LIME}">', 1).replace('*', '</span>', 1)

# ---------- fundo ----------
def seg_full(c, ss, dur, o):
    n = round(dur * FPS)
    ff('-ss', ss, '-t', dur + .6, '-i', CL / f'{c}.mp4', '-vf', f"fps={FPS},crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,zoompan=z='1+0.06*on/{n}':d=1:s=1080x1920:fps={FPS},eq=brightness=-0.10:saturation=1.08", *ENC, '-frames:v', n, o)
def seg_split(c1, s1, c2, s2, dur, o):
    n = round(dur * FPS)
    f = (f"[0:v]fps={FPS},crop=ih*1080/950:ih,scale=1080:950:flags=lanczos,eq=brightness=-0.08[a];[1:v]fps={FPS},crop=ih*1080/950:ih,scale=1080:950:flags=lanczos,eq=brightness=-0.08[b];"
         f"[a]pad=1080:1920:0:0:color=0x0A0A0A[p];[p][b]overlay=0:970")
    ff('-ss', s1, '-t', dur + .6, '-i', CL / f'{c1}.mp4', '-ss', s2, '-t', dur + .6, '-i', CL / f'{c2}.mp4', '-filter_complex', f, *ENC, '-frames:v', n, o)
def seg_dark(dur, o):
    ff('-f', 'lavfi', '-i', f'color=c=0x0A0A0A:s=1080x1920:d={dur + 1}:r={FPS}', *ENC, '-frames:v', round(dur * FPS), o)

# ---------- camada (HTML animado, quadro a quadro) ----------
CSS = FONTS + f"""*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:1920px;background:transparent;overflow:hidden;font-family:'DM Sans',sans-serif;color:#fff}}
.a{{position:absolute}}.sc{{position:absolute;inset:0;visibility:hidden}}
.t{{font-family:Archivo,sans-serif;font-weight:800;letter-spacing:-.03em;line-height:1.02}}
.m{{font-family:JB,monospace;font-weight:700;letter-spacing:.12em}}
.w{{display:inline-block;opacity:0}}
@keyframes on{{from{{visibility:visible}}to{{visibility:visible}}}}
@keyframes pop{{0%{{opacity:0;transform:translateY(40px) scale(.9)}}70%{{opacity:1;transform:translateY(-4px) scale(1.03)}}100%{{opacity:1;transform:none}}}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes up{{from{{transform:translateY(1100px)}}to{{transform:translateY(0)}}}}
@keyframes shake{{0%,100%{{transform:translateX(0)}}20%{{transform:translateX(-14px)}}40%{{transform:translateX(12px)}}60%{{transform:translateX(-8px)}}80%{{transform:translateX(5px)}}}}
@keyframes flash{{0%{{opacity:.85}}100%{{opacity:0}}}}
@keyframes pulse{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.045)}}}}
@keyframes wipe{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
"""
def words(lines, d0, step=.09):
    out = []; i = 0
    for ln in lines:
        ws = []; on = False
        for w in ln.split(' '):
            st = w.startswith('*'); en = w.endswith('*') or w.endswith('*.') or w.endswith('*,')
            if st: on = True
            txt = w.replace('*', '')
            col = f';color:{LIME}' if on else ''
            ws.append(f'<span class="w" style="animation:pop .42s cubic-bezier(.2,.8,.2,1) {d0 + i * step:.2f}s both{col}">{txt}</span>'); i += 1
            if en: on = False
        out.append(' '.join(ws))
    return '<br>'.join(out)
def scene(t0, t1, body): return f'<div class="sc" style="animation:on {t1 - t0:.2f}s linear {t0:.2f}s 1 none">{body}</div>'
def layer(a):
    scr = b64(CAP / a['scr'], 'image/jpeg')
    from PIL import Image
    w, h = Image.open(CAP / a['scr']).size; ph_w = 560; inner = ph_w - 28; scr_h = int(h * inner / w); view_h = 1000
    scroll = max(0, scr_h - view_h)
    s1 = scene(0, C1, f'''<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(10,10,10,.55),rgba(10,10,10,0) 30%,rgba(10,10,10,0) 45%,rgba(10,10,10,.88) 75%)"></div>
      <img class="a" src="{LOGO}" style="left:70px;top:150px;height:62px;animation:fade .3s 0s both">
      <div class="a m" style="right:70px;top:170px;font-size:30px;color:{LIME};animation:fade .3s .1s both">{a['kick']}</div>
      <div class="a t" style="left:70px;right:60px;top:1180px;font-size:{96 if max(len(x) for x in a['hook']) < 24 else 80}px;animation:shake .45s 1.35s 1 both">{words(a['hook'], .15)}</div>''')
    s2 = scene(C1, C2, f'''<div class="a" style="left:0;right:0;top:950px;height:20px;background:{LIME};transform-origin:left;animation:wipe .35s {C1:.2f}s both"></div>
      <div class="a" style="left:70px;right:70px;top:780px;background:rgba(10,10,10,.92);border:4px solid {LIME};border-radius:34px;padding:44px 48px;animation:pop .45s {C1 + .15:.2f}s both">
        <div class="m" style="font-size:28px;color:{LIME};margin-bottom:16px">{a['lab']}</div>
        <div class="t" style="font-size:70px;line-height:1.08">{a['why']}</div></div>''')
    s3 = scene(C2, C3, f'''<div class="a" style="inset:0;background:radial-gradient(circle at 70% 75%,#0E4D64 0,transparent 60%),{INK}"></div>
      <div class="a t" style="left:70px;right:70px;top:170px;font-size:76px">{words(['Em 3 minutos', 'você vê:'], C2 + .1)}</div>
      <div class="a" style="left:70px;right:70px;top:380px;display:flex;flex-wrap:wrap;gap:16px">
        <span class="m" style="background:{LIME};color:{INK};font-size:34px;padding:14px 26px;border-radius:999px;animation:pop .4s {C2 + .55:.2f}s both">DNA SCORE</span>
        <span class="m" style="background:{LIME};color:{INK};font-size:34px;padding:14px 26px;border-radius:999px;animation:pop .4s {C2 + .7:.2f}s both">AS 3 RAQUETES DO SEU JOGO</span>
        <span class="m" style="border:3px solid {LIME};color:{LIME};font-size:34px;padding:11px 24px;border-radius:999px;animation:pop .4s {C2 + .85:.2f}s both">O TOP 10 DO SEU PERFIL</span></div>
      <div class="a" style="left:{(1080 - ph_w) // 2}px;top:610px;width:{ph_w}px;height:{view_h + 28}px;border-radius:60px;background:#111;border:4px solid #333;padding:14px;box-shadow:0 40px 90px rgba(0,0,0,.6);animation:up .7s cubic-bezier(.2,.8,.2,1) {C2 + .3:.2f}s both">
        <div style="width:100%;height:100%;overflow:hidden;border-radius:46px;background:#EEF3F5"><img src="{scr}" style="width:100%;display:block;animation:scrl {C3 - C2 - 1.3:.2f}s ease-in-out {C2 + 1.1:.2f}s both"></div></div>
      <style>@keyframes scrl{{from{{transform:translateY(0)}}to{{transform:translateY(-{scroll}px)}}}}</style>''')
    s4 = scene(C3, T + .5, f'''<div class="a" style="inset:0;background:radial-gradient(circle at 30% 30%,#0E4D64 0,transparent 55%),{INK}"></div>
      <img class="a" src="{LOGO}" style="left:70px;top:300px;height:74px;animation:fade .3s {C3:.2f}s both">
      <div class="a t" style="left:70px;right:70px;top:520px;font-size:110px">{words(a['end'], C3 + .1)}</div>
      <div class="a" style="left:70px;right:70px;top:1000px;height:170px;border-radius:999px;background:{LIME};color:{INK};display:flex;align-items:center;justify-content:center;font-family:Archivo;font-weight:800;font-size:{60 if len(a['cta']) < 24 else 52}px;animation:pop .45s {C3 + .6:.2f}s both,pulse 1s ease-in-out {C3 + 1.2:.2f}s 2">{a['cta']} →</div>
      <div class="a" style="left:70px;right:70px;top:1220px;text-align:center;font-size:40px;font-weight:700;animation:fade .4s {C3 + .9:.2f}s both">Prévia grátis · sem cadastro · 3 minutos</div>
      <div class="a m" style="left:0;right:0;top:1300px;text-align:center;font-size:32px;color:{LIME};animation:fade .4s {C3 + 1:.2f}s both">SPORTDNA.COM.BR/RACKET</div>''')
    fl = ''.join(f'<div class="a" style="inset:0;background:#fff;opacity:0;animation:flash .2s linear {t:.2f}s 1 forwards"></div>' for t in (C1, C2, C3))
    js = "<script>window.seek=t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000});</script>"
    return f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{s1}{s2}{s3}{s4}{fl}{js}'

async def render_layer(b, a, d):
    pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
    await pg.set_content(layer(a)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
    for i in range(round(T * FPS)):
        await pg.evaluate(f'seek({i / FPS})'); await pg.screenshot(path=str(d / f'{i:04d}.png'), omit_background=True)
    await pg.close()

async def video(ids):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=EXE)
        for a in ADS:
            if ids and a['id'] not in ids: continue
            v = a['id'] + '-v2'; d = TMP / v; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
            seg_full(*a['a'], C1, d / 's1.mp4'); seg_split(*a['b'], *a['c'], C2 - C1, d / 's2.mp4'); seg_dark(T - C2, d / 's3.mp4')
            (d / 'l.txt').write_text(''.join(f"file '{d / f's{k}.mp4'}'\n" for k in (1, 2, 3)))
            ff('-f', 'concat', '-safe', '0', '-i', d / 'l.txt', '-c', 'copy', d / 'bg.mp4')
            fr = d / 'fr'; fr.mkdir(); await render_layer(b, a, fr)
            ff('-i', d / 'bg.mp4', '-framerate', FPS, '-i', fr / '%04d.png', '-ss', 12, '-i', MK / f"{a['mus']}.mp3",
               '-filter_complex', f'[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v];[2:a]atrim=0:{T},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.3,afade=t=out:st={T - 1}:d=1,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]',
               '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-r', FPS, '-c:a', 'aac', '-b:a', '192k', '-t', T, '-movflags', '+faststart', OUT / f'{v}_reels-stories-9x16.mp4')
            ff('-ss', 2.2, '-i', OUT / f'{v}_reels-stories-9x16.mp4', '-frames:v', 1, '-q:v', 2, OUT / f'{v}_capa-9x16.jpg')
            shutil.rmtree(fr); print('ok', v, flush=True)
        await b.close()

# ---------- estático ----------
def frame_jpg(c, ss, o):
    ff('-ss', ss, '-i', CL / f'{c}.mp4', '-frames:v', 1, '-q:v', 2, o)
def static_html(a, H_):
    bgp = TMP / f"{a['es']}-bg.jpg"; frame_jpg(*a['a'], bgp)
    tall = H_ == 1920; scr = b64(CAP / ('scr_res.png' if a['scr'] == 'tall_res.jpg' else 'scr_rank.png'), 'image/png')
    L = max(len(x) for x in a['hook']); hs = 92 if L < 20 else (80 if L < 26 else 68)
    if tall: hs = int(hs * 1.12)
    pw, ph = (400, 640) if not tall else (440, 860)
    items = ''.join(f'<div style="display:flex;gap:14px;align-items:flex-start;font-size:{30 if not tall else 36}px;font-weight:700;margin-bottom:14px"><span style="color:{LIME}">✓</span><span>{x}</span></div>' for x in ('As 3 raquetes do seu jogo', 'O DNA Score de cada uma', 'O top 10 do seu perfil'))
    return f'''<!doctype html><meta charset="utf-8"><style>{CSS}html,body{{height:{H_}px}}</style>
    <div class="a" style="inset:0;background:url({b64(bgp, 'image/jpeg')}) center/cover"></div>
    <div class="a" style="inset:0;background:linear-gradient(180deg,rgba(10,10,10,.82) 0%,rgba(10,10,10,.62) 28%,rgba(10,10,10,.94) 52%,{INK} 100%)"></div>
    <div class="a" style="left:64px;right:64px;top:{60 if not tall else 150}px;bottom:{60 if not tall else 230}px;display:flex;flex-direction:column">
      <div style="display:flex;justify-content:space-between;align-items:center"><img src="{LOGO}" style="height:58px"><span class="m" style="font-size:26px;color:{LIME}">{a['kick']}</span></div>
      <div class="t" style="font-size:{hs}px;margin-top:{40 if not tall else 80}px">{'<br>'.join(hl(x) for x in a['hook'])}</div>
      <div style="display:flex;gap:30px;margin-top:{30 if not tall else 60}px;align-items:flex-start">
        <div style="flex:1;min-width:0"><div style="font-size:{32 if not tall else 38}px;line-height:1.3;font-weight:600;color:#ddd">{a['why']}</div>
          <div class="m" style="font-size:22px;color:{LIME};margin:{34 if not tall else 60}px 0 18px">EM 3 MINUTOS VOCÊ VÊ</div>{items}</div>
        <div style="flex:none;width:{pw}px;height:{ph}px;border-radius:50px;background:#111;border:4px solid #333;padding:12px;transform:rotate(3deg);box-shadow:0 40px 80px rgba(0,0,0,.6)">
          <div style="width:100%;height:100%;overflow:hidden;border-radius:38px;background:#EEF3F5"><img src="{scr}" style="width:100%;display:block"></div></div></div>
      <div style="margin-top:auto"><span style="display:inline-block;background:{LIME};color:{INK};border-radius:22px;padding:26px 40px;font-family:Archivo;font-weight:800;font-size:{46 if len(a['cta']) < 24 else 40}px">{a['cta']} →</span>
        <div style="margin-top:18px;font-size:25px;color:#bbb"><span class="m" style="color:#fff;letter-spacing:.04em">sportdna.com.br/racket</span> · Prévia grátis · sem cadastro · relatório R$ 24,99, uma vez só</div></div>
    </div>'''
async def static(ids):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=EXE); pg = await b.new_page()
        for a in ADS:
            if ids and a['es'] not in ids and a['id'] not in ids: continue
            for H_, suf in ((1350, 'feed-4x5'), (1920, 'stories-reels-9x16')):
                await pg.set_viewport_size({'width': 1080, 'height': H_}); await pg.set_content(static_html(a, H_))
                await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
                await pg.screenshot(path=str(OUT / f"{a['es']}-v2_{suf}.png"))
            print('ok', a['es'], flush=True)
        await b.close()
if __name__ == '__main__':
    mode, ids = sys.argv[1], sys.argv[2:]
    asyncio.run(video(ids) if mode == 'video' else static(ids))

"""RACKET DNA · ads v3 (16/12): mesmos motes da v2, com a PRÉVIA NOVA do site (prévia vendedora, no ar desde 15/12:
sem nota; mostra a sua raquete, o seu DNA de jogo e as 10 raquetes do perfil travadas no relatório).
Correções pedidas pelo Gui na Mesa (16/12): mais tempo pra ler, telas inteiras (o celular cortava o texto), som sem corte.
Vídeo 9:16 de 22,5 s (Mixkit desde o início da faixa, entrada e saída suaves) + estático 4:5 e 9:16.
Uso: python3 rk_v3.py video|static [IDs]"""
import sys, asyncio, shutil
from pathlib import Path
from PIL import Image
from playwright.async_api import async_playwright
import rk33 as R
from rk33 import ADS as _ADS, CSS, LIME, INK, LOGO, FPS, EXE, b64, ff, seg_full, seg_split, seg_dark, words, scene, hl
H = R.H; OUT = R.OUT; TMP = R.TMP; MK = R.MK; CL = R.CL
V3 = H.parent / 'cap/v3'
ADS = [dict(a, mus={'830': '783', '859': '1000'}[a['mus']]) for a in _ADS]
T = 22.5; C1, C2, C3 = 4.2, 8.8, 17.6       # gancho 4,2 s · porquê 4,6 s · telas 8,8 s · fecho 4,9 s
SCR = [('v3_raq.png', 'A SUA RAQUETE', 'O que ela traz e onde dá pra melhorar'),
       ('v3_dna.png', 'O SEU DNA DE JOGO', 'O seu perfil em seis atributos'),
       ('v3_rank.png', 'AS 10 DO SEU PERFIL', 'Reveladas no relatório')]
CHIPS = ['SUA RAQUETE', 'SEU DNA DE JOGO', 'AS 10 DO SEU PERFIL']

def fit(p, mw, mh):
    w, h = Image.open(V3 / p).size; s = min(mw / w, mh / h); return int(w * s), int(h * s)

def layer(a):
    hs = 96 if max(len(x) for x in a['hook']) < 24 else 80
    s1 = scene(0, C1, f'''<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(10,10,10,.55),rgba(10,10,10,0) 30%,rgba(10,10,10,0) 42%,rgba(10,10,10,.9) 72%)"></div>
      <img class="a" src="{LOGO}" style="left:70px;top:150px;height:62px;animation:fade .3s 0s both">
      <div class="a m" style="right:70px;top:170px;font-size:30px;color:{LIME};animation:fade .3s .1s both">{a['kick']}</div>
      <div class="a t" style="left:70px;right:60px;top:1120px;font-size:{hs}px">{words(a['hook'], .2, step=.14)}</div>''')
    s2 = scene(C1, C2, f'''<div class="a" style="left:0;right:0;top:950px;height:20px;background:{LIME};transform-origin:left;animation:wipe .35s {C1:.2f}s both"></div>
      <div class="a" style="left:70px;right:70px;top:760px;background:rgba(10,10,10,.93);border:4px solid {LIME};border-radius:34px;padding:44px 48px;animation:pop .45s {C1 + .15:.2f}s both">
        <div class="m" style="font-size:28px;color:{LIME};margin-bottom:16px">{a['lab']}</div>
        <div class="t" style="font-size:70px;line-height:1.1">{a['why']}</div></div>''')
    # telas: cada uma inteira, 2,9 s, com título acima
    dur = (C3 - C2 - .3) / 3
    scr = ''
    for k, (f, lab, sub) in enumerate(SCR):
        t0 = C2 + .3 + k * dur; w, h = fit(f, 900, 1080)
        scr += scene(t0, t0 + dur, f'''<div class="a m" style="left:70px;top:300px;font-size:30px;color:{LIME};animation:fade .3s {t0:.2f}s both">{k + 1}/3 · NA PRÉVIA GRÁTIS</div>
          <div class="a t" style="left:70px;right:70px;top:350px;font-size:76px">{lab.capitalize().replace('dna', 'DNA')}</div>
          <div class="a" style="left:70px;right:70px;top:440px;font-size:40px;color:#ccc;font-weight:600">{sub}</div>
          <div class="a" style="left:{(1080 - w) // 2 - 12}px;top:530px;width:{w + 24}px;height:{h + 24}px;border-radius:34px;background:#EEF3F5;padding:12px;box-shadow:0 40px 90px rgba(0,0,0,.6);animation:pop .45s {t0 + .05:.2f}s both">
            <img src="{b64(V3 / f, 'image/png')}" style="width:{w}px;height:{h}px;display:block;border-radius:24px"></div>''')
    s3 = scene(C2, C3, f'''<div class="a" style="inset:0;background:radial-gradient(circle at 70% 75%,#0E4D64 0,transparent 60%),{INK}"></div>
''' + scr)
    s4 = scene(C3, T + .5, f'''<div class="a" style="inset:0;background:radial-gradient(circle at 30% 30%,#0E4D64 0,transparent 55%),{INK}"></div>
      <img class="a" src="{LOGO}" style="left:70px;top:300px;height:74px;animation:fade .3s {C3:.2f}s both">
      <div class="a t" style="left:70px;right:70px;top:520px;font-size:110px">{words(a['end'], C3 + .1, step=.12)}</div>
      <div class="a" style="left:70px;right:70px;top:1000px;height:170px;border-radius:999px;background:{LIME};color:{INK};display:flex;align-items:center;justify-content:center;font-family:Archivo;font-weight:800;font-size:{60 if len(a['cta']) < 24 else 52}px;animation:pop .45s {C3 + .6:.2f}s both,pulse 1s ease-in-out {C3 + 1.4:.2f}s 3">{a['cta']} →</div>
      <div class="a" style="left:70px;right:70px;top:1220px;text-align:center;font-size:40px;font-weight:700;animation:fade .4s {C3 + .9:.2f}s both">Prévia grátis · sem cadastro · 3 minutos</div>
      <div class="a m" style="left:0;right:0;top:1300px;text-align:center;font-size:32px;color:{LIME};animation:fade .4s {C3 + 1:.2f}s both">SPORTDNA.COM.BR/RACKET</div>''')
    fl = ''.join(f'<div class="a" style="inset:0;background:#fff;opacity:0;animation:flash .2s linear {t:.2f}s 1 forwards"></div>' for t in (C1, C2, C3))
    js = "<script>window.seek=t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000});</script>"
    return f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{s1}{s2}{s3}{s4}{fl}{js}'

async def render_layer(b, a, d, only=None):
    pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
    await pg.set_content(layer(a)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
    for i in (only if only is not None else range(round(T * FPS))):
        await pg.evaluate(f'seek({i / FPS})'); await pg.screenshot(path=str(d / f'{i:04d}.png'), omit_background=True)
    await pg.close()

async def video(ids, only=None):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=EXE)
        for a in ADS:
            if ids and a['id'] not in ids: continue
            v = a['id'] + '-v3'; d = TMP / v; shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
            fr = d / 'fr'; fr.mkdir()
            if only is not None:
                await render_layer(b, a, fr, only); continue
            seg_full(*a['a'], C1, d / 's1.mp4'); seg_split(*a['b'], *a['c'], C2 - C1, d / 's2.mp4'); seg_dark(T - C2, d / 's3.mp4')
            (d / 'l.txt').write_text(''.join(f"file '{d / f's{k}.mp4'}'\n" for k in (1, 2, 3)))
            ff('-f', 'concat', '-safe', '0', '-i', d / 'l.txt', '-c', 'copy', d / 'bg.mp4')
            await render_layer(b, a, fr)
            ff('-i', d / 'bg.mp4', '-framerate', FPS, '-i', fr / '%04d.png', '-i', MK / f"{a['mus']}.mp3",
               '-filter_complex', f'[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v];[2:a]atrim=0:{T},asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,afade=t=in:st=0:d=0.6,afade=t=out:st={T - 2.5}:d=2.5[a]',
               '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-r', FPS, '-c:a', 'aac', '-b:a', '192k', '-t', T, '-movflags', '+faststart', OUT / f'{v}_reels-stories-9x16.mp4')
            ff('-ss', 3.0, '-i', OUT / f'{v}_reels-stories-9x16.mp4', '-frames:v', 1, '-q:v', 2, OUT / f'{v}_capa-9x16.jpg')
            shutil.rmtree(fr); print('ok', v, flush=True)
        await b.close()

# ---------- estático ----------
def static_html(a, H_):
    bgp = TMP / f"{a['es']}-bg.jpg"; R.frame_jpg(*a['a'], bgp)
    tall = H_ == 1920
    f = 'v3_dna_card.png' if int(a['es'][-2:]) % 2 else 'v3_rank.png'
    L = max(len(x) for x in a['hook']); hs = 92 if L < 20 else (80 if L < 26 else 68)
    if tall: hs = int(hs * 1.12)
    mw, mh = (400, 600) if not tall else (440, 860)
    w, h = fit(f, mw, mh)
    items = ''.join(f'<div style="display:flex;gap:14px;align-items:flex-start;font-size:{30 if not tall else 36}px;font-weight:700;margin-bottom:14px"><span style="color:{LIME}">✓</span><span>{x}</span></div>'
                    for x in ('A sua raquete: o que ela traz e onde melhorar', 'O seu DNA de jogo', 'As 10 raquetes do seu perfil'))
    return f'''<!doctype html><meta charset="utf-8"><style>{CSS}html,body{{height:{H_}px}}</style>
    <div class="a" style="inset:0;background:url({b64(bgp, 'image/jpeg')}) center/cover"></div>
    <div class="a" style="inset:0;background:linear-gradient(180deg,rgba(10,10,10,.82) 0%,rgba(10,10,10,.62) 28%,rgba(10,10,10,.94) 52%,{INK} 100%)"></div>
    <div class="a" style="left:64px;right:64px;top:{60 if not tall else 150}px;bottom:{60 if not tall else 230}px;display:flex;flex-direction:column">
      <div style="display:flex;justify-content:space-between;align-items:center"><img src="{LOGO}" style="height:58px"><span class="m" style="font-size:26px;color:{LIME}">{a['kick']}</span></div>
      <div class="t" style="font-size:{hs}px;margin-top:{40 if not tall else 80}px">{'<br>'.join(hl(x) for x in a['hook'])}</div>
      <div style="display:flex;gap:30px;margin-top:{30 if not tall else 60}px;align-items:flex-start">
        <div style="flex:1;min-width:0"><div style="font-size:{32 if not tall else 38}px;line-height:1.3;font-weight:600;color:#ddd">{a['why']}</div>
          <div class="m" style="font-size:22px;color:{LIME};margin:{34 if not tall else 60}px 0 18px">NA PRÉVIA GRÁTIS VOCÊ VÊ</div>{items}</div>
        <div style="flex:none;width:{w + 20}px;border-radius:30px;background:#EEF3F5;padding:10px;box-shadow:0 40px 80px rgba(0,0,0,.6)">
          <img src="{b64(V3 / f, 'image/png')}" style="width:{w}px;height:{h}px;display:block;border-radius:22px"></div></div>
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
                await pg.screenshot(path=str(OUT / f"{a['es']}-v3_{suf}.png"))
            print('ok', a['es'], flush=True)
        await b.close()

if __name__ == '__main__':
    mode, ids = sys.argv[1], sys.argv[2:]
    asyncio.run(video(ids) if mode == 'video' else static(ids))

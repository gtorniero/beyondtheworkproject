"""ADC-RK-45 · "A quadra decide" · estático editorial (briefing de produção 16/12, compra do relatório).
Par P (com preço) e S (sem preço): mesma arte, muda só a linha de preço. 4 formatos: 4:5, 9:16, 1:1, 1,91:1.
Foto real (quadro do Mixkit 45495, raquete e bola na quadra, sem logo) + recorte legível da prévia real do site + "183 raquetes medidas".
Uso: python3 rk45.py"""
import asyncio, base64, subprocess
from pathlib import Path
from playwright.async_api import async_playwright
H = Path(__file__).resolve().parent; S = H.parent / 'social'; OUT = H / 'out45'; OUT.mkdir(exist_ok=True)
V3 = H.parent / 'cap/v3'; PH = H.parent / 'p45/f0.2.jpg'
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(Path(p).read_bytes()).decode()
def font(fam, f, w): return f"@font-face{{font-family:'{fam}';src:url({b64(S / 'pipeline/fonts' / f, 'font/woff2')}) format('woff2');font-weight:{w}}}"
FONTS = font('Archivo', 'Archivo-800.woff2', 800) + font('DM Sans', 'DMSans-var.woff2', '100 900') + font('JB', 'JBMono-var.woff2', '100 900')
LOGO = b64(S / 'pipeline/assets/sportdna/racketdna-logo-fundo-claro.svg', 'image/svg+xml')
LIME, INK = '#DDF247', '#0A0A0A'
FECHO = {'P': 'Prévia grátis. Relatório completo opcional por R$&nbsp;24,99, pagamento único.',
         'S': 'Prévia grátis. Relatório completo opcional, pago uma só vez.'}
FOTO = b64(PH, 'image/jpeg'); PREV = b64(V3 / 'v3_traz.png', 'image/png')

def html(var, W, Hh):
    k = W / 1080
    tall, wide, sq = Hh == 1920, W > Hh, W == Hh
    if wide:
        body = f'''<div class="a" style="left:48px;top:44px;width:560px"><img src="{LOGO}" style="height:44px">
          <div class="t" style="font-size:70px;margin-top:26px">Qual raquete combina com o seu jogo?</div>
          <div class="ft" style="font-size:22px;margin-top:22px;max-width:520px">{FECHO[var]}</div>
          <div class="cta" style="font-size:30px;margin-top:22px;padding:16px 26px">Fazer o teste grátis →</div></div>
          <div class="a ph" style="left:650px;top:40px;width:510px;height:548px"></div>
          <div class="a pv" style="left:600px;top:300px;width:330px;transform:rotate(-2deg)"><div class="m" style="font-size:13px;padding:4px 6px 6px;color:#0E4D64">NA PRÉVIA GRÁTIS</div><img src="{PREV}"></div>
          <div class="a badge" style="right:60px;top:70px;font-size:22px;padding:12px 18px"><b style="font-size:46px">183</b><br>raquetes medidas</div>'''
        return page(body, W, Hh)
    top = 150 if tall else 56
    hs = 118 if tall else (78 if sq else 100)
    ph_h = 800 if tall else (420 if sq else 560)
    ph_top = top + (520 if tall else (300 if sq else 450))
    pv_w = 560 if tall else (430 if sq else 520)
    body = f'''<div class="a" style="left:64px;right:64px;top:{top}px;display:flex;justify-content:space-between;align-items:center"><img src="{LOGO}" style="height:{56 if not sq else 46}px"><span class="m" style="font-size:24px">TESTE DE 3 MINUTOS</span></div>
      <div class="a t" style="left:64px;right:64px;top:{top + (110 if not sq else 80)}px;font-size:{hs}px">Qual raquete combina com o seu jogo?</div>
      <div class="a ph" style="left:64px;right:64px;top:{ph_top}px;height:{ph_h}px"></div>
      <div class="a pv" style="right:{40 if not sq else 44}px;top:{ph_top + (ph_h * .12):.0f}px;width:{pv_w}px;transform:rotate(2deg)"><div class="m" style="font-size:{18 if not sq else 15}px;padding:6px 8px 8px;color:#0E4D64">NA PRÉVIA GRÁTIS</div><img src="{PREV}"></div>
      <div class="a badge" style="left:96px;top:{ph_top + ph_h - (170 if not sq else 130)}px;font-size:{30 if not sq else 24}px"><b style="font-size:{78 if not sq else 58}px">183</b><br>raquetes medidas</div>
      <div class="a" style="left:64px;right:64px;bottom:{(230 if tall else 52)}px;display:flex;{'flex-direction:column;align-items:flex-start' if tall else 'align-items:center'};gap:28px">
        <div class="cta" style="font-size:{46 if tall else (40 if not sq else 34)}px">Fazer o teste grátis →</div>
        <div class="ft" style="font-size:{31 if tall else (25 if not sq else 22)}px;flex:1">{FECHO[var]}</div></div>'''
    return page(body, W, Hh)

def page(body, W, Hh):
    return f'''<!doctype html><meta charset="utf-8"><style>{FONTS}*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{Hh}px;overflow:hidden;background:{LIME};color:{INK};font-family:'DM Sans',sans-serif}}
.a{{position:absolute}} .t{{font-family:Archivo;font-weight:800;letter-spacing:-.035em;line-height:.98}}
.m{{font-family:JB;font-weight:700;letter-spacing:.1em}}
.ph{{border-radius:28px;background:url({FOTO}) 38% 70%/cover;box-shadow:0 30px 60px rgba(0,0,0,.25)}}
.pv{{background:#EEF3F5;border-radius:22px;padding:8px;box-shadow:0 30px 60px rgba(0,0,0,.35)}} .pv img{{width:100%;display:block;border-radius:16px}}
.badge{{background:{INK};color:#fff;border-radius:20px;padding:18px 24px;font-weight:700;line-height:1.1}} .badge b{{font-family:Archivo;color:{LIME};letter-spacing:-.03em}}
.cta{{background:{INK};color:{LIME};font-family:Archivo;font-weight:800;border-radius:18px;padding:22px 30px;white-space:nowrap}}
.ft{{font-weight:700;line-height:1.3}}
</style>{body}'''

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = await b.new_page()
        for var in ('P', 'S'):
            for (W, Hh, suf) in ((1080, 1350, 'feed-4x5'), (1080, 1920, 'stories-reels-9x16'), (1080, 1080, 'feed-1x1'), (1200, 628, 'busca-audience-1.91x1')):
                await pg.set_viewport_size({'width': W, 'height': Hh}); await pg.set_content(html(var, W, Hh))
                await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
                await pg.screenshot(path=str(OUT / f'ADC-RK-45-{var}-v1_{suf}.png'))
            print('ok', var, flush=True)
        await b.close()
asyncio.run(main())

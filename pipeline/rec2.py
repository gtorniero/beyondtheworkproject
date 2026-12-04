"""Grava a tela REAL do Retrozap (site local, 'Experimentar com um exemplo'), sem o selo de teste, com marcas de tempo para cortar. uso: rec2.py grupo|casal"""
import asyncio, subprocess, sys, time, os, glob, shutil, json
from playwright.async_api import async_playwright
MODO=sys.argv[1]; PUB='/home/user/gtorniero/retrozap/public'; PORT=8811 if MODO=='grupo' else 8812
srv=subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'-d',PUB],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
OUT=f'rec2-{MODO}'; shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
PICK=open('probe3.py').read().split('PICK="""')[1].split('"""')[0]
HIDE='#planoTeste,.sample,.anuncio,.cookies{display:none!important}'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,record_video_dir=OUT,record_video_size={'width':780,'height':1688})
    pg=await ctx.new_page(); t0=time.time(); log=[]
    mark=lambda s: log.append((round(time.time()-t0,2),s))
    pg.on('load', lambda *_: None)
    await pg.goto(f'http://localhost:{PORT}/?zerar=1'); await pg.add_style_tag(content=HIDE)
    if await pg.query_selector('.cookies button'):
      try: await pg.click('.cookies button',timeout=1500)
      except Exception: pass
    await pg.wait_for_timeout(1500); mark('home')
    if MODO=='casal': await pg.click('text=Casais'); await pg.wait_for_timeout(1500); mark('casal')
    await pg.click('#demo'); mark('demo')
    fin=0
    for i in range(90):
      if not fin and 'Gran Finale' in (await pg.evaluate("document.body.innerText")): fin=i
      await pg.add_style_tag(content=HIDE)
      s=await pg.evaluate(PICK)
      h=await pg.evaluate("(document.querySelector('h1,h2,.titulo')||{}).textContent||''")
      if not s:
        if (i>65) or (fin and i-fin>8): mark('fim '+h.strip()[:40]); break
        await pg.wait_for_timeout(600); continue
      t=await pg.evaluate(f"document.querySelector('{s}').textContent")
      dwell=3800 if s=='#rvl' or 'Próximo' in t else (2600 if s=='#next' else 2200)
      await pg.wait_for_timeout(dwell); mark(f'{s} {t.strip()[:28]} | {h.strip()[:30]}')
      try: await pg.click(s,timeout=2500)
      except Exception: mark('fail')
    await pg.wait_for_timeout(2500); mark('finale')
    H=await pg.evaluate('document.documentElement.scrollHeight'); y=0
    while y<H-844 and time.time()-t0<240:
      y+=6; await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(16)
    mark('scroll_end'); await pg.wait_for_timeout(1000)
    await ctx.close(); await b.close()
    v=glob.glob(OUT+'/*.webm')[0]; os.rename(v,f'{OUT}/rec.webm')
    json.dump(log,open(f'{OUT}/log.json','w'),ensure_ascii=False,indent=0)
    for l in log: print(*l)
try: asyncio.run(main())
finally: srv.terminate()

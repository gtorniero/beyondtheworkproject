import asyncio, subprocess, sys, time, json
from playwright.async_api import async_playwright
PUB='/home/user/gtorniero/retrozap/public'
srv=subprocess.Popen([sys.executable,'-m','http.server','8821','-d',PUB],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
G=['🏆','💬','🗣️','😂','🔥','👻','🤬','🎧','📰','💼','🔎','📚','🤙','🎙️','👀','📈','⚡','🌙','📸']
C=['🏆','💘','🥰','☀️','💌','💞','🗣️','❤️','🍕','🎧','👀','🌙','😂','📨']
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); pg=await b.new_page()
    await pg.goto('http://localhost:8821/?zerar=1'); await pg.wait_for_timeout(1200)
    out={}
    for casal,lst in ((False,G),(True,C)):
      for e in lst:
        s=await pg.evaluate("([e,c])=>iconeSVG(e,{casal:c})",[e,casal])
        out[('c' if casal else 'g')+'|'+e]=s
    json.dump(out,open('ic/icons.json','w'),ensure_ascii=False); print({k:(v is not None) for k,v in out.items()})
    await b.close()
try: asyncio.run(main())
finally: srv.terminate()

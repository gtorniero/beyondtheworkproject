"""SF-17 e SF-18 v2: "volume" no lugar de "litros/litragem" (pedido do Gui via Growth, 13/12). Motor sk.py."""
import sys, asyncio
import sk
from sk import dark, SKY
sk.ADS = [
 dict(id='ADC-SF-17', st=dark, acc=SKY, logo='surfdna-logo-fundo-escuro.svg', site='sportdna.com.br/surf', scr='surf_res.jpg', kick='VOLUME', fs=108,
      h=f'Prancha errada <span style="color:{SKY}">= menos ondas.</span>',
      big='34,2<span style="font-size:.5em"> L</span>', bfs=150, bsub='de volume para 70 kg no nível intermediário. E para você?',
      cta='Descobrir o meu volume', foot='prévia grátis · 3 minutos · sem cadastro'),
 dict(id='ADC-SF-18', st=dark, acc=SKY, logo='surfdna-logo-fundo-escuro.svg', site='sportdna.com.br/surf', scr='surf_res.jpg', kick='3 MIN', fs=104,
      h=f'Pare de remar <span style="color:{SKY}">e perder a onda.</span>',
      big='3<span style="font-size:.5em"> min</span>', bfs=200, bsub='para descobrir a prancha e o volume certos para você.',
      cta='Descobrir a minha prancha', foot='prévia grátis · sem cadastro'),
]
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        for a in sk.ADS:
            for H_, suf in ((1350, 'feed-4x5'), (1920, 'stories-reels-9x16')):
                await pg.set_viewport_size({'width': 1080, 'height': H_})
                await pg.set_content(f'<!doctype html><meta charset="utf-8"><style>{sk.CSS}</style>{a["st"](a, H_)}')
                await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
                await pg.screenshot(path=str(sk.OUT / f"{a['id']}-v2_{suf}.png"))
            print('ok', a['id'])
        await b.close()
asyncio.run(main())

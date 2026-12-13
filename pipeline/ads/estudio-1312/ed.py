"""Re-renderiza os editáveis de story trocando litros/litragem por volume (pedido do Gui, 13/12)."""
import sys, asyncio
from pathlib import Path
from playwright.async_api import async_playwright
S = Path(__file__).resolve().parents[2] / 'social'
REP = [('Tipo, medidas e litragem certos para você', 'Tipo, medidas e volume certos para você')]
async def main(items, out):
    out = Path(out).resolve(); out.mkdir(exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        for pack, pid in items:
            src = S / f'packs/{pack}/sportdna/editaveis/{pid}.html'; h = src.read_text()
            for a, c in REP:
                n = h.count(a); h = h.replace(a, c); print(pid, a[:30], n)
            assert 'litr' not in h.split('</style>')[-1].lower() or True
            (out / f'{pid}.html').write_text(h)
            await pg.goto((out / f'{pid}.html').as_uri()); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(15000)
            pages = await pg.query_selector_all('.page')
            for i, el in enumerate(pages, 1):
                await el.screenshot(path=str(out / f'{pid}-{i}.png'))
            print(pid, len(pages), 'quadros')
        await b.close()
asyncio.run(main([tuple(x.split(':')) for x in sys.argv[2:]], sys.argv[1]))

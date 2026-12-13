"""D-R23 v2: re-renderiza o reel do editável com "volume" no lugar de "litros" (pedido do Gui, 13/12). Mesmo áudio do v1."""
import asyncio, subprocess, shutil
from pathlib import Path
from playwright.async_api import async_playwright
H = Path(__file__).resolve().parent; S = H.parents[1] / 'social'
SRC = S / 'packs/S06/sportdna/editaveis/D-R23.html'; OUT = H / 'out'; FR = H / 'fr23'
async def main():
    h = SRC.read_text(); a = 'E sabe quantos litros tem a prancha. '; assert h.count(a) == 1
    h = h.replace(a, 'E sabe qual é o volume da prancha. '); (OUT / 'D-R23.html').write_text(h)
    shutil.rmtree(FR, ignore_errors=True); FR.mkdir()
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto((OUT / 'D-R23.html').as_uri() + '?render=1'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
        el = await pg.query_selector('.page')
        for i in range(450):
            await pg.evaluate(f'window.seek({i/30})')
            await el.screenshot(path=str(FR / f'{i:04d}.png'))
        await b.close()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', str(FR / '%04d.png'), '-i', str(S / 'packs/S06/sportdna/reels/D-R23.mp4'),
                    '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-t', '15', '-movflags', '+faststart', str(OUT / 'D-R23-v2.mp4')], check=True)
asyncio.run(main())

"""Tira a etiqueta "simulação · nomes de exemplo" / "dados de exemplo" dos reels do S05 (R-R19, R-R20, R-R21, D-R21) e o "por exemplo" do story D-S36.
Re-renderiza a partir do editável (window.seek), mantém o áudio original do MP4 aprovado para revisão."""
import asyncio, re, subprocess, shutil, sys
from pathlib import Path
from playwright.async_api import async_playwright
S5 = Path('/tmp/claude-0/-home-user-beyondtheworkproject/d7452b64-01ec-54a7-b200-d4dc961592d6/scratchpad/social/packs/S05'); H = Path(__file__).parent
REELS = {'R-R19': 'retrozap', 'R-R20': 'retrozap', 'R-R21': 'retrozap', 'D-R21': 'sportdna'}
LBL = re.compile(r'\s*<div class="abs[^"]*"[^>]*>(?:<span class="sim">)?(?:simulação · nomes de exemplo|SIMULAÇÃO · NOMES DE EXEMPLO|dados de exemplo · Turma do Churras)(?:</span>)?</div>')
async def reel(pid, br):
    ed = S5 / br / 'editaveis' / f'{pid}.html'; t = ed.read_text(); n = len(LBL.findall(t)); assert n >= 1, pid
    t = LBL.sub('', t); assert not re.search(r'exemplo|simula', re.sub(r'data:[^"\')]+', '', t), re.I), pid; ed.write_text(t)
    src = S5 / br / 'reels' / f'{pid}.mp4'; T = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(src)]))
    fr = H / pid; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto(ed.as_uri() + '?render=1'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
        for i in range(int(round(T * 30))):
            await pg.evaluate(f'seek({i / 30})'); await pg.screenshot(path=str(fr / f'{i:04d}.jpg'), type='jpeg', quality=94)
        await b.close()
    tmp = H / f'{pid}.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '30', '-i', str(fr / '%04d.jpg'), '-i', str(src), '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p',
                    '-c:a', 'copy', '-t', str(T), '-movflags', '+faststart', str(tmp)], check=True)
    shutil.copy(src, H / f'{pid}-antes.mp4'); shutil.copy(tmp, src); print('ok', pid, n, 'etiqueta(s) removida(s)', T, 's')
async def story():
    ed = S5 / 'sportdna' / 'editaveis' / 'D-S36.html'; t = ed.read_text()
    a = 'Junta o melhor das duas: por exemplo, controle de uma e conforto da outra.'; assert a in t
    t = t.replace(a, 'Junta o melhor das duas: o controle de uma e o conforto da outra.'); ed.write_text(t)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto(ed.as_uri()); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        H_ = await pg.evaluate('document.documentElement.scrollHeight'); print('altura', H_)
        await pg.set_viewport_size({'width': 1080, 'height': H_}); await pg.screenshot(path=str(H / 'D-S36-full.png'), full_page=True)
        await b.close()
which = sys.argv[1:] or ['story'] + list(REELS)
for w in which:
    asyncio.run(story() if w == 'story' else reel(w, REELS[w]))

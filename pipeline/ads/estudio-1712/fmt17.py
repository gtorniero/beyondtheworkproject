"""17/12 (noite): formatos extras dos 5 ADs dos briefs do Growth aprovados na Mesa (DIRECAO: aprovado o principal, o Estúdio entrega as outras dimensões sem nova aprovação).
RK-20-D/E (vídeo 9:16): 4:5 e 1:1 com o vídeo inteiro no fundo preto; 16:9 in-stream com painel; capas 4:5 e 1:1.
RK-20-F (estático 1:1): 4:5, 9:16 e 1,91:1 recompostos com as mesmas telas (recortadas do RK-20-D, que usa as mesmas capturas).
RK-02-v3 (motion mudo 9:16, fundo lima): estático e motion 4:5, 1:1 e 1,91:1 recompostos pelo mesmo HTML.
SF-13-v3: 4:5 e 1:1 do SF-13-v2 aprovado + oferta "Relatório R$ 19,99" e legendinha do site desfocada (igual ao 9:16 v3); estáticos idem.
Uso: python3 fmt17.py [rk20 rk20f rk02 sf13]   (roda de qualquer pasta; escreve direto em ads/aprovados/sportdna)"""
import sys, asyncio, base64, subprocess, shutil
from pathlib import Path
from playwright.async_api import async_playwright
from PIL import Image
H = Path(__file__).resolve().parent; S = H.parents[2]; AP = S / 'ads/aprovados/sportdna'
TMP = Path('/tmp/claude-0/s/503858407210/scratchpad/fmt17'); TMP.mkdir(parents=True, exist_ok=True)
FPS = 30; LIME, INK, PET, SURF = '#DDF247', '#0A0A0A', '#0E4D64', '#6CCFF6'
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(Path(p).read_bytes()).decode()
def font(fam, f, w): return f"@font-face{{font-family:'{fam}';src:url({b64(S / 'pipeline/fonts' / f, 'font/woff2')}) format('woff2');font-weight:{w}}}"
FONTS = font('Archivo', 'Archivo-800.woff2', 800) + font('DM Sans', 'DMSans-var.woff2', '100 900') + font('JB', 'JBMono-var.woff2', '100 900') + font('Syne', 'Syne-800.woff2', 800)
LOGO = b64(S / 'pipeline/assets/sportdna/racketdna-logo-fundo-escuro.svg', 'image/svg+xml')
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *map(str, a)], check=True)
def dur(p, st): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', st, '-show_entries', 'stream=duration', '-of', 'csv=p=0', str(p)]).decode().split()[0])
CSS = FONTS + f'''*{{margin:0;padding:0;box-sizing:border-box}}html,body{{overflow:hidden;background:{INK};font-family:'DM Sans',sans-serif;color:#fff}}
.a{{position:absolute}} .t{{font-family:Archivo;font-weight:800;letter-spacing:-.025em;line-height:1.16}} .m{{font-family:JB;font-weight:700;letter-spacing:.1em}}
.cx{{display:inline-block;background:{INK};color:#fff;padding:2px 22px 8px;margin:0 0 10px}} .cxa{{background:{LIME};color:{INK}}}
.card{{position:absolute;overflow:hidden;border-radius:34px;background:#EEF3F5;box-shadow:0 40px 100px rgba(0,0,0,.6);border:6px solid #fff}}
.btn{{background:{LIME};color:{INK};font-family:Archivo;font-weight:800;border-radius:999px;display:flex;align-items:center;justify-content:center}}
@keyframes pop{{0%{{opacity:0;transform:translateY(26px) scale(.92)}}70%{{opacity:1;transform:translateY(-3px) scale(1.03)}}100%{{opacity:1;transform:none}}}}
@keyframes fade{{from{{opacity:0}}to{{opacity:1}}}}'''
JS = "<script>window.seek=t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000});</script>"
async def shoot(html, W, Hh, out=None, frames=None, d=None):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = await b.new_page(viewport={'width': W, 'height': Hh})
        await pg.set_content(html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        if frames is None:
            await pg.evaluate('seek(99)') if 'seek' in html else None
            await pg.screenshot(path=str(out))
        else:
            for i in range(frames):
                await pg.evaluate(f'seek({i / FPS})'); await pg.screenshot(path=str(d / f'{i:04d}.png'))
        await b.close()

# ---------------- RK-20-D / RK-20-E: pads + painel 16:9 + capas ----------------
END = {'ADC-RK-20-D-v1': ('Antes de comprar,', 'faça o teste.'), 'ADC-RK-20-E-v1': ('Descubra a raquete', 'do seu jogo.')}
def rk20():
    for v, (l1, l2) in END.items():
        d = AP / v; src = d / f'{v}_reels-stories-9x16.mp4'; bg = INK.replace('#', '0x')
        ff('-i', src, '-vf', f'scale=-2:1350,pad=1080:1350:(ow-iw)/2:0:{bg}', '-c:v', 'libx264', '-crf', 18, '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', d / f'{v}_video-feed-4x5.mp4')
        ff('-i', src, '-vf', f'scale=-2:1080,pad=1080:1080:(ow-iw)/2:0:{bg}', '-c:v', 'libx264', '-crf', 18, '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', d / f'{v}_video-feed-coluna-1x1.mp4')
        html = f'''<!doctype html><meta charset="utf-8"><style>{CSS}html,body{{width:1920px;height:1080px}}</style>
        <div class="a" style="width:900px;height:900px;border-radius:50%;filter:blur(160px);background:{PET};opacity:.8;left:-300px;top:-250px"></div>
        <img class="a" src="{LOGO}" style="left:150px;top:150px;height:76px">
        <div class="a t" style="left:150px;top:330px;width:900px;font-size:104px;line-height:1.02">{l1}<br><span style="color:{LIME}">{l2}</span></div>
        <div class="a btn" style="left:150px;top:700px;width:620px;height:120px;font-size:46px">Fazer o teste de 3 min →</div>
        <div class="a m" style="left:150px;top:860px;font-size:30px;color:{LIME}">PRÉVIA GRÁTIS · SEM CADASTRO</div><div class="a m" style="left:150px;top:912px;font-size:30px;color:#9aa">SPORTDNA.COM.BR/RACKET</div>'''
        pp = TMP / f'{v}_painel.png'; asyncio.run(shoot(html, 1920, 1080, pp))
        ff('-loop', 1, '-i', pp, '-i', src, '-filter_complex', '[1:v]scale=-2:1000[v];[0:v][v]overlay=1920-w-150:40:shortest=1,format=yuv420p[o]', '-map', '[o]', '-map', '1:a',
           '-c:v', 'libx264', '-crf', 18, '-r', FPS, '-c:a', 'copy', '-movflags', '+faststart', d / f'{v}_video-instream-16x9.mp4')
        ff('-ss', 1.4, '-i', d / f'{v}_video-feed-4x5.mp4', '-frames:v', 1, '-q:v', 2, d / f'{v}_capa-4x5.jpg')
        ff('-ss', 1.4, '-i', d / f'{v}_video-feed-coluna-1x1.mp4', '-frames:v', 1, '-q:v', 2, d / f'{v}_capa-1x1.jpg')
        for f in ('video-feed-4x5', 'video-feed-coluna-1x1', 'video-instream-16x9'):
            p = d / f'{v}_{f}.mp4'; assert abs(dur(p, 'v:0') - 15) < .15 and abs(dur(p, 'a:0') - 15) < .15, (p, dur(p, 'v:0'), dur(p, 'a:0'))
        print('ok', v, flush=True)

# ---------------- RK-20-F: recomposições com as mesmas telas ----------------
def rk20f():
    v = 'ADC-RK-20-F-v1'; d = AP / v
    # recorta as duas telas do RK-20-D (mesmas capturas v3_dna_card / v3_rank do b17.py): card em (150,620) 780×1000, borda 6
    fr = TMP / 'rk20d'; fr.mkdir(exist_ok=True); src = AP / 'ADC-RK-20-D-v1/ADC-RK-20-D-v1_reels-stories-9x16.mp4'
    ff('-ss', 7.6, '-i', src, '-frames:v', 1, fr / 't7.png'); ff('-ss', 11.2, '-i', src, '-frames:v', 1, fr / 't10.png')
    Image.open(fr / 't7.png').crop((156, 626, 924, 1614)).save(fr / 'dna.png'); Image.open(fr / 't10.png').crop((156, 626, 924, 1614)).save(fr / 'rank.png')
    DNA, RANK = b64(fr / 'dna.png', 'image/png'), b64(fr / 'rank.png', 'image/png')
    def words(lines):
        return '<br>'.join(' '.join(f'<span class="cx{" cxa" if hl else ""}">{w}</span>' for w in txt.split(' ')) for txt, hl in lines)
    TITLE = words([('Não compre', False), ('antes do', False), ('teste.', True)])
    BODY = f'Peso, cabeça, corda e tensão mudam o seu jogo. <span style="color:{LIME}">Veja o seu DNA de jogo grátis.</span>'
    def page(W, Hh, L):
        return f'''<!doctype html><meta charset="utf-8"><style>{CSS}html,body{{width:{W}px;height:{Hh}px}} .cx{{padding:{L['pad']}}}</style>
        <div class="a" style="width:{L['blob']}px;height:{L['blob']}px;border-radius:50%;filter:blur(150px);background:{PET};opacity:.9;right:-260px;top:-200px"></div>
        <img class="a" src="{LOGO}" style="left:{L['x']}px;top:{L['logo']}px;height:{L['lh']}px">
        <div class="a m" style="right:{L['x']}px;top:{L['logo'] + 16}px;font-size:{L['ms']}px;color:#9aa">TESTE DE 3 MIN</div>
        <div class="a t" style="left:{L['x']}px;top:{L['tt']}px;width:{L['tw']}px;font-size:{L['ts']}px;line-height:1.1">{TITLE}</div>
        <div class="a" style="left:{L['x']}px;top:{L['bt']}px;width:{L['bw']}px;font-size:{L['bs']}px;font-weight:700;line-height:1.3;color:#E8E8E4">{BODY}</div>
        <div class="card" style="left:{L['c1'][0]}px;top:{L['c1'][1]}px;width:{L['c1'][2]}px;height:{L['c1'][3]}px;transform:rotate({L['c1'][4]}deg)"><img src="{DNA}" style="width:100%;margin-top:-20px"></div>
        <div class="card" style="left:{L['c2'][0]}px;top:{L['c2'][1]}px;width:{L['c2'][2]}px;height:{L['c2'][3]}px;transform:rotate({L['c2'][4]}deg)"><img src="{RANK}" style="width:100%"></div>
        <div class="a btn" style="left:{L['x']}px;top:{L['btn']}px;width:{L['btnw']}px;height:{L['btnh']}px;font-size:{L['btns']}px">Fazer o teste grátis →</div>
        <div class="a m" style="left:{L['x']}px;top:{L['url']}px;font-size:{L['us']}px;color:{LIME}">PRÉVIA GRÁTIS · SEM CADASTRO · SPORTDNA.COM.BR/RACKET</div>'''
    LAY = {
     'feed-4x5': (1080, 1350, dict(pad='2px 22px 8px', blob=800, x=60, logo=58, lh=54, ms=26, tt=170, tw=600, ts=82, bt=500, bw=560, bs=38, c1=(80, 700, 400, 430, -2), c2=(540, 760, 440, 350, 2), btn=1176, btnw=500, btnh=104, btns=40, url=1300, us=24)),
     'stories-reels-9x16': (1080, 1920, dict(pad='2px 22px 8px', blob=900, x=60, logo=300, lh=60, ms=28, tt=390, tw=700, ts=96, bt=750, bw=640, bs=44, c1=(80, 940, 420, 420, -2), c2=(560, 1000, 440, 360, 2), btn=1396, btnh=112, btnw=560, btns=44, url=1536, us=26)),
     'busca-audience-1.91x1': (1200, 628, dict(pad='0 14px 5px', blob=600, x=50, logo=40, lh=40, ms=20, tt=104, tw=520, ts=58, bt=330, bw=480, bs=25, c1=(700, 60, 240, 270, 3), c2=(900, 310, 250, 200, -2), btn=430, btnw=360, btnh=66, btns=28, url=520, us=18)),
    }
    for name, (W, Hh, L) in LAY.items():
        asyncio.run(shoot(page(W, Hh, L), W, Hh, d / f'{v}_{name}.png')); print('ok', v, name, flush=True)

# ---------------- RK-02-v3: mesmo motion em 4:5, 1:1 e 1,91:1 ----------------
def rk02():
    v = 'ADC-RK-02-v3'; d = AP / v; T = 6.0
    tiles = [('183', 'raquetes com specs medidas'), ('379', 'casos de especialistas'), ('776', 'avaliações lidas'), ('R$ 24,99', 'relatório completo, pagamento único')]
    def page(W, Hh, L):
        tl = ''
        for k, (n, l) in enumerate(tiles):
            x = L['tx'][k % 2]; y = L['ty'][k // 2]
            tl += (f'<div class="a" style="left:{x}px;top:{y}px;width:{L["tw"]}px;height:{L["th"]}px;background:#fff;border-radius:{L["tr"]}px;padding:{L["tp"]}px {L["tp"] // 2}px 0;animation:pop .4s cubic-bezier(.2,.8,.2,1) {.5 + k * .45:.2f}s both">'
                   f'<div style="font-family:Syne;font-weight:800;font-size:{L["ns"] if len(n) < 6 else L["ns"] // 2}px;line-height:.8;letter-spacing:-.02em;white-space:nowrap">{n}</div><div style="font-size:{L["ls"]}px;margin-top:{L["ls"] * .7:.0f}px;line-height:1.15">{l}</div></div>')
        return f'''<!doctype html><meta charset="utf-8"><style>{CSS}html,body{{width:{W}px;height:{Hh}px;background:{LIME};color:{INK}}}</style>
        <div class="a m" style="left:{L['x']}px;top:{L['lab']}px;font-size:{L['labs']}px;font-weight:500;letter-spacing:.16em">RACKET DNA · 3 MIN</div>
        <div class="a" style="right:{L['x']}px;top:{L['lab'] - 16}px;background:{INK};border-radius:14px;padding:{L['lp']}px {L['lp'] + 8}px"><img src="{LOGO}" style="height:{L['lh']}px;display:block"></div>
        <div class="a t" style="left:{L['x']}px;top:{L['tt']}px;width:{L['tw_']}px;font-size:{L['ts']}px;line-height:.99;letter-spacing:-.035em">A raquete certa para o seu jogo e para o seu braço.</div>
        <div class="a" style="left:{L['x']}px;top:{L['st']}px;width:{L['tw_']}px;font-size:{L['ss']}px;animation:fade .4s .2s both">Parece simples. Não é. Prévia grátis antes de pagar.</div>{tl}
        <div class="a" style="left:{L['x']}px;top:{L['btn']}px;background:{INK};color:#fff;border-radius:14px;padding:{L['bp']}px {L['bp'] * 2}px;font-family:'DM Sans';font-weight:700;font-size:{L['bs']}px;animation:pop .4s 2.4s both">Fazer o teste</div>''' + JS
    LAY = {
     'feed-4x5': (1080, 1350, dict(x=70, lab=76, labs=28, lp=12, lh=32, tt=140, tw_=940, ts=104, st=560, ss=36, tx=(70, 555), ty=(660, 900), tw=455, th=220, tr=24, tp=48, ns=100, ls=28, btn=1176, bp=20, bs=38)),
     'feed-coluna-1x1': (1080, 1080, dict(x=70, lab=66, labs=26, lp=10, lh=30, tt=120, tw_=940, ts=86, st=400, ss=32, tx=(70, 555), ty=(470, 690), tw=455, th=200, tr=22, tp=42, ns=92, ls=26, btn=940, bp=18, bs=34)),
     'busca-audience-1.91x1': (1200, 628, dict(x=50, lab=46, labs=20, lp=8, lh=24, tt=90, tw_=560, ts=62, st=330, ss=24, tx=(640, 920), ty=(80, 330), tw=260, th=210, tr=18, tp=40, ns=74, ls=20, btn=430, bp=14, bs=26)),
    }
    NAMES = {'feed-4x5': ('feed-4x5_hero.png', 'video-feed-4x5.mp4'), 'feed-coluna-1x1': ('feed-coluna-1x1.png', 'video-feed-instream-1x1.mp4'), 'busca-audience-1.91x1': ('busca-audience-1.91x1.png', None)}
    for name, (W, Hh, L) in LAY.items():
        html = page(W, Hh, L); st, mv = NAMES[name]
        fr = TMP / f'rk02_{name}'; shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
        asyncio.run(shoot(html, W, Hh, frames=round(T * FPS) if mv else 1, d=fr)) if mv else asyncio.run(shoot(html.replace(JS, '') + JS, W, Hh, frames=None, out=fr / 'still.png'))
        if mv:
            shutil.copy(fr / f'{round(5.5 * FPS):04d}.png', d / f'{v}_{st}')
            ff('-framerate', FPS, '-i', fr / '%04d.png', '-c:v', 'libx264', '-crf', 18, '-pix_fmt', 'yuv420p', '-r', FPS, '-an', '-movflags', '+faststart', d / f'{v}_{mv}')
        else:
            shutil.copy(fr / 'still.png', d / f'{v}_{st}')
        print('ok', v, name, flush=True)

# ---------------- SF-13-v3: oferta + desfoque nos formatos do v2 ----------------
def sf13():
    v = 'ADC-SF-13-v3'; d = AP / v; V2 = AP / 'ADC-SF-13-v2'
    def badge(fs, h, out):
        html = f'''<!doctype html><meta charset="utf-8"><style>{CSS}html,body{{background:transparent;width:600px;height:{h + 10}px}}</style>
        <div class="a" style="left:0;top:0;height:{h}px;border-radius:{h // 4}px;background:#0B2230;border:3px solid {SURF};display:inline-flex;align-items:center;padding:0 {fs * .65:.0f}px">
          <div style="font-family:Archivo;font-weight:800;font-size:{fs}px;color:#fff;white-space:nowrap">Relatório <span style="color:{SURF}">R$&nbsp;19,99</span></div></div>'''
        async def go():
            async with async_playwright() as p:
                b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = await b.new_page(viewport={'width': 600, 'height': h + 10})
                await pg.set_content(html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
                await pg.screenshot(path=str(out), omit_background=True); await b.close()
        asyncio.run(go())
    # (fonte, altura, x, y do badge) e (w,h,x,y do desfoque) por formato
    CFG = {'4x5': dict(fs=35, h=84, bx=50, by=1040, blur=(300, 56, 660, 975)), '1x1': dict(fs=29, h=70, bx=46, by=820, blur=(240, 44, 730, 778)),
           '9x16': dict(fs=40, h=96, bx=52, by=1232, blur=(300, 70, 680, 1215)), '191': dict(fs=22, h=54, bx=50, by=426, blur=(170, 40, 945, 365))}
    for k, c in CFG.items(): badge(c['fs'], c['h'], TMP / f'sf13_badge_{k}.png')
    def filt(c, t_on=6.0, still=False):
        bw, bh, bx_, by_ = c['blur'] if c['blur'] else (0, 0, 0, 0)
        en = '' if still else f":enable='gte(t,{t_on})'"
        en_bl = '' if still else ":enable='gte(t,1.2)'"
        f = '[0:v]'
        if c['blur']: f += f"split[a][b];[b]crop={bw}:{bh}:{bx_}:{by_},boxblur={6 if bh < 50 else 8}:2[bl];[a][bl]overlay={bx_}:{by_}{en_bl}[v0];"
        else: f += 'null[v0];'
        fade = '' if still else 'fade=t=in:st=6.0:d=0.35:alpha=1,'
        f += f"[1:v]format=rgba,{fade}null[o];[v0][o]overlay={c['bx']}:{c['by']}{en},format={'rgb24' if still else 'yuv420p'}[v]"
        return f
    for k, src, out in (('4x5', 'video-feed-4x5.mp4', 'video-feed-4x5.mp4'), ('1x1', 'video-feed-coluna-1x1.mp4', 'video-feed-coluna-1x1.mp4')):
        c = CFG[k]
        ff('-i', V2 / f'ADC-SF-13-v2_{src}', '-loop', 1, '-t', 12, '-i', TMP / f'sf13_badge_{k}.png', '-filter_complex', filt(c), '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-crf', 18, '-c:a', 'copy', '-movflags', '+faststart', d / f'{v}_{out}')
        p = d / f'{v}_{out}'; assert abs(dur(p, 'v:0') - 12) < .15 and abs(dur(p, 'a:0') - 12) < .15, (p, dur(p, 'v:0'), dur(p, 'a:0'))
        ff('-ss', 11.5, '-i', p, '-frames:v', 1, '-q:v', 2, d / f'{v}_capa-{k}.jpg')
    for k, src, out in (('4x5', 'feed-4x5.png', 'feed-4x5.png'), ('1x1', 'feed-1x1.png', 'feed-1x1.png'), ('9x16', 'stories-reels-9x16.png', 'stories-reels-9x16.png'), ('191', 'busca-audience-1.91x1.png', 'busca-audience-1.91x1.png')):
        c = CFG[k]
        ff('-i', V2 / f'ADC-SF-13-v2_{src}', '-i', TMP / f'sf13_badge_{k}.png', '-filter_complex', filt(c, still=True), '-map', '[v]', '-frames:v', 1, d / f'{v}_{out}')
    print('ok', v, flush=True)

if __name__ == '__main__':
    for j in (sys.argv[1:] or ['rk20', 'rk20f', 'rk02', 'sf13']):
        {'rk20': rk20, 'rk20f': rk20f, 'rk02': rk02, 'sf13': sf13}[j]()

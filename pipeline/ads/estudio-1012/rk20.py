"""RACKET DNA · variações (10/12) para as campanhas Compra|Escolher raquete e Compra|Avaliar raquete.
Ganchos novos sobre o corpo do ADC-RK-02-v2 (melhor CPA) e o gancho do ADC-RK-09-v5 (53% de retenção em 3 s) com fechos/CTAs novos.
9:16 1080x1920, 12 s, sem voz, música Mixkit, imagens de banco (sem rosto em close) e telas reais do teste. Sem preço na arte."""
import sys, asyncio, subprocess, base64
from pathlib import Path
H = Path(__file__).resolve().parent; W = H.parent; sys.path.insert(0, str(W / 'n1'))
_a = sys.argv; sys.argv = sys.argv[:1]
import kvx
sys.argv = _a
K = kvx.K; T = H / 'tmp'; OUT = H / 'out'; MK = W.parent / 'mk'; C2 = W / 'clips2' / 'tenis'; C1 = W / 'clips'; SCR = W / 'n1' / 'scr'
LIME, INK = '#DDF247', '#0A0A0A'
LOGO = (W.parent / 'social' / 'pipeline' / 'ads' / 'reels' / 'racketdna-logo-fundo-escuro.svg')
def u(p, mime='image/jpeg'): return f'data:{mime};base64,' + base64.b64encode(Path(p).read_bytes()).decode()
CSS = K.FONTS + """*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:transparent;font-family:'DM Sans',sans-serif}
.t{font-family:Archivo,sans-serif;font-weight:800;letter-spacing:-.02em;line-height:1.18;color:#fff}
.cx{display:inline;background:#0A0A0A;color:#fff;padding:4px 24px;box-decoration-break:clone;-webkit-box-decoration-break:clone}.cxa{background:#DDF247;color:#0A0A0A}
.a{position:absolute}.m{font-family:'JetBrains Mono',monospace;font-weight:700;letter-spacing:.08em}"""
def hook(lines, top=330, fs=112):
    return f'<div class="a" style="left:70px;right:70px;top:{top}px"><div class="t" style="font-size:{fs}px">' + '<br>'.join(f'<span class="cx{" cxa" if a else ""}">{t}</span>' for t, a in lines) + '</div></div>'
def nums(top=1080):
    cells = [('183', 'raquetes com specs medidas'), ('379', 'casos de especialistas'), ('670', 'avaliações de testadores'), ('3 min', 'pra fazer o teste')]
    return (f'<div class="a" style="left:70px;right:70px;top:{top}px;display:grid;grid-template-columns:1fr 1fr;gap:24px">' +
            ''.join(f'<div style="background:#fff;border-radius:28px;padding:26px 30px"><div style="font-family:Syne,sans-serif;font-weight:800;font-size:96px;line-height:1;color:{INK}">{n}</div><div style="font-size:30px;font-weight:700;color:#333;margin-top:8px">{l}</div></div>' for n, l in cells) + '</div>')
def phone(img, top=560, w=640):
    h = int(w * 1919 / 1080)
    return f'<div class="a" style="left:{(1080 - w) // 2 - 16}px;top:{top}px;width:{w + 32}px;height:{min(h, 1920 - top - 120) + 32}px;border-radius:60px;background:#111;padding:16px;box-shadow:0 40px 100px rgba(0,0,0,.6)"><img src="{u(SCR / img)}" style="width:100%;height:100%;object-fit:cover;object-position:top;border-radius:46px"></div>'
def endcard(l1, l2, cta, chip):
    return (f'<div class="a" style="inset:0;background:{INK}"></div><div class="a" style="width:900px;height:900px;border-radius:50%;filter:blur(160px);background:#0E4D64;opacity:.8;left:-300px;top:-250px"></div>'
            f'<div class="a" style="left:0;right:0;top:300px;display:flex;justify-content:center"><img src="{u(LOGO, "image/svg+xml")}" style="height:80px"></div>'
            f'<div class="a t" style="left:70px;right:70px;top:560px;font-size:120px;line-height:1.02;text-align:center">{l1}<br><span style="color:{LIME}">{l2}</span></div>'
            f'<div class="a" style="left:110px;right:110px;top:1020px;height:170px;border-radius:999px;background:{LIME};color:{INK};display:flex;align-items:center;justify-content:center;font-family:Archivo,sans-serif;font-weight:800;font-size:60px">{cta} →</div>'
            f'<div class="a m" style="left:0;right:0;top:1250px;text-align:center;font-size:40px;color:{LIME}">{chip}</div>'
            f'<div class="a m" style="left:0;right:0;top:1330px;text-align:center;font-size:36px;color:#9aa">SPORTDNA.COM.BR/RACKET</div>')
# cenas: ('foot', clip, ss, dur, overlay) | ('phone', dur, overlay_html_with_phone, bgclip?, ss) | ('end', dur, html) | ('cut', src, ss, dur)
V = {
 'ADC-RK-20-A': ('830', [
    ('foot', C2 / '869.mp4', 2.0, 3.0, hook([('Você tá jogando', 0), ('com a raquete', 0), ('errada?', 1)])),
    ('foot', C2 / '13999.mp4', 1.0, 3.2, hook([('Peso, cabeça, corda', 0), ('e tensão mudam tudo.', 1)], top=300, fs=92) + nums()),
    ('phone', 2.8, hook([('As 3 do seu jogo,', 0), ('com o seu DNA Score.', 1)], top=200, fs=84) + phone('racket_res.jpg', top=560)),
    ('end', 3.0, endcard('Descubra a', 'sua raquete.', 'Fazer o teste de 3 min', 'PRÉVIA GRÁTIS · SEM CADASTRO'))]),
 'ADC-RK-20-B': ('830', [
    ('foot', C2 / '23946.mp4', 1.0, 3.0, hook([('Cotovelo doendo', 0), ('depois do jogo?', 1)])),
    ('foot', C2 / '869.mp4', 8.0, 3.2, hook([('Pode ser a raquete.', 1), ('Peso e rigidez', 0), ('cobram no braço.', 0)], fs=96) + nums()),
    ('phone', 2.8, hook([('O teste pergunta', 0), ('onde dói.', 1)], top=200, fs=90) + phone('racket_q2.jpg', top=520)),
    ('end', 3.0, endcard('Ache a raquete', 'do seu braço.', 'Ver a minha raquete', 'PRÉVIA GRÁTIS · 3 MIN'))]),
 'ADC-RK-20-C': ('830', [
    ('foot', C2 / '23639.mp4', 0.5, 3.0, hook([('3 minutos.', 1), ('Uma raquete', 0), ('certa pro seu jogo.', 0)])),
    ('foot', C2 / '14057.mp4', 1.0, 3.2, hook([('Você responde.', 0), ('O RACKET DNA cruza', 0), ('com 183 raquetes.', 1)], fs=92) + nums()),
    ('phone', 2.8, hook([('E mostra o seu', 0), ('perfil de jogo.', 1)], top=200, fs=90) + phone('racket_card.jpg', top=520)),
    ('end', 3.0, endcard('Faça o teste', 'agora.', 'Começar o teste grátis', 'RESULTADO NA HORA'))]),
 'ADC-RK-14-v2': ('859', [
    ('foot', C1 / '45495.mp4', 0.0, 3.0, hook([('Sua raquete é', 0), ('a certa pra você?', 1)])),
    ('phone', 3.4, hook([('Avaliação grátis:', 1), ('onde ela acerta e', 0), ('o que pesa contra.', 0)], top=180, fs=84) + phone('racket_free_pesa.jpg', top=600)),
    ('foot', C2 / '13999.mp4', 4.0, 2.6, hook([('Conforto no braço,', 0), ('peso e controle.', 0), ('Nota de 0 a 10.', 1)], fs=100)),
    ('end', 3.0, endcard('Avalie a sua', 'raquete.', 'Avaliar grátis', 'GRÁTIS · 3 MIN · SEM CADASTRO'))]),
 'ADC-RK-09-v6': ('830', [('cut', W.parent / 'social/ads/aprovados/sportdna/ADC-RK-09-v5/ADC-RK-09-v5_reels-stories-9x16_sem-audio.mp4', 0, 9.2),
    ('end', 2.8, endcard('Antes de comprar,', 'faça o teste.', 'Ver a minha prévia grátis', 'GRÁTIS · 3 MIN'))]),
 'ADC-RK-09-v7': ('830', [('cut', W.parent / 'social/ads/aprovados/sportdna/ADC-RK-09-v5/ADC-RK-09-v5_reels-stories-9x16_sem-audio.mp4', 0, 9.2),
    ('end', 2.8, endcard('As 3 raquetes', 'do seu jogo.', 'Ver o meu relatório', 'PRÉVIA GRÁTIS ANTES DE PAGAR'))]),
}
async def shots(jobs):
    async with K.async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        for html, out, transp in jobs:
            await pg.set_content(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{html}'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(100)
            await pg.screenshot(path=str(out), omit_background=transp)
        await b.close()
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *a], check=True)
ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', '-an']
def render(name):
    mus, sc = V[name]; d = T / name; d.mkdir(parents=True, exist_ok=True); jobs = []
    for i, s in enumerate(sc):
        if s[0] in ('foot',): jobs.append((s[4], d / f'o{i}.png', True))
        if s[0] in ('phone',): jobs.append(('<div class="a" style="inset:0;background:#0A0A0A"></div><div class="a" style="width:900px;height:900px;border-radius:50%;filter:blur(160px);background:#0E4D64;opacity:.7;right:-300px;bottom:-200px"></div>' + s[2], d / f'o{i}.png', False))
        if s[0] == 'end': jobs.append((s[2], d / f'o{i}.png', False))
    asyncio.run(shots(jobs)); segs = []
    for i, s in enumerate(sc):
        o = d / f's{i}.mp4'
        if s[0] == 'foot':
            _, clip, ss, dur, _h = s
            vf = f"[0:v]crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,zoompan=z='1+0.04*on/({int(dur*30)})':d=1:s=1080x1920:fps=30,eq=brightness=-0.06[b];[1:v]format=rgba,fade=t=in:st=0.15:d=0.25:alpha=1[t];[b][t]overlay=0:0"
            ff('-ss', str(ss), '-t', str(dur), '-i', str(clip), '-loop', '1', '-t', str(dur), '-i', str(d / f'o{i}.png'), '-filter_complex', vf, *ENC, '-t', str(dur), str(o))
        elif s[0] == 'phone':
            dur = s[1]; vf = f"[0:v]scale=1080:1920,zoompan=z='1+0.02*on/({int(dur*30)})':d=1:s=1080x1920:fps=30,fade=t=in:st=0:d=0.2"
            ff('-loop', '1', '-t', str(dur), '-i', str(d / f'o{i}.png'), '-vf', vf.replace('[0:v]', ''), *ENC, '-t', str(dur), str(o))
        elif s[0] == 'end':
            dur = s[1]; ff('-loop', '1', '-t', str(dur), '-i', str(d / f'o{i}.png'), '-vf', 'fps=30,fade=t=in:st=0:d=0.25', *ENC, '-t', str(dur), str(o))
        elif s[0] == 'cut':
            _, src, ss, dur = s; ff('-ss', str(ss), '-t', str(dur), '-i', str(src), '-vf', 'scale=1080:1920,fps=30', *ENC, str(o))
        segs.append(o)
    lst = d / 'l.txt'; lst.write_text(''.join(f"file '{p}'\n" for p in segs)); sil = d / 'v.mp4'
    ff('-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(sil))
    Tt = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(sil)], capture_output=True, text=True).stdout)
    out = OUT / f'{name}_reels-stories-9x16.mp4'
    ff('-i', str(sil), '-i', str(MK / f'{mus}.mp3'), '-map', '0:v', '-map', '1:a', '-t', f'{Tt:.2f}', '-af', f'volume=0.8,afade=t=in:d=0.3,afade=t=out:st={Tt-1.2:.2f}:d=1.2', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', str(out))
    ff('-ss', '1.2', '-i', str(out), '-frames:v', '1', '-q:v', '2', str(OUT / f'{name}_capa.jpg'))
    print('ok', name, round(Tt, 1), flush=True)
if __name__ == '__main__':
    for n in (sys.argv[1:] or list(V)): render(n)

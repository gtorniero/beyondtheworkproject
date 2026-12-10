"""RACKET DNA v21 (10/12): pedido do chat — títulos chamativos ("Não compre sua raquete antes de fazer este teste"), mais truques de edição
(tela dividida, texto com efeito palavra a palavra, contadores, flash), imagens 1080p quando o Mixkit tem. Sem voz; música Mixkit; telas reais do teste."""
import sys, asyncio, subprocess, base64, shutil
from pathlib import Path
H = Path(__file__).resolve().parent; W = H.parent; sys.path.insert(0, str(W / 'n1'))
_a = sys.argv; sys.argv = sys.argv[:1]
import kvx
sys.argv = _a
K = kvx.K; T = H / 'tmp'; OUT = H / 'out'; MK = W.parent / 'mk'; SCR = W / 'n1' / 'scr'; FPS = 30
HD = W / 'hd'; C2 = W / 'clips2' / 'tenis'; C1 = W / 'clips'
LOGO = W.parent / 'social/pipeline/assets/sportdna/racketdna-logo-fundo-escuro.svg'
LIME, INK = '#DDF247', '#0A0A0A'
def clip(i):
    for p in (HD / f'{i}.mp4', C1 / f'{i}.mp4', C2 / f'{i}.mp4'):
        if p.exists(): return p
def u(p, mime='image/jpeg'): return f'data:{mime};base64,' + base64.b64encode(Path(p).read_bytes()).decode()
def ff(*a): subprocess.run(['ffmpeg', '-y', '-v', 'error', *a], check=True)
ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an']
SHARP = 'unsharp=5:5:0.8'
# ---------- fundo (ffmpeg) ----------
def bg_full(c, ss, dur, o, z=0.05):
    n = int(dur * FPS)
    ff('-ss', str(ss), '-t', str(dur + 0.5), '-i', str(clip(c)), '-vf', f"fps={FPS},crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,{SHARP},zoompan=z='1+{z}*on/{n}':d=1:s=1080x1920:fps={FPS},eq=brightness=-0.07:saturation=1.1", *ENC, '-frames:v', str(n), str(o))
def bg_split(c1, s1, c2, s2, dur, o):
    f = f"[0:v]crop=ih*1080/950:ih,scale=1080:950:flags=lanczos,{SHARP},eq=brightness=-0.06[a];[1:v]crop=ih*1080/950:ih,scale=1080:950:flags=lanczos,{SHARP},eq=brightness=-0.06[b];[a]pad=1080:1920:0:0:color=0x0A0A0A[p];[p][b]overlay=0:970,fps={FPS}"
    n = int(round(dur * FPS))
    ff('-ss', str(s1), '-t', str(dur + 0.5), '-i', str(clip(c1)), '-ss', str(s2), '-t', str(dur + 0.5), '-i', str(clip(c2)), '-filter_complex', f, *ENC, '-frames:v', str(n), str(o))
def bg_dark(dur, o):
    ff('-f', 'lavfi', '-i', f'color=c=0x0A0A0A:s=1080x1920:d={dur + 1}:r={FPS}', *ENC, '-frames:v', str(int(round(dur * FPS))), str(o))
def bg_cut(src, ss, dur, o):
    ff('-ss', str(ss), '-t', str(dur + 0.5), '-i', str(src), '-vf', f'scale=1080:1920,fps={FPS}', *ENC, '-frames:v', str(int(round(dur * FPS))), str(o))
# ---------- camada de texto (HTML quadro a quadro) ----------
CSS = K.FONTS + """*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:transparent;font-family:'DM Sans',sans-serif}
.sc{position:absolute;inset:0;display:none}.a{position:absolute}
.t{font-family:Archivo,sans-serif;font-weight:800;letter-spacing:-.025em;line-height:1.08;color:#fff}
.w{display:inline-block;background:#0A0A0A;color:#fff;padding:2px 18px 10px;margin:0 -4px 12px 0;transform-origin:50% 80%}
.w.l{background:#DDF247;color:#0A0A0A}
.m{font-family:'JetBrains Mono',monospace;font-weight:700;letter-spacing:.08em}
.chip{display:inline-block;margin:10px 8px;font-family:'JetBrains Mono',monospace;font-weight:700;font-size:62px;padding:14px 34px;border-radius:999px;background:#0A0A0A;color:#fff;border:4px solid #DDF247}
.flash{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none}
.div{position:absolute;left:0;right:0;top:950px;height:20px;background:#DDF247}
.cnt{font-family:Syne,sans-serif;font-weight:800;line-height:.9;color:#DDF247;text-shadow:0 10px 40px rgba(0,0,0,.6)}
.btn{position:absolute;left:100px;right:100px;height:170px;border-radius:999px;background:#DDF247;color:#0A0A0A;display:flex;align-items:center;justify-content:center;font-family:Archivo,sans-serif;font-weight:800;font-size:58px}
.ph{position:absolute;border-radius:60px;background:#111;padding:16px;box-shadow:0 40px 100px rgba(0,0,0,.6)}.ph img{width:100%;height:100%;object-fit:cover;object-position:top;border-radius:46px}"""
def words(lines, d0=0.1, st=0.07):
    """lines: [(texto, lime?)] → palavras que entram com pop, uma a uma."""
    out = []; k = 0
    for txt, lime in lines:
        out.append(''.join(f'<span class="w{" l" if lime else ""}" data-fx="pop" data-in="{d0 + st * (k + i):.2f}">{w}</span> ' for i, w in enumerate(txt.split())))
        k += len(txt.split())
    return '<br>'.join(out)
def hook(lines, top=300, fs=118, d0=0.1, shake=True):
    return f'<div class="a t" data-fx="{"shake" if shake else ""}" style="left:60px;right:60px;top:{top}px;font-size:{fs}px">{words(lines, d0)}</div>'
def phone(img, top=620, w=620, d=0.15):
    h = min(int(w * 1919 / 1080), 1920 - top - 80)
    return f'<div class="ph" data-fx="up" data-in="{d}" style="left:{(1080 - w) // 2 - 16}px;top:{top}px;width:{w + 32}px;height:{h + 32}px"><img src="{u(SCR / img)}"></div>'
def counter(n, label, x, y, fs=230, d=0.2, suf=''):
    return f'<div class="a" style="left:{x}px;top:{y}px"><div class="cnt" data-fx="count" data-n="{n}" data-in="{d}" data-suf="{suf}" style="font-size:{fs}px">0</div><div class="t" style="font-size:44px;margin-top:6px" data-fx="fade" data-in="{d + .2}"><span class="w">{label}</span></div></div>'
def chips(items, top, d0=0.2):
    return f'<div class="a" style="left:40px;right:40px;top:{top}px;text-align:center">' + ''.join(f'<span class="chip" data-fx="pop" data-in="{d0 + .18 * i:.2f}">{x}</span>' for i, x in enumerate(items)) + '</div>'
def endcard(l1, l2, cta, chip):
    return (f'<div class="a" style="inset:0;background:{INK}"></div><div class="a" style="width:900px;height:900px;border-radius:50%;filter:blur(160px);background:#0E4D64;opacity:.85;left:-300px;top:-250px"></div>'
            f'<div class="a" style="left:0;right:0;top:260px;display:flex;justify-content:center" data-fx="fade" data-in="0"><img src="{u(LOGO, "image/svg+xml")}" style="height:80px"></div>'
            f'<div class="a t" style="left:60px;right:60px;top:480px;font-size:104px;text-align:center">{words([(l1, 0), (l2, 1)], 0.05, 0.06)}</div>'
            f'<div class="btn" data-fx="pulse" data-in="0.7" style="top:1080px">{cta} →</div>'
            f'<div class="a m" data-fx="fade" data-in="0.9" style="left:0;right:0;top:1300px;text-align:center;font-size:40px;color:{LIME}">{chip}</div>'
            f'<div class="a m" data-fx="fade" data-in="1.0" style="left:0;right:0;top:1380px;text-align:center;font-size:36px;color:#9aa">SPORTDNA.COM.BR/RACKET</div>')
JS = r"""
const E=t=>t<=0?0:t>=1?1:1-Math.pow(1-t,3),B=t=>{t=Math.min(Math.max(t,0),1);const c=1.9;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};
window.seek=function(t){document.querySelectorAll('.sc').forEach(s=>{const a=+s.dataset.a,b=+s.dataset.b,on=t>=a&&t<b;s.style.display=on?'block':'none';if(!on)return;const u=t-a;
 const fl=s.querySelector('.flash');if(fl)fl.style.opacity=Math.max(0,.75-u*6);
 s.querySelectorAll('[data-fx]').forEach(e=>{const fx=e.dataset.fx,d=+(e.dataset.in||0),p=(u-d);
  if(fx==='pop'){const q=p/0.28;e.style.opacity=q<0?0:1;e.style.transform=`scale(${q<0?0.3:0.3+0.7*B(q)}) rotate(${q<0?-6:(1-E(q))*-6}deg)`;}
  if(fx==='fade'){e.style.opacity=E(p/0.3);e.style.transform=`translateY(${(1-E(p/0.3))*30}px)`;}
  if(fx==='up'){e.style.transform=`translateY(${(1-E(p/0.55))*1300}px) rotate(${(1-E(p/0.55))*8}deg)`;}
  if(fx==='shake'){const k=Math.max(0,0.45-u)/0.45;e.style.transform=`translate(${Math.sin(u*90)*14*k}px,${Math.cos(u*70)*8*k}px)`;}
  if(fx==='pulse'){const q=E(p/0.35);e.style.opacity=q;e.style.transform=`scale(${(0.6+0.4*B(p/0.35))*(1+0.04*Math.sin(Math.max(0,p-0.4)*8))})`;}
  if(fx==='count'){const n=+e.dataset.n,q=E(p/1.0);e.style.opacity=p<0?0:1;const v=n*q;e.textContent=(Number.isInteger(n)?Math.round(v).toLocaleString('pt-BR'):v.toFixed(1).replace('.',','))+(e.dataset.suf||'');}
  if(fx==='wipe'){e.style.clipPath=`inset(0 ${100-100*E(p/0.4)}% 0 0)`;}
 });});};"""
async def frames(html, n, d):
    shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)
    async with K.async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.set_content(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{html}<script>{JS}</script>'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        for i in range(n):
            await pg.evaluate(f'seek({i / FPS})'); await pg.screenshot(path=str(d / f'{i:04d}.png'), omit_background=True)
        await b.close()
def render(name, spec):
    mus, scenes = spec; d = T / name; d.mkdir(parents=True, exist_ok=True); segs = []; html = ''; t = 0.0
    for i, (bg, dur, ov) in enumerate(scenes):
        o = d / f'b{i}.mp4'
        if bg[0] == 'full': bg_full(bg[1], bg[2], dur, o)
        elif bg[0] == 'split': bg_split(bg[1], bg[2], bg[3], bg[4], dur, o); ov = '<div class="div" data-fx="wipe" data-in="0"></div>' + ov
        elif bg[0] == 'dark': bg_dark(dur, o); ov = '<div class="a" style="width:900px;height:900px;border-radius:50%;filter:blur(160px);background:#0E4D64;opacity:.7;right:-300px;bottom:-200px"></div>' + ov
        elif bg[0] == 'cut': bg_cut(bg[1], bg[2], dur, o)
        segs.append(o); html += f'<div class="sc" data-a="{t:.3f}" data-b="{t + dur:.3f}">{ov}<div class="flash"></div></div>'; t += dur
    (d / 'l.txt').write_text(''.join(f"file '{p}'\n" for p in segs)); ff('-f', 'concat', '-safe', '0', '-i', str(d / 'l.txt'), '-c', 'copy', str(d / 'bg.mp4'))
    n = int(round(t * FPS)); asyncio.run(frames(html, n, d / 'fr'))
    out = OUT / f'{name}_reels-stories-9x16.mp4'
    ff('-i', str(d / 'bg.mp4'), '-framerate', str(FPS), '-i', str(d / 'fr' / '%04d.png'), '-i', str(MK / f'{mus}.mp3'),
       '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]', '-map', '[v]', '-map', '2:a', '-t', f'{t:.2f}',
       '-af', f'volume=0.8,afade=t=in:d=0.3,afade=t=out:st={t - 1.2:.2f}:d=1.2', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', str(out))
    ff('-ss', '2.2', '-i', str(out), '-frames:v', '1', '-q:v', '2', str(OUT / f'{name}_capa.jpg'))
    shutil.rmtree(d / 'fr', ignore_errors=True); print('ok', name, round(t, 1), flush=True)
RK09 = W.parent / 'social/ads/aprovados/sportdna/ADC-RK-09-v5/ADC-RK-09-v5_reels-stories-9x16_sem-audio.mp4'
NAO = [('Não compre', 0), ('sua raquete', 0), ('antes de fazer', 0), ('este teste.', 1)]
V = {
 'ADC-RK-20-A': ('830', [
   (('full', 869, 2.0), 3.0, hook(NAO, top=320, fs=128)),
   (('split', 880, 3.0, 13999, 1.0), 3.0, '<div class="a t" style="left:60px;right:60px;top:780px;font-size:84px;text-align:center">' + words([('Peso. Cabeça.', 0), ('Corda. Tensão.', 1)], 0.1, 0.09) + '</div>'),
   (('dark',), 3.2, hook([('As 3 raquetes', 0), ('do seu jogo.', 1)], top=150, fs=96, shake=False) + phone('racket_res.jpg', top=470) + counter(94, 'DNA Score', 610, 1420, fs=190, d=0.6, suf='%')),
   (('dark',), 2.8, endcard('Antes de comprar,', 'faça o teste.', 'Fazer o teste de 3 min', 'PRÉVIA GRÁTIS · SEM CADASTRO'))]),
 'ADC-RK-20-B': ('830', [
   (('full', 23946, 1.0), 3.0, hook([('Cotovelo doendo?', 1)], top=260, fs=130) + hook([('Não compre outra', 0), ('raquete antes', 0), ('deste teste.', 1)], top=560, fs=104, d0=0.9, shake=False)),
   (('split', 869, 8.0, 13999, 4.0), 3.0, '<div class="a t" style="left:60px;right:60px;top:790px;font-size:80px;text-align:center">' + words([('Peso e rigidez', 0), ('cobram no braço.', 1)], 0.1, 0.09) + '</div>'),
   (('dark',), 3.2, hook([('O teste pergunta', 0), ('onde dói.', 1)], top=150, fs=100, shake=False) + phone('racket_q2.jpg', top=470)),
   (('dark',), 2.8, endcard('Ache a raquete', 'do seu braço.', 'Ver a minha raquete', 'PRÉVIA GRÁTIS · 3 MIN'))]),
 'ADC-RK-20-C': ('830', [
   (('full', 23639, 0.5), 3.0, hook([('Não compre raquete', 0), ('sem este teste', 0), ('de 3 minutos.', 1)], top=320, fs=118)),
   (('split', 14057, 1.0, 880, 6.0), 3.2, counter(183, 'raquetes medidas', 70, 180, fs=250, d=0.1) + counter(670, 'avaliações de testadores', 70, 1150, fs=250, d=0.5)),
   (('dark',), 3.0, hook([('E sai o seu', 0), ('DNA de jogo.', 1)], top=150, fs=100, shake=False) + phone('racket_card.jpg', top=470)),
   (('dark',), 2.8, endcard('Faça o teste', 'agora.', 'Começar o teste grátis', 'RESULTADO NA HORA'))]),
 'ADC-RK-14-v2': ('859', [
   (('full', 45495, 0.0), 3.0, hook([('Não troque de', 0), ('raquete antes', 0), ('deste teste grátis.', 1)], top=320, fs=112)),
   (('dark',), 3.3, hook([('Onde ela acerta.', 0), ('O que pesa contra.', 1)], top=150, fs=92, shake=False) + phone('racket_free_pesa.jpg', top=470)),
   (('split', 869, 12.0, 879, 2.0), 2.9, counter(6.9, 'conforto no braço (0 a 10)', 70, 300, fs=260, d=0.1) + '<div class="a t" style="left:60px;right:60px;top:1200px;font-size:84px">' + words([('A nota da', 0), ('sua raquete.', 1)], 0.6) + '</div>'),
   (('dark',), 2.8, endcard('Avalie a sua', 'raquete grátis.', 'Avaliar grátis', 'GRÁTIS · 3 MIN · SEM CADASTRO'))]),
 'ADC-RK-09-v6': ('830', [(('cut', RK09, 0), 9.2, ''), (('dark',), 2.8, endcard('Não compre sua raquete', 'antes deste teste.', 'Ver a minha prévia grátis', 'GRÁTIS · 3 MIN'))]),
 'ADC-RK-09-v7': ('830', [(('cut', RK09, 0), 9.2, ''), (('dark',), 2.8, endcard('Não compre sua raquete', 'antes deste teste.', 'Ver o meu relatório', 'PRÉVIA GRÁTIS ANTES DE PAGAR'))]),
}
if __name__ == '__main__':
    for n in (sys.argv[1:] or list(V)): render(n, V[n])

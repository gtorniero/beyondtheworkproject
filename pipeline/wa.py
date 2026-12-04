"""3 vídeos de 15 s para ENVIAR NO WHATSAPP (pedido do Gui, 04/12): RETROSPECTIVA é a palavra desde o 1º segundo.
Cards REAIS exportados do app em tela cheia (sem celular com moldura), letreiro animado, reações em emoji (sem depoimento, sem chat privado),
leitura sem som, música de banco (Mixkit), sem voz. Master 1080x1920 H.264 + versão leve para WhatsApp.
Uso: python3 wa.py [WA-GRUPO WA-CASAL WA-ANO]"""
import asyncio, base64, io, subprocess, sys, shutil
from pathlib import Path
from PIL import Image
L = Path(__file__).resolve().parent; W = L.parent; sys.path.insert(0, str(W / 'n1')); _a = sys.argv; sys.argv = sys.argv[:1]
import kvx
sys.argv = _a
K = kvx.K; P = W / 'rz' / 'out'; OUT = L / 'out' / 'wa'; OUT.mkdir(parents=True, exist_ok=True); MK = W.parent / 'mk'
FPS = 30; T = 15.0
G = dict(bg='#1A0B2E', ink='#FFFFFF', acc='#FFC23C', acc2='#FF4F8B', acc3='#A98BFF', sub='#E9DDF7', logo='rz-logo-g.svg')       # grupo: tokens oficiais
C = dict(bg='#FFF3EC', ink='#5E0B2B', acc='#CC1D59', acc2='#FF4F8B', acc3='#FFD6E2', sub='#87445C', logo='rz-logo-c.svg')       # casal: creme/rosa/cereja/vinho
def uri(p):
    im = Image.open(p).convert('RGB'); b = io.BytesIO(); im.save(b, 'JPEG', quality=92); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
def logo(th, h=56): return K.svg(W / 'n1' / th['logo'], h=h)
# cena: (t0, t1, tipo, dados)
def V_GRUPO():
    return dict(th=G, music='1063', ms=2.0, scenes=[
        (0.0, 2.6, 'title', dict(pre='A', word='RETROSPECTIVA', post='do seu grupo.', th=G)),
        (2.6, 4.7, 'card', dict(img=P / 'grupo-resumo.png', tag='RETROSPECTIVA 2026', th=G)),
        (4.7, 6.8, 'card', dict(img=P / 'grupo-trofeus.png', tag='QUEM LEVOU O QUÊ', th=G)),
        (6.8, 8.9, 'card', dict(img=P / 'grupo-ranking.png', tag='CONTRA O BRASIL', th=G)),
        (8.9, 11.0, 'card', dict(img=P / 'grupo-procura-se.png', tag='E O GRUPO REAGE', th=G, react='😂🔥👻😂💀🔥😂')),
        (11.0, 12.6, 'card', dict(img=P / 'grupo-radio.png', tag='AS MAIS FALADAS', th=G)),
        (12.6, 15.0, 'cta', dict(th=G, small='O primeiro grupo é grátis.')),
    ])
def V_CASAL():
    return dict(th=C, music='644', ms=0.0, scenes=[
        (0.0, 2.6, 'title', dict(pre='A', word='RETROSPECTIVA', post='de vocês dois.', th=C)),
        (2.6, 4.9, 'card', dict(img=P / 'casal-recibo.png', tag='O RECIBO DO AMOR', th=C)),
        (4.9, 7.1, 'card', dict(img=P / 'casal-placar.png', tag='O PLACAR DE VOCÊS', th=C)),
        (7.1, 9.2, 'card', dict(img=P / 'casal-nos-dois.png', tag='UM CONTRA O OUTRO', th=C, react='😳💌😂😍😂💌')),
        (9.2, 11.2, 'card', dict(img=P / 'casal-boletim.png', tag='O BOLETIM DO CASAL', th=C)),
        (11.2, 12.6, 'card', dict(img=P / 'casal-mapa-astral.png', tag='RETROSPECTIVA DE CASAL', th=C)),
        (12.6, 15.0, 'cta', dict(th=C, small='Retrospectiva de casal do WhatsApp.')),
    ])
def V_ANO():
    return dict(th=G, music='801', ms=0.0, scenes=[
        (0.0, 1.5, 'title2', dict(l1='SEU ANO', l2='FICOU NAS', l3='CONVERSAS.', th=G)),
        (1.5, 3.2, 'title', dict(pre='Sua', word='RETROSPECTIVA', post='do WhatsApp.', th=G)),
        (3.2, 5.2, 'card', dict(img=P / 'grupo-resumo.png', tag='DO SEU GRUPO', th=G)),
        (5.2, 7.2, 'card', dict(img=P / 'casal-recibo.png', tag='DE VOCÊS DOIS', th=C)),
        (7.2, 9.2, 'card', dict(img=P / 'grupo-trofeus.png', tag='QUEM LEVOU O QUÊ', th=G, react='😂🔥🏆😂👀')),
        (9.2, 11.0, 'card', dict(img=P / 'casal-placar.png', tag='O PLACAR DO CASAL', th=C)),
        (11.0, 12.6, 'card', dict(img=P / 'grupo-ranking.png', tag='CONTRA O BRASIL', th=G)),
        (12.6, 15.0, 'cta', dict(th=G, small='O primeiro grupo é grátis.')),
    ])
VIDS = {'WA-GRUPO': V_GRUPO, 'WA-CASAL': V_CASAL, 'WA-ANO': V_ANO}

def html(v):
    imgs = {}; parts = []
    for i, (t0, t1, k, d) in enumerate(v['scenes']):
        th = d['th']
        if k == 'card':
            src = imgs.setdefault(str(d['img']), uri(d['img']))
            r = ''.join(f'<span class="em" data-i="{j}">{e}</span>' for j, e in enumerate(d.get('react', '')))
            parts.append(f'<div class="sc" data-t0="{t0}" data-t1="{t1}" data-k="card" style="background:{th["bg"]}">'
                         f'<img class="cd" src="{src}"><div class="tag" style="background:{th["acc"]};color:{th["bg"] if th is G else "#fff"}">{d["tag"]}</div>'
                         f'<div class="rx">{r}</div></div>')
        elif k == 'title':
            letters = ''.join(f'<span class="ch" data-i="{j}">{c}</span>' for j, c in enumerate(d['word']))
            parts.append(f'<div class="sc" data-t0="{t0}" data-t1="{t1}" data-k="title" style="background:{th["bg"]};color:{th["ink"]}">'
                         f'<div class="sh s1" style="background:{th["acc2"]}"></div><div class="sh s2" style="background:{th["acc3"]}"></div>'
                         f'<div class="lg">{logo(th)}</div><div class="pre">{d["pre"]}</div><div class="word" style="color:{th["acc"]}">{letters}</div>'
                         f'<div class="post">{d["post"]}</div></div>')
        elif k == 'title2':
            parts.append(f'<div class="sc" data-t0="{t0}" data-t1="{t1}" data-k="title2" style="background:{th["acc"]};color:{th["bg"]}">'
                         f'<div class="lg">{logo(C, 56)}</div>' + ''.join(f'<div class="big l{j}">{x}</div>' for j, x in enumerate((d['l1'], d['l2'], d['l3']))) + '</div>')
        elif k == 'cta':
            parts.append(f'<div class="sc" data-t0="{t0}" data-t1="{t1}" data-k="cta" style="background:{th["bg"]};color:{th["ink"]}">'
                         f'<div class="sh s1" style="background:{th["acc2"]}"></div><div class="sh s3" style="background:{th["acc3"]}"></div>'
                         f'<div class="lg">{logo(th)}</div><div class="cta1">Faça a <span style="color:{th["acc"]}">sua.</span></div>'
                         f'<div class="btn" style="background:{th["acc"]};color:{th["bg"] if th is G else "#fff"}">retrozap.com.br</div><div class="small" style="color:{th["sub"]}">{d["small"]}</div></div>')
    css = K.FONTS + """*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#000}
.sc{position:absolute;inset:0;overflow:hidden;display:none}
.cd{position:absolute;left:86px;top:270px;width:908px;height:1614px;object-fit:cover;border-radius:44px;transform-origin:50% 40%;box-shadow:0 0 0 4px rgba(255,255,255,.16),0 40px 120px rgba(0,0,0,.35)}
.tag{position:absolute;left:50%;top:110px;transform:translateX(-50%);padding:18px 38px;border-radius:999px;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:46px;letter-spacing:.04em;white-space:nowrap;box-shadow:0 20px 60px rgba(0,0,0,.35)}
.rx{position:absolute;inset:0;pointer-events:none}.em{position:absolute;font-size:150px;filter:drop-shadow(0 12px 24px rgba(0,0,0,.35))}
.lg{position:absolute;left:70px;top:80px}
.pre,.post{position:absolute;left:70px;right:70px;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;letter-spacing:-.03em}
.pre{top:560px;font-size:120px}.post{top:1080px;font-size:116px;line-height:1.02}
.word{position:absolute;left:0;right:0;top:760px;text-align:center;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:150px;letter-spacing:-.05em;white-space:nowrap}
.ch{display:inline-block}
.sh{position:absolute;border-radius:50%}.s1{width:900px;height:900px;right:-420px;top:-360px;opacity:.9}.s2{width:700px;height:700px;left:-360px;bottom:-300px;opacity:.85}.s3{width:760px;height:760px;left:-380px;bottom:-320px;opacity:.85}
.big{position:absolute;left:70px;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:166px;letter-spacing:-.05em;line-height:1}
.l0{top:560px}.l1{top:770px}.l2{top:980px}
.cta1{position:absolute;left:0;right:0;top:640px;text-align:center;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:180px;letter-spacing:-.05em}
.btn{position:absolute;left:130px;right:130px;top:1000px;height:170px;border-radius:44px;display:flex;align-items:center;justify-content:center;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:76px}
.small{position:absolute;left:60px;right:60px;top:1230px;text-align:center;font-size:54px;font-weight:700;font-family:'DM Sans',sans-serif}"""
    js = """
const E=t=>t<0?0:t>1?1:1-Math.pow(1-t,3), B=t=>{t=Math.min(Math.max(t,0),1);const c=1.70158;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};
window.setT=function(t){document.querySelectorAll('.sc').forEach(s=>{const a=+s.dataset.t0,b=+s.dataset.t1,k=s.dataset.k;const on=t>=a&&t<b;s.style.display=on?'block':'none';if(!on)return;const u=t-a,d=b-a;
 if(k==='card'){const im=s.querySelector('.cd');const z=1.0+0.06*(u/d);const inS=E(u/0.28);im.style.transform=`translateY(${(1-inS)*260}px) scale(${z*(0.94+0.06*inS)})`;s.style.opacity=1;
   const tg=s.querySelector('.tag');tg.style.transform=`translateX(-50%) scale(${B(u/0.35)})`;
   s.querySelectorAll('.em').forEach(e=>{const i=+e.dataset.i,st=0.25+i*0.18,p=(u-st)/1.4;if(p<0){e.style.opacity=0;return}e.style.opacity=p>0.85?(1-p)*6:1;
     const x=120+((i*263)%820),y=1700-p*1100;e.style.left=x+'px';e.style.top=y+'px';e.style.transform=`scale(${B(p*3)}) rotate(${(i%2?1:-1)*p*20}deg)`;});}
 if(k==='title'){s.querySelectorAll('.ch').forEach(c=>{const i=+c.dataset.i,p=(u-0.15-i*0.045)/0.35;c.style.opacity=p<0?0:1;c.style.transform=`translateY(${(1-B(p))*160}px) scale(${0.6+0.4*B(p)})`;});
   s.querySelector('.pre').style.opacity=E(u/0.25);s.querySelector('.post').style.opacity=E((u-0.9)/0.3);s.querySelector('.post').style.transform=`translateY(${(1-E((u-0.9)/0.3))*60}px)`;
   const w=s.querySelector('.word');w.style.transform=`scale(${1+0.04*Math.sin(u*3)})`;
   s.querySelector('.s1').style.transform=`scale(${0.5+0.5*E(u/0.6)}) rotate(${u*20}deg)`;const s2=s.querySelector('.s2');if(s2)s2.style.transform=`scale(${0.4+0.6*E((u-0.2)/0.6)})`;}
 if(k==='title2'){s.querySelectorAll('.big').forEach((e,i)=>{const p=(u-i*0.22)/0.3;e.style.opacity=p<0?0:1;e.style.transform=`translateX(${(1-E(p))*-700}px)`;});}
 if(k==='cta'){s.querySelector('.cta1').style.transform=`scale(${B(u/0.4)})`;s.querySelector('.btn').style.transform=`translateY(${(1-E((u-0.3)/0.35))*300}px)`;s.querySelector('.btn').style.opacity=E((u-0.3)/0.2);
   s.querySelector('.small').style.opacity=E((u-0.7)/0.3);s.querySelector('.s1').style.transform=`scale(${0.6+0.4*E(u/0.5)})`;s.querySelector('.s3').style.transform=`scale(${0.6+0.4*E(u/0.5)})`;}
});}
"""
    return f'<!doctype html><meta charset="utf-8"><style>{css}</style>{"".join(parts)}<script>{js}</script>'

async def render(name, v):
    fr = L / 'tmp' / 'wa' / name; shutil.rmtree(fr, ignore_errors=True); fr.mkdir(parents=True)
    async with K.async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.set_content(html(v)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
        for i in range(int(T * FPS)):
            await pg.evaluate(f'setT({i / FPS})'); await pg.screenshot(path=str(fr / f'{i:04d}.jpg'), type='jpeg', quality=93)
        await b.close()
    master = OUT / f'{name}-master-1080x1920.mp4'; light = OUT / f'{name}-whatsapp.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', str(FPS), '-i', str(fr / '%04d.jpg'), '-ss', str(v['ms']), '-i', str(MK / f"{v['music']}.mp3"), '-map', '0:v', '-map', '1:a', '-t', str(T),
                    '-af', f'volume=0.8,afade=t=in:d=0.2,afade=t=out:st={T - 1.0}:d=1.0', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(master)], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(master), '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-preset', 'slow', '-crf', '27', '-maxrate', '1600k', '-bufsize', '3200k',
                    '-pix_fmt', 'yuv420p', '-profile:v', 'main', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', str(light)], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '1.9', '-i', str(master), '-frames:v', '1', '-q:v', '2', str(OUT / f'{name}-capa.jpg')], check=True)
    print('ok', name, master.stat().st_size // 1024, 'KB master', light.stat().st_size // 1024, 'KB whatsapp')

if __name__ == '__main__':
    for n in (sys.argv[1:] or list(VIDS)):
        asyncio.run(render(n, VIDS[n]()))

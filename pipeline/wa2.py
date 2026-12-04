"""WA-GRUPO e WA-CASAL v2 (pedido do Gui, 04/12): look & feel do vídeo do próprio app (retrozap-video-grupo-v2): fundos chapados com ondas e sunburst,
figurinhas oficiais (iconeSVG do app) flutuando, contador subindo, palpite interativo "Quem você acha que levou?" com toque e revelação, card real inclinado,
blocos "Mais de 2026", fechamento "E o seu grupo?". RETROSPECTIVA desde o 1º segundo + CTA já na abertura. 15 s, 1080x1920, leitura sem som, música Mixkit, sem voz.
Dados = demonstração do próprio app (Turma do Churras; Dani & Cris). Uso: python3 wa2.py [WA-GRUPO WA-CASAL]"""
import asyncio, base64, io, json, subprocess, sys, shutil
from pathlib import Path
from PIL import Image
H = Path(__file__).resolve().parent; W = H.parent; sys.path.insert(0, str(W / 'n1')); _a = sys.argv; sys.argv = sys.argv[:1]
import kvx
sys.argv = _a
K = kvx.K; P = W / 'rz' / 'out'; OUT = H / 'out'; OUT.mkdir(exist_ok=True); MK = W.parent / 'mk'; FPS = 30; T = 15.0
IC = json.loads((H / 'ic' / 'icons.json').read_text())
def ic(k, casal=False):
    key = ('c|' if casal else 'g|') + k
    if key not in IC: key = ('g|' if casal else 'c|') + k
    return 'data:image/svg+xml;base64,' + base64.b64encode(IC[key].encode()).decode()
def uri(p):
    im = Image.open(p).convert('RGB'); b = io.BytesIO(); im.save(b, 'JPEG', quality=92); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
def logo(c): return K.svg(W / 'n1' / ('rz-logo-c.svg' if c else 'rz-logo-g.svg'), h=50)
# paletas oficiais (index.html :root e .casal)
G = dict(noite='#1A0B2E', manga='#FFC23C', chic='#FF4F8B', uva='#A98BFF', pisc='#2EC4F1', goi='#FF7A59', ink='#1A0B2E', paper='#FFF4E0', c=False)
C = dict(noite='#5E0B2B', manga='#CC1D59', chic='#FF4F8B', uva='#FFD6E2', pisc='#FFB59A', goi='#FFC9D6', ink='#5E0B2B', paper='#FFF3EC', c=True)

def V(name):
    """Roteiro = o da v1 (aprovado como roteiro pelo Gui); só o look & feel muda (vídeo do app)."""
    g, c_ = G, C
    def card(a, b, img, kick, bg, ray, st, casal=False, react=''):
        return ('card', a, b, dict(bg=bg, ray=ray, img=P / img, kicker=kick, stickers=st, casal=casal, react=react))
    if name == 'WA-GRUPO':
        return G, '1063', 2.0, [
          ('intro', 0.0, 2.6, dict(bg=g['manga'], fg=g['ink'], kicker='SEU WHATSAPP EM 2026', pre='A', sub='do seu grupo', stamp='1º GRUPO GRÁTIS', cta='Comece grátis · retrozap.com.br', icons=['💬', '📚', '😂', '👻', '🔥', '🤬'])),
          card(2.6, 4.7, 'grupo-resumo.png', 'RETROSPECTIVA 2026', g['chic'], '#FF77A6', ['💬', '🎧', '📸']),
          card(4.7, 6.8, 'grupo-trofeus.png', 'QUEM LEVOU O QUÊ', g['pisc'], '#5FD3F5', ['😂', '👻', '🤬']),
          card(6.8, 8.9, 'grupo-ranking.png', 'CONTRA O BRASIL', g['goi'], '#FF9A80', ['📈', '🔥', '⚡']),
          card(8.9, 11.0, 'grupo-procura-se.png', 'E O GRUPO REAGE', g['uva'], '#B9A2FF', ['👻', '🔎', '👀'], react='😂👻🔥😂💀😂'),
          card(11.0, 12.6, 'grupo-radio.png', 'AS MAIS FALADAS', g['manga'], '#FFD36E', ['🤙', '🎙️', '💬']),
          ('outro', 12.6, 15.0, dict(q='Faça sua retrospectiva grátis.', big='Comece grátis.', tag='retrozap.com.br', small='O primeiro grupo é grátis.', icons=['💬', '😂', '👻', '📰', '🔥', '🤬'])),
        ]
    if name == 'WA-CASAL':
        return C, '644', 0.0, [
          ('intro', 0.0, 2.6, dict(bg=c_['paper'], fg=c_['ink'], kicker='O WHATSAPP DE VOCÊS EM 2026', pre='A', sub='de vocês dois', stamp='GRÁTIS PRA VOCÊS DOIS', cta='Comece grátis · retrozap.com.br', icons=['💘', '💌', '☀️', '🥰', '💞', '🗣️'])),
          card(2.6, 4.9, 'casal-recibo.png', 'O RECIBO DO AMOR', c_['chic'], '#FF77A6', ['💌', '💘', '🍕'], True),
          card(4.9, 7.1, 'casal-placar.png', 'O PLACAR DE VOCÊS', c_['uva'], '#FFC3D3', ['💞', '🗣️', '👀'], True),
          card(7.1, 9.2, 'casal-nos-dois.png', 'UM CONTRA O OUTRO', c_['pisc'], '#FFC9B5', ['🥰', '💌', '☀️'], True, react='😳💌😂😍😂💌'),
          card(9.2, 11.2, 'casal-boletim.png', 'O BOLETIM DO CASAL', c_['goi'], '#FFDCE5', ['🌙', '💘', '👀'], True),
          card(11.2, 12.6, 'casal-trofeus.png', 'GRÁTIS: OS TROFÉUS DE VOCÊS', c_['chic'], '#FF77A6', ['🏆', '💞', '💌'], True),
          ('outro', 12.6, 15.0, dict(q='A retrospectiva de vocês dois.', big='Comece grátis.', tag='retrozap.com.br', small='A retrospectiva do casal é gratuita.', icons=['💘', '💌', '☀️', '🥰', '💞', '🗣️'])),
        ]
    return G, '801', 0.0, [
      ('title2', 0.0, 1.5, dict(l1='SEU ANO', l2='FICOU NAS', l3='CONVERSAS.')),
      ('intro', 1.5, 3.2, dict(bg=g['manga'], fg=g['ink'], kicker='GRUPOS E CASAIS', pre='Sua', sub='do WhatsApp', stamp='GRUPO OU CASAL: GRÁTIS', cta='Comece grátis · retrozap.com.br', icons=['💬', '😂', '👻', '🔥', '🤬', '📚'])),
      card(3.2, 5.2, 'grupo-resumo.png', 'DO SEU GRUPO', g['chic'], '#FF77A6', ['💬', '🎧', '📸']),
      card(5.2, 7.2, 'casal-recibo.png', 'DE VOCÊS DOIS', c_['uva'], '#FFC3D3', ['💌', '💘', '🍕'], True),
      card(7.2, 9.2, 'grupo-trofeus.png', 'QUEM LEVOU O QUÊ', g['pisc'], '#5FD3F5', ['😂', '👻', '🤬'], react='😂🔥🏆😂👀'),
      card(9.2, 11.0, 'casal-trofeus.png', 'OS TROFÉUS DO CASAL', c_['chic'], '#FF77A6', ['💞', '💘', '🥰'], True),
      card(11.0, 12.6, 'grupo-ranking.png', 'CONTRA O BRASIL', g['goi'], '#FF9A80', ['📈', '🔥', '⚡']),
      ('outro', 12.6, 15.0, dict(q='Faça sua retrospectiva grátis.', big='Comece grátis.', tag='retrozap.com.br', small='Do grupo ou de vocês dois.', icons=['💬', '💘', '😂', '💌', '👻', '🥰'])),
    ]

def html(name):
    th, _, _, sc = V(name); c = th['c']; B = []; imgcache = {}
    TI = "font-family:'Bricolage Grotesque',sans-serif;font-weight:800;letter-spacing:-.03em"
    shadow = lambda col: f'text-shadow:0 8px 0 {col}'
    for i, (k, a, b, d) in enumerate(sc):
        o = f'<div class="sc" data-k="{k}" data-a="{a}" data-b="{b}"'
        if k == 'intro':
            ics = ''.join(f'<img class="fi" data-i="{j}" src="{ic(e, c)}">' for j, e in enumerate(d['icons']))
            word = ''.join(f'<span class="ch" data-i="{j}">{x}</span>' for j, x in enumerate('RETROSPECTIVA'))
            B.append(o + f' style="background:{d["bg"]};color:{d["fg"]}"><div class="rip"></div>{ics}<div class="lg" style="filter:{'none' if c else 'brightness(0)'}">{logo(c)}</div>'
                     f'<div class="kick" style="top:500px">{d["kicker"]}</div>'
                     f'<div class="pre" style="{TI}">{d["pre"]}</div><div class="word" style="{TI};color:{th["chic"] if not c else th["manga"]};{shadow(th["noite"])}">{word}</div>'
                     f'<div class="subc" style="background:{th["noite"]};color:{th["paper"] if not c else th["paper"]}">{d["sub"]}</div>'
                     f'<div class="stamp" style="background:{th["chic"]};color:#fff">{d["stamp"]}</div>'
                     f'<div class="cta" style="background:{th["noite"]};color:{th["manga"] if not c else th["paper"]}">👉 {d["cta"]}</div><div class="tap"></div></div>')
        elif k == 'title2':
            B.append(o + f' style="background:{G["chic"]};color:{G["noite"]}"><div class="rip"></div><div class="lg" style="filter:brightness(0)">{logo(False)}</div>' + ''.join(f'<div class="big l{j}" style="{TI}">{x}</div>' for j, x in enumerate((d['l1'], d['l2'], d['l3']))) + '</div>')
        elif k == 'counter':
            bars = ''
            if d['bars']:
                mx = max(v for v, _ in d['bars'])
                bars = '<div class="bars">' + ''.join(f'<div class="bar" data-i="{j}"><b>{v}</b><i style="height:{int(240 * v / mx)}px;background:{th["manga"] if j == len(d["bars"]) - 1 else th["uva"]}"></i><span>{y}</span></div>' for j, (v, y) in enumerate(d['bars'])) + '</div>'
            stripes = ''.join(f'<div class="stripe" data-i="{j}" style="top:{120 + j * 150}px;left:{(j * 173) % 500 - 200}px;width:{300 + (j * 97) % 360}px;background:{th["uva"] if not c else th["chic"]}"></div>' for j in range(12))
            B.append(o + f' style="background:{th["noite"]};color:#fff">{stripes}<div class="lg">{logo(c)}</div><div class="kick" style="top:470px;color:#fff">{d["kicker"]}</div>'
                     f'<div class="num" data-n="{d["n"]}" style="{TI};color:{th["manga"] if not c else th["paper"]};{shadow(th["chic"])}">0</div>'
                     f'<div class="lab" style="{TI}">{d["label"]}</div><div class="sub2">{d["sub"]}</div>'
                     f'<div class="chip" style="border-color:{th["manga"] if not c else th["chic"]};color:{th["manga"] if not c else th["paper"]}"><b>{d["chip"]}</b><small>{d["chip2"]}</small></div>{bars}</div>')
        elif k == 'guess':
            opts = ''.join(f'<div class="opt" data-i="{j}" style="border-color:{th["noite"]};color:{th["noite"]}">{x}</div>' for j, x in enumerate(d['opts']))
            B.append(o + f' data-pick="{d["pick"]}" style="background:{d["bg"]};color:{th["noite"]}"><div class="rays" style="--r:{d["ray"]}"></div><div class="ghost" style="{TI}">{d["num"]}</div><div class="lg">{logo(c)}</div>'
                     f'<div class="kick" style="top:230px">{d["kicker"]}</div><img class="gi" src="{ic(d["icon"], c)}"><div class="gt" style="{TI}">{d["title"]}</div>'
                     f'<div class="q" style="{TI}">Quem você acha que levou?</div><div class="opts">{opts}</div>'
                     f'<div class="win" style="{TI};background:{th["noite"]};color:{th["manga"] if not c else th["paper"]}">{d["opts"][d["pick"]]}</div><div class="stat">{d["stat"]}</div>'
                     + ''.join(f'<div class="cf" data-i="{j}" style="background:{[th["manga"], th["chic"], th["noite"], "#fff"][j % 4]}"></div>' for j in range(26)) + '<div class="tap"></div></div>')
        elif k == 'card':
            src = imgcache.setdefault(str(d['img']), uri(d['img']))
            cc = d.get('casal', c); st = ''.join(f'<img class="st" data-i="{j}" src="{ic(e, cc)}">' for j, e in enumerate(d['stickers']))
            rx = ''.join(f'<span class="em" data-i="{j}">{e}</span>' for j, e in enumerate(d['react']))
            kt = C if cc else G; B.append(o + f' style="background:{d["bg"]}"><div class="rays" style="--r:{d["ray"]}"></div><div class="lg">{logo(cc)}</div><div class="kick2" style="background:{kt["noite"]};color:{kt["paper"]}">{d["kicker"]}</div>'
                     f'<img class="pc" src="{src}">{st}<div class="rx">{rx}</div></div>')
        elif k == 'tiles':
            t = ''.join(f'<div class="tile" data-i="{j}" style="background:{col}"><img src="{ic(e, c)}"><div><b class="tn" data-n="{n}" style="{TI}">0</b><span>{lab}</span></div></div>' for j, (e, n, lab, col) in enumerate(d['tiles']))
            B.append(o + f' style="background:{th["noite"]};color:#fff"><div class="rip dark"></div><div class="lg">{logo(c)}</div><div class="tt" style="{TI};{shadow(th["chic"])}">{d["title"]}</div>{t}</div>')
        elif k == 'duel':
            r = ''.join(f'<div class="drow" data-i="{j}"><img src="{ic(e, c)}"><div class="dl">{lab}</div><b class="tn" data-n="{x}" style="{TI}">0</b><span class="vs">×</span><b class="tn" data-n="{y}" style="{TI}">0</b></div>' for j, (e, lab, x, y) in enumerate(d['rows']))
            B.append(o + f' style="background:{th["noite"]};color:{th["paper"]}"><div class="rip dark"></div><div class="lg">{logo(c)}</div><div class="tt" style="{TI};{shadow(th["chic"])}">{d["title"]}</div>'
                     f'<div class="dh"><span>Dani</span><span>Cris</span></div>{r}</div>')
        elif k == 'outro':
            ics = ''.join(f'<img class="fi" data-i="{j}" src="{ic(e, c)}">' for j, e in enumerate(d['icons']))
            B.append(o + f' style="background:{th["noite"]};color:#fff"><div class="rip dark"></div>{ics}<div class="lg">{logo(c)}</div><img class="trof" src="{ic("🏆", c)}">'
                     f'<div class="oq" style="{TI}">{d["q"]}</div><div class="ob" style="{TI};color:{th["manga"] if not c else th["paper"]};{shadow(th["chic"])}">{d["big"]}</div>'
                     f'<div class="otag" style="{TI};background:{th["manga"] if not c else th["chic"]};color:{th["noite"] if not c else "#fff"}">{d["tag"]}</div><div class="osm">{d["small"]}</div></div>')
    css = K.FONTS + """*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:#000;font-family:'DM Sans',sans-serif}
.sc{position:absolute;inset:0;overflow:hidden;display:none}.lg{position:absolute;left:0;right:0;top:70px;display:flex;justify-content:center;z-index:5}
.rip{position:absolute;inset:-200px;background:repeating-radial-gradient(circle at 50% 46%,rgba(0,0,0,0) 0 120px,rgba(0,0,0,.07) 120px 128px)}.rip.dark{background:repeating-radial-gradient(circle at 50% 46%,rgba(255,255,255,0) 0 120px,rgba(255,255,255,.07) 120px 128px)}
.fi{position:absolute;width:190px;height:190px;filter:drop-shadow(0 16px 30px rgba(0,0,0,.25))}
.kick{position:absolute;left:0;right:0;text-align:center;font-family:'JetBrains Mono',monospace;font-weight:700;font-size:36px;letter-spacing:.14em}
.pre{position:absolute;left:0;right:0;top:600px;text-align:center;font-size:90px}.big{position:absolute;left:70px;font-size:166px;line-height:1;letter-spacing:-.05em}.l0{top:600px}.l1{top:790px}.l2{top:980px}
.word{position:absolute;left:0;right:0;top:710px;text-align:center;font-size:128px;white-space:nowrap}.ch{display:inline-block}
.subc{position:absolute;left:50%;top:930px;transform:translateX(-50%);padding:16px 40px;border-radius:22px;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:64px;white-space:nowrap}
.stamp{position:absolute;right:90px;top:300px;padding:16px 28px;border-radius:18px;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:42px;transform:rotate(8deg);box-shadow:0 14px 30px rgba(0,0,0,.25)}
.cta{position:absolute;left:110px;right:110px;top:1500px;height:150px;border-radius:999px;display:flex;align-items:center;justify-content:center;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:52px;box-shadow:0 18px 40px rgba(0,0,0,.3)}
.tap{position:absolute;width:150px;height:150px;border-radius:50%;border:10px solid #fff;opacity:0;pointer-events:none}
.stripe{position:absolute;height:84px;border-radius:42px;opacity:.28}
.num{position:absolute;left:0;right:0;top:560px;text-align:center;font-size:330px;line-height:1}.lab{position:absolute;left:0;right:0;top:900px;text-align:center;font-size:96px}
.sub2{position:absolute;left:0;right:0;top:1020px;text-align:center;font-size:40px;font-weight:700;opacity:.85}
.chip{position:absolute;left:50%;top:1120px;transform:translateX(-50%);border:6px solid;border-radius:30px;padding:18px 44px;text-align:center;white-space:nowrap}.chip b{display:block;font-family:'Bricolage Grotesque',sans-serif;font-size:58px}.chip small{font-size:30px;font-weight:700}
.bars{position:absolute;left:0;right:0;top:1380px;display:flex;justify-content:center;gap:40px;align-items:flex-end;height:360px}.bar{width:180px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end}.bar b{font-size:34px}.bar i{display:block;width:180px;border-radius:20px 20px 6px 6px;transform-origin:bottom}.bar span{font-size:30px;opacity:.8;margin-top:8px}
.rays{position:absolute;left:50%;top:44%;width:3200px;height:3200px;margin:-1600px 0 0 -1600px;background:repeating-conic-gradient(var(--r) 0 10deg,transparent 10deg 20deg)}
.ghost{position:absolute;right:-30px;bottom:60px;font-size:820px;line-height:1;opacity:.14}
.gi{position:absolute;left:50%;top:330px;width:300px;height:300px;margin-left:-150px;filter:drop-shadow(0 20px 40px rgba(0,0,0,.25))}
.gt{position:absolute;left:40px;right:40px;top:670px;text-align:center;font-size:92px;line-height:.98}
.q{position:absolute;left:0;right:0;top:900px;text-align:center;font-size:62px}
.opts{position:absolute;left:80px;right:80px;top:1010px;display:flex;gap:30px;justify-content:center}.opt{flex:1;height:150px;border:7px solid;border-radius:36px;background:rgba(255,255,255,.75);display:flex;align-items:center;justify-content:center;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:60px}
.win{position:absolute;left:50%;top:1250px;transform:translateX(-50%);padding:18px 60px;border-radius:30px;font-size:110px;white-space:nowrap}.stat{position:absolute;left:0;right:0;top:1470px;text-align:center;font-size:52px;font-weight:800}
.cf{position:absolute;width:26px;height:44px;border-radius:6px}
.kick2{position:absolute;left:50%;top:200px;transform:translateX(-50%) rotate(-3deg);padding:16px 40px;border-radius:20px;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:56px;white-space:nowrap;z-index:4}
.pc{position:absolute;left:150px;top:360px;width:780px;height:1387px;object-fit:cover;border-radius:28px;box-shadow:0 40px 100px rgba(0,0,0,.35);transform-origin:50% 50%}
.st{position:absolute;width:170px;height:170px;filter:drop-shadow(0 14px 26px rgba(0,0,0,.3));z-index:3}.rx{position:absolute;inset:0;z-index:4}.em{position:absolute;font-size:140px;filter:drop-shadow(0 10px 20px rgba(0,0,0,.3))}
.tt{position:absolute;left:0;right:0;top:300px;text-align:center;font-size:120px}
.tile{position:absolute;left:90px;right:90px;height:300px;border-radius:44px;display:flex;align-items:center;gap:40px;padding:0 50px;color:#1A0B2E}.tile img{width:190px;height:190px}.tile b{display:block;font-size:150px;line-height:.9}.tile span{font-size:54px;font-weight:800}
.dh{position:absolute;left:360px;right:80px;top:500px;display:flex;justify-content:space-around;font-family:'Bricolage Grotesque',sans-serif;font-weight:800;font-size:60px}
.drow{position:absolute;left:60px;right:60px;height:300px;border-radius:44px;background:rgba(255,255,255,.1);display:flex;align-items:center;gap:20px;padding:0 36px}.drow img{width:150px;height:150px}.dl{width:200px;font-size:34px;font-weight:800;line-height:1.1}.drow b{flex:1;text-align:center;font-size:96px}.vs{font-size:60px;opacity:.6}
.trof{position:absolute;left:50%;top:470px;width:280px;height:280px;margin-left:-140px}
.oq{position:absolute;left:40px;right:40px;top:800px;text-align:center;font-size:66px}.ob{position:absolute;left:0;right:0;top:920px;text-align:center;font-size:160px}
.otag{position:absolute;left:50%;top:1200px;transform:translateX(-50%) rotate(-3deg);padding:22px 56px;border-radius:24px;font-size:84px;white-space:nowrap}.osm{position:absolute;left:0;right:0;top:1400px;text-align:center;font-size:50px;font-weight:800}"""
    js = r"""
const E=t=>t<=0?0:t>=1?1:1-Math.pow(1-t,3),EI=t=>t<=0?0:t>=1?1:t*t*(3-2*t),B=t=>{t=Math.min(Math.max(t,0),1);const c=1.70158;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)};
const fmt=n=>Math.round(n).toLocaleString('pt-BR');
const FI=[[140,300],[800,260],[90,1180],[830,1120],[170,1720],[760,1700]];
const FO=[[110,250],[820,280],[60,1560],[860,1600],[230,1750],[740,1760]];
function floaters(s,u,P){P=P||FI;s.querySelectorAll('.fi').forEach(e=>{const i=+e.dataset.i,[x,y]=P[i%6],p=E((u-0.05*i)/0.6);const dx=(x<540?-1:1)*(1-p)*500;
  e.style.left=(x+dx)+'px';e.style.top=(y+Math.sin(u*2.2+i)*18)+'px';e.style.transform=`rotate(${Math.sin(u*1.5+i)*10}deg) scale(${0.6+0.4*p})`;e.style.opacity=p;});}
function tap(s,x,y,t0,u){const e=s.querySelector('.tap');if(!e)return;const p=(u-t0)/0.5;if(p<0||p>1){e.style.opacity=0;return}e.style.left=(x-75)+'px';e.style.top=(y-75)+'px';e.style.opacity=1-p;e.style.transform=`scale(${0.4+1.2*p})`;}
window.seek=function(t){document.querySelectorAll('.sc').forEach(s=>{const a=+s.dataset.a,b=+s.dataset.b,k=s.dataset.k,on=t>=a&&t<b;s.style.display=on?'block':'none';if(!on)return;const u=t-a,d=b-a;
 const outp=EI((u-(d-0.22))/0.22); s.style.transform=`translateX(${-outp*140}px)`; s.style.filter='none';
 const rip=s.querySelector('.rip');if(rip)rip.style.transform=`scale(${1+0.25*((u*0.4)%1)})`;
 const rays=s.querySelector('.rays');if(rays)rays.style.transform=`rotate(${u*14}deg)`;
 if(k==='intro'){floaters(s,u);s.querySelectorAll('.ch').forEach(c=>{const i=+c.dataset.i,p=(u-0.15-i*0.04)/0.3;c.style.opacity=p<0?0:1;c.style.transform=`translateY(${(1-B(p))*170}px) rotate(${(1-E(p))*(i%2?12:-12)}deg)`;});
   s.querySelector('.kick').style.opacity=E(u/0.3);const pr=s.querySelector('.pre');if(pr)pr.style.opacity=E((u-0.05)/0.25);const sc=s.querySelector('.subc');sc.style.opacity=E((u-0.8)/0.25);sc.style.transform=`translateX(-50%) scale(${0.7+0.3*B((u-0.8)/0.35)})`;
   const st=s.querySelector('.stamp');st.style.transform=`rotate(8deg) scale(${B((u-1.1)/0.35)})`;
   const ct=s.querySelector('.cta');ct.style.transform=`translateY(${(1-E((u-1.3)/0.35))*700}px) scale(${1+0.03*Math.sin(u*9)*(u>1.8?1:0)})`;tap(s,700,1575,2.1,u);}
 if(k==='title2'){s.querySelectorAll('.big').forEach((e,i)=>{const p=(u-i*0.22)/0.3;e.style.opacity=p<0?0:1;e.style.transform=`translateX(${(1-E(p))*-700}px)`;});}
 if(k==='counter'){s.querySelectorAll('.stripe').forEach(e=>{const i=+e.dataset.i;e.style.transform=`translateX(${((u*(120+i*23)+i*90)%1400)-200}px)`;});
   const n=s.querySelector('.num');n.textContent=fmt(+n.dataset.n*E((u-0.15)/1.3));n.style.transform=`scale(${0.8+0.2*B(u/0.4)})`;
   s.querySelector('.lab').style.opacity=E((u-0.3)/0.3);s.querySelector('.sub2').style.opacity=E((u-0.5)/0.3);const ch=s.querySelector('.chip');ch.style.transform=`translateX(-50%) scale(${B((u-1.3)/0.35)})`;
   s.querySelectorAll('.bar').forEach(e=>{const i=+e.dataset.i,p=E((u-0.8-i*0.15)/0.5);e.querySelector('i').style.transform=`scaleY(${p})`;e.style.opacity=p>0?1:0;});}
 if(k==='guess'){const pk=+s.dataset.pick;s.querySelector('.gi').style.transform=`scale(${B(u/0.4)}) rotate(${Math.sin(u*3)*4}deg)`;s.querySelector('.gt').style.opacity=E((u-0.2)/0.3);
   s.querySelector('.q').style.opacity=E((u-0.5)/0.3);const ops=s.querySelectorAll('.opt');ops.forEach(e=>{const i=+e.dataset.i,p=B((u-0.7-i*0.1)/0.3);e.style.transform=`scale(${p})`;
     const chosen=i===pk&&u>1.75;e.style.background=chosen?'#fff':'rgba(255,255,255,.75)';e.style.boxShadow=chosen?'0 0 0 10px rgba(255,255,255,.6)':'none';e.style.opacity=u>2.05&&!chosen?0.35:1;});
   const o=ops[pk].getBoundingClientRect();tap(s,o.left+o.width/2,o.top+o.height/2,1.6,u);
   const w=s.querySelector('.win');w.style.transform=`translateX(-50%) scale(${B((u-2.05)/0.35)})`;s.querySelector('.stat').style.opacity=E((u-2.35)/0.3);
   s.querySelector('.ghost').style.transform=`translateY(${(1-E(u/0.8))*200}px)`;
   s.querySelectorAll('.cf').forEach(e=>{const i=+e.dataset.i,p=(u-2.05)/1.2;if(p<0){e.style.opacity=0;return}const ang=(i/26)*Math.PI*2,r=200+((i*53)%300);
     e.style.opacity=1-Math.max(0,p-0.6)*2.5;e.style.left=(540+Math.cos(ang)*r*E(p*1.5))+'px';e.style.top=(1310+Math.sin(ang)*r*E(p*1.5)+p*p*500)+'px';e.style.transform=`rotate(${i*40+p*500}deg)`;});}
 if(k==='card'){const pc=s.querySelector('.pc'),p=E(u/0.45);pc.style.transform=`translateY(${(1-p)*900}px) rotate(${-10+8*p}deg) scale(${1+0.03*u/d})`;
   s.querySelector('.kick2').style.transform=`translateX(-50%) rotate(-3deg) scale(${B((u-0.3)/0.3)})`;
   const SP=[[60,420],[860,760],[90,1560]];s.querySelectorAll('.st').forEach(e=>{const i=+e.dataset.i,[x,y]=SP[i],q=B((u-0.5-i*0.12)/0.3);e.style.left=x+'px';e.style.top=(y+Math.sin(u*3+i)*14)+'px';e.style.transform=`scale(${q}) rotate(${(i%2?10:-10)}deg)`;});
   s.querySelectorAll('.em').forEach(e=>{const i=+e.dataset.i,p=(u-0.7-i*0.14)/1.2;if(p<0){e.style.opacity=0;return}e.style.opacity=p>0.8?(1-p)*5:1;e.style.left=(150+((i*251)%720))+'px';e.style.top=(1750-p*1000)+'px';e.style.transform=`scale(${B(p*3)})`;});}
 if(k==='tiles'){s.querySelector('.tt').style.transform=`scale(${B(u/0.35)})`;s.querySelectorAll('.tile').forEach(e=>{const i=+e.dataset.i,p=E((u-0.2-i*0.18)/0.4);e.style.top=(520+i*350)+'px';e.style.transform=`translateX(${(1-p)*(i%2?1:-1)*1200}px) rotate(${(i%2?1.5:-1.5)}deg)`;
   const n=e.querySelector('.tn');n.textContent=fmt(+n.dataset.n*E((u-0.3-i*0.18)/0.8));});}
 if(k==='duel'){s.querySelector('.tt').style.transform=`scale(${B(u/0.35)})`;s.querySelector('.dh').style.opacity=E((u-0.2)/0.3);s.querySelectorAll('.drow').forEach(e=>{const i=+e.dataset.i,p=E((u-0.25-i*0.18)/0.4);e.style.top=(600+i*340)+'px';e.style.transform=`translateX(${(1-p)*(i%2?1:-1)*1200}px)`;
   e.querySelectorAll('.tn').forEach(n=>{n.textContent=fmt(+n.dataset.n*E((u-0.35-i*0.18)/0.8));});});}
 if(k==='outro'){floaters(s,u,FO);s.querySelector('.trof').style.transform=`scale(${B(u/0.4)}) rotate(${Math.sin(u*3)*5}deg)`;s.querySelector('.oq').style.opacity=E((u-0.2)/0.3);
   s.querySelector('.ob').style.transform=`scale(${B((u-0.4)/0.35)})`;s.querySelector('.otag').style.transform=`translateX(-50%) rotate(-3deg) scale(${B((u-0.7)/0.35)})`;s.querySelector('.osm').style.opacity=E((u-1.0)/0.3);
   s.style.transform='none';}
});};
"""
    return f'<!doctype html><meta charset="utf-8"><style>{css}</style>{"".join(B)}<script>{js}</script>'

async def frames(name, ts=None):
    fr = H / 'tmp' / name; shutil.rmtree(fr, ignore_errors=True); fr.mkdir(parents=True)
    async with K.async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.set_content(html(name)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
        for i, t in enumerate(ts if ts is not None else [i / FPS for i in range(int(T * FPS))]):
            await pg.evaluate(f'seek({t})'); await pg.screenshot(path=str(fr / f'{i:04d}.jpg'), type='jpeg', quality=93)
        await b.close()
    return fr

def render(name):
    th, mus, ms, _ = V(name); fr = asyncio.run(frames(name))
    master = OUT / f'{name}-master-1080x1920.mp4'; light = OUT / f'{name}-whatsapp.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', str(FPS), '-i', str(fr / '%04d.jpg'), '-ss', str(ms), '-i', str(MK / f'{mus}.mp3'), '-map', '0:v', '-map', '1:a', '-t', str(T),
                    '-af', f'volume=0.8,afade=t=in:d=0.2,afade=t=out:st={T - 1.0}:d=1.0', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(master)], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(master), '-vf', 'scale=720:1280:flags=lanczos', '-c:v', 'libx264', '-preset', 'slow', '-crf', '27', '-maxrate', '1600k', '-bufsize', '3200k',
                    '-pix_fmt', 'yuv420p', '-profile:v', 'main', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', str(light)], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', '1.6', '-i', str(master), '-frames:v', '1', '-q:v', '2', str(OUT / f'{name}-capa.jpg')], check=True)
    print('ok', name, master.stat().st_size // 1024, 'KB /', light.stat().st_size // 1024, 'KB', flush=True)

def test(name, ts):
    fr = asyncio.run(frames(name, ts)); ims = [Image.open(fr / f'{i:04d}.jpg').resize((270, 480)) for i in range(len(ts))]
    S = Image.new('RGB', (270 * len(ims), 480)); [S.paste(im, (i * 270, 0)) for i, im in enumerate(ims)]; S.save(OUT / f'{name}-test.jpg')

if __name__ == '__main__':
    if sys.argv[1:2] == ['test']:
        test('WA-GRUPO', [1.9, 14.4]); test('WA-CASAL', [1.9, 14.4]); test('WA-ANO', [2.9, 14.4])
    else:
        for n in (sys.argv[1:] or ['WA-GRUPO', 'WA-CASAL', 'WA-ANO']): render(n)

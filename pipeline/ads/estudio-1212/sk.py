"""SPORT DNA · lote agressivo 11/12: variações dos estáticos que convertem (RK-02-v2 lima com números, RK-14/SF-13 escuro com tela),
CTAs mais diretos. Saída 4:5 (1080x1350) e 9:16 (1080x1920). Telas reais do teste; foto de banco Mixkit (sem rosto)."""
import sys, asyncio, base64
from pathlib import Path
H = Path(__file__).resolve().parent; W = H.parent; sys.path.insert(0, str(W / 'n1'))
_a = sys.argv; sys.argv = sys.argv[:1]
import kvx
sys.argv = _a
K = kvx.K; SCR = W / 'n1' / 'scr'; FR = H / 'fr'; OUT = H / 'out'; OUT.mkdir(exist_ok=True)
AS = W.parent / 'social/pipeline/assets/sportdna'
def u(p, mime='image/jpeg'): return f'data:{mime};base64,' + base64.b64encode(Path(p).read_bytes()).decode()
def svg(n): return u(AS / n, 'image/svg+xml')
LIME, INK, SKY = '#DDF247', '#0A0A0A', '#5BC8F5'
CSS = K.FONTS + """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;overflow:hidden;font-family:'DM Sans',sans-serif}
.pg{position:relative;width:1080px;overflow:hidden;padding:64px 70px}
.top{display:flex;justify-content:space-between;align-items:center}
.kick{white-space:nowrap;font-family:'JetBrains Mono',monospace;font-weight:700;font-size:30px;letter-spacing:.12em}
.logo{height:64px}.logobox{background:#0A0A0A;border-radius:14px;padding:12px 18px;display:flex}
.h{font-family:Archivo,sans-serif;font-weight:800;letter-spacing:-.035em;line-height:.98}
.sub{font-size:34px;line-height:1.3;font-weight:500}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.tile{background:#fff;border-radius:22px;padding:26px 26px 22px;color:#0A0A0A}
.n{white-space:nowrap;font-family:Syne,sans-serif;font-weight:800;font-size:96px;line-height:.95;letter-spacing:-.02em}
.l{font-size:28px;margin-top:8px;line-height:1.2}
.btn{display:inline-flex;align-items:center;gap:18px;border-radius:20px;padding:28px 40px;font-family:Archivo,sans-serif;font-weight:800;font-size:44px}
.foot{font-family:'JetBrains Mono',monospace;font-weight:700;font-size:28px;letter-spacing:.04em}
.big{font-family:Syne,sans-serif;font-weight:800;line-height:.9;letter-spacing:-.02em}
.phone{position:absolute;z-index:0;border-radius:54px;background:#111;padding:16px;box-shadow:0 40px 90px rgba(0,0,0,.6);border:3px solid #333}
.phone img{display:block;width:100%;border-radius:40px}
.chip{display:inline-block;font-family:'JetBrains Mono',monospace;font-weight:700;font-size:30px;padding:12px 22px;border-radius:999px;margin:0 10px 12px 0}
.stamp{display:inline-block;transform:rotate(-4deg);font-family:Archivo,sans-serif;font-weight:800;font-size:34px;padding:10px 20px;border-radius:10px}
"""
ARROW = '→'

def lime(a, H_):
    """Estilo RK-02-v2 (melhor CPA): fundo lima, título gigante, 4 números, botão preto."""
    fs = a.get('fs', 104) * (1 if H_ == 1350 else 1.22)
    tiles = ''.join(f'<div class="tile"><div class="n" style="font-size:{t[2] if len(t) > 2 else 96}px">{t[0]}</div><div class="l">{t[1]}</div></div>' for t in a['tiles'])
    gap = 40 if H_ == 1350 else 110
    if H_ == 1920: tiles = tiles.replace('class="tile"', 'class="tile" style="padding:34px 30px 30px"')
    return f'''<div class="pg" style="height:{H_}px;background:{LIME};color:{INK};display:flex;flex-direction:column">
<div class="top"><div class="kick">{a['kick']}</div><div class="logobox"><img class="logo" src="{svg('racketdna-logo-fundo-escuro.svg')}"></div></div>
{f'<div style="margin-top:{gap - 10}px"><span class="stamp" style="background:{INK};color:{LIME}">{a["stamp"]}</span></div>' if a.get('stamp') else ''}
<div class="h" style="font-size:{fs}px;margin-top:{gap - 10 if a.get('stamp') else gap}px">{a['h']}</div>
<div class="sub" style="margin-top:28px">{a['sub']}</div>
<div class="tiles" style="margin-top:{gap}px">{tiles}</div>
<div style="margin-top:auto;display:flex;align-items:center;gap:26px;flex-wrap:wrap"><div class="btn" style="background:{INK};color:#fff">{a['cta']} {ARROW}</div></div>
<div class="foot" style="margin-top:22px;opacity:.75">sportdna.com.br/racket · {a['foot']}</div></div>'''

def dark(a, H_):
    """Estilo RK-14 / SF-13: escuro, título branco + destaque, número gigante, tela real no celular."""
    acc = a.get('acc', LIME); logo = a.get('logo', 'racketdna-logo-fundo-escuro.svg'); site = a.get('site', 'sportdna.com.br/racket')
    bg = f"background:radial-gradient(circle at 20% 45%, {acc}33, transparent 55%), radial-gradient(circle at 90% 90%, #0b4a5c88, transparent 60%), {INK}"
    if a.get('photo'):
        bg = f"background:linear-gradient(180deg, rgba(10,10,10,.86) 0%, rgba(10,10,10,.35) 38%, rgba(10,10,10,.55) 62%, rgba(10,10,10,.95) 100%), url({u(FR / a['photo'])}) {a.get('pos', 'center')}/cover"
    tall = H_ == 1920
    ph = '' if not a.get('scr') else f'<div class="phone" style="right:{-30 if not tall else 40}px;top:{430 if not tall else 760}px;width:{430 if not tall else 470}px;transform:rotate(3deg)"><img src="{u(SCR / a["scr"])}"></div>'
    chips = ''.join(f'<span class="chip" style="background:{acc};color:{INK}">{c}</span>' for c in a.get('chips', []))
    big = f'<div class="big" style="font-size:{a.get("bfs", 150)}px;color:{acc};margin-top:{40 if not tall else 120}px">{a["big"]}</div><div class="sub" style="color:#fff;font-weight:700;max-width:{560 if a.get("scr") else 900}px;margin-top:10px">{a["bsub"]}</div>' if a.get('big') else ''
    return f'''<div class="pg" style="height:{H_}px;{bg};color:#fff;display:flex;flex-direction:column">
<div class="top"><img class="logo" style="height:58px" src="{svg(logo)}"><div class="kick" style="color:#bbb">{a['kick']}</div></div>
<div class="h" style="font-size:{a.get('fs', 108)}px;margin-top:{50 if not tall else 120}px">{a['h']}</div>
{f'<div style="margin-top:26px;max-width:{600 if a.get("scr") else 940}px">{chips}</div>' if chips else ''}
{big}
{f'<div class="sub" style="color:#ddd;max-width:{560 if a.get("scr") else 900}px;margin-top:26px">{a["sub"]}</div>' if a.get('sub') else ''}
{ph}
<div style="margin-top:auto"><div class="btn" style="background:{acc};color:{INK}">{a['cta']} {ARROW}</div></div>
<div class="foot" style="margin-top:22px;color:#fff">{site} <span style="font-family:'DM Sans';font-weight:500;color:#aaa;letter-spacing:0">· {a['foot']}</span></div></div>'''

ADS = [
 dict(id='ADC-RK-21', st=lime, kick='TESTE DE 3 MIN', h='Pare de jogar com a raquete errada.',
      sub='Em 3 minutos você descobre a raquete certa para o seu jogo e o seu braço. Prévia grátis antes de pagar.',
      tiles=[('183', 'raquetes com specs medidas'), ('379', 'casos de especialistas'), ('670', 'avaliações'), ('3 min', 'para saber a sua', 84)],
      cta='Descobrir a minha agora', foot='prévia grátis'),
 dict(id='ADC-RK-22', st=dark, photo='869_2.jpg', pos='38% center', kick='TESTE · 3 MIN', fs=112,
      h=f'Sua raquete está te fazendo <span style="color:{LIME}">perder pontos.</span>',
      chips=['Peso', 'Cabeça', 'Corda', 'Tensão'], sub='Um detalhe errado anula os outros. Descubra qual em 3 minutos.',
      cta='Fazer o teste agora', foot='prévia grátis antes de pagar'),
 dict(id='ADC-RK-23', st=dark, scr='racket_free_pesa.jpg', kick='GRÁTIS', fs=100,
      h=f'Cotovelo doendo? <span style="color:{LIME}">Pode ser a raquete.</span>',
      big='6,9<span style="font-size:.45em">/10</span>', bfs=170, bsub='é a nota de conforto no braço que o teste dá para a raquete que você já usa.',
      cta='Testar a minha raquete grátis', foot='avaliação grátis da sua raquete'),
 dict(id='ADC-RK-24', st=lime, kick='ANTES DE COMPRAR', stamp='LEIA ANTES DE PAGAR', fs=96,
      h='Não gaste mais de mil reais numa raquete sem este teste.',
      sub='Modelo, cabeça, grip, corda, espessura e tensão: uma escolha errada anula as outras certas.',
      tiles=[('279.990', 'combinações possíveis', 66), ('8.418', 'comparações por teste', 66), ('183', 'raquetes medidas', 66), ('Grátis', 'a prévia, antes de pagar', 66)],
      cta='Fazer o teste antes', foot='3 minutos'),
 dict(id='ADC-RK-25', st=dark, photo='880_6.jpg', pos='center', kick='3 MIN × 1 ANO', fs=118,
      h=f'3 minutos agora <span style="color:{LIME}">ou 1 ano com a raquete errada.</span>',
      sub='Responda o teste e veja quais raquetes combinam com o seu jogo e o seu braço.',
      cta='Começar agora', foot='prévia grátis antes de pagar'),
 dict(id='ADC-RK-26', st=lime, kick='TESTE DE 3 MIN', h='A raquete certa ou dinheiro jogado fora.',
      sub='Parece simples. Não é. Veja a prévia grátis antes de pagar.',
      tiles=[('183', 'raquetes com specs medidas'), ('379', 'casos de especialistas'), ('670', 'avaliações'), ('R$ 24,99', 'relatório completo, pagamento único', 64)],
      cta='Quero a minha raquete', foot='prévia grátis'),
 dict(id='ADC-SF-17', st=dark, acc=SKY, logo='surfdna-logo-fundo-escuro.svg', site='sportdna.com.br/surf', scr='surf_litros.jpg', kick='LITRAGEM', fs=108,
      h=f'Prancha errada <span style="color:{SKY}">= menos ondas.</span>',
      big='34,2<span style="font-size:.5em"> L</span>', bfs=150, bsub='para 70 kg no nível intermediário. E para você?',
      cta='Calcular meus litros agora', foot='prévia grátis · 3 minutos · sem cadastro'),
 dict(id='ADC-SF-18', st=dark, acc=SKY, logo='surfdna-logo-fundo-escuro.svg', site='sportdna.com.br/surf', scr='surf_res.jpg', kick='3 MIN', fs=104,
      h=f'Pare de remar <span style="color:{SKY}">e perder a onda.</span>',
      big='3<span style="font-size:.5em"> min</span>', bfs=200, bsub='para descobrir a prancha e os litros certos para você.',
      cta='Descobrir a minha prancha', foot='prévia grátis · sem cadastro'),
]

async def main(only=None):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        for a in ADS:
            if only and a['id'] not in only: continue
            for H_, suf in ((1350, 'feed-4x5'), (1920, 'stories-reels-9x16')):
                await pg.set_viewport_size({'width': 1080, 'height': H_})
                await pg.set_content(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>{a["st"](a, H_)}')
                await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
                await pg.screenshot(path=str(OUT / f"{a['id']}-v1_{suf}.png"))
            print('ok', a['id'])
        await b.close()
if __name__ == '__main__': asyncio.run(main(sys.argv[1:] or None))

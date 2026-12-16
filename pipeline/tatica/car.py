"""D-C24 · Tática em 30 segundos #T5: Cruzada ou paralela? (prova de conceito do S08, pedido do Gui via Growth 16/12)
Carrossel 4:5 (1080×1350), 7 quadros. Quadra em medidas oficiais (court.py); sem equipamento, sem pessoa, sem marca de terceiros.
Uso: python3 car.py  → out/D-C24-1..7.png + editável D-C24.html"""
import base64, asyncio
from pathlib import Path
from playwright.async_api import async_playwright
import court as C
H = Path(__file__).resolve().parent; S = H.parent / 'social'; OUT = H / 'out'; OUT.mkdir(exist_ok=True)
def b64(p, m): return f'data:{m};base64,' + base64.b64encode(Path(p).read_bytes()).decode()
def font(fam, f, w): return f"@font-face{{font-family:'{fam}';src:url({b64(S / 'pipeline/fonts' / f, 'font/woff2')}) format('woff2');font-weight:{w}}}"
FONTS = font('Archivo', 'Archivo-800.woff2', 800) + font('DM Sans', 'DMSans-var.woff2', '100 900') + font('JB', 'JBMono-var.woff2', '100 900') + font('Syne', 'Syne-800.woff2', 800)
A = S / 'pipeline/assets/sportdna'
LOGO_D = b64(A / 'racketdna-logo-fundo-escuro.svg', 'image/svg+xml'); LOGO_L = b64(A / 'racketdna-logo-fundo-claro.svg', 'image/svg+xml')
LIME, INK, RED, GREEN = C.LIME, C.INK, C.RED, C.GREEN
N = 7
CSS = FONTS + f'''*{{box-sizing:border-box;margin:0;padding:0}} body{{background:#222}}
.page{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{INK};color:#fff;font-family:'DM Sans';}}
.page+.page{{margin-top:40px}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.05) 2px,transparent 2px);background-size:60px 60px}}
.a{{position:absolute}} .t{{font-family:Archivo;font-weight:800;letter-spacing:-.025em;line-height:1}}
.m{{font-family:JB;font-weight:600;letter-spacing:.1em;text-transform:uppercase}}
.hl{{color:{LIME}}} .lime{{background:{LIME};color:{INK}}} .lime .hl{{color:{INK};text-decoration:underline;text-decoration-thickness:8px;text-underline-offset:10px}}
.body{{font-size:42px;line-height:1.32;color:#E8E8E4}} .body b{{color:#fff;font-weight:700}}
.tag{{display:inline-block;font-family:JB;font-weight:700;font-size:28px;letter-spacing:.08em;padding:10px 20px;border-radius:10px}}
.court{{left:60px;width:960px;border-radius:22px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.45)}}
'''

def head(i, light=False):
    c = INK if light else '#A3A3A0'
    return (f'<div class="a m" style="left:60px;top:58px;font-size:26px;color:{c}">TÁTICA EM 30 SEGUNDOS · RACKET DNA</div>'
            f'<div class="a m" style="right:60px;top:58px;font-size:26px;color:{c}">{i}/{N}</div>')
def foot(light=False): return f'<img class="a" src="{LOGO_L if light else LOGO_D}" style="left:60px;bottom:56px;height:46px">'
def page(inner, light=False): return f'<section class="page{" lime" if light else ""}">{"" if light else "<div class=grid></div>"}{inner}</section>'
def court(inner, top): return f'<div class="a court" style="top:{top}px">{C.svg(inner)}</div>'

you = lambda x=-1.1, y=2.4: C.player(x, y, 'VOCÊ', LIME)
adv = lambda x=25.0, y=5.5: C.player(x, y, 'ADV.', '#FFFFFF')
CROSS = [(-.4, 2.4), (21.8, 8.6)]; LINE = [(-.4, 2.4), (21.8, 2.4)]

def slides():
    s = []
    # 1 · capa
    s.append(page(head(1, True) + f'''
      <div class="a t" style="left:60px;top:150px;width:960px;font-size:150px">Cruzada ou paralela?</div>
      <div class="a" style="left:60px;top:470px;width:900px;font-size:44px;font-weight:700;line-height:1.25">Quando usar cada uma, num diagrama só.</div>
      {court(you() + adv() + C.arrow(CROSS, LIME) + C.label(8, 6.6, 'CRUZADA', LIME, .85) + C.arrow(LINE, '#FFFFFF', dashed=True) + C.label(8, 1.05, 'PARALELA', '#fff', .85), 610)}
      <div class="a" style="right:60px;bottom:62px;font-size:40px;font-weight:700">Arrasta →</div>''' + foot(True), True))
    # 2 · cruzada
    s.append(page(head(2) + f'''
      <div class="a tag" style="left:60px;top:150px;background:{LIME};color:{INK}">CRUZADA</div>
      <div class="a t" style="left:60px;top:230px;width:960px;font-size:92px">A cruzada é a <span class="hl">bola segura.</span></div>
      {court(you() + adv(24.6, 8.2) + C.arrow(CROSS, LIME) + C.label(7.2, 6.4, '25,2 m', LIME, 1.0), 470)}
      <div class="a body" style="left:60px;top:1000px;width:960px">Mais quadra pra bola cair: <b>de canto a canto são 25,2 m</b>, contra 23,8 m na paralela. Boa pra construir o ponto.</div>''' + foot()))
    # 3 · rede
    net = f'''<svg viewBox="0 0 960 470" width="960" height="470" style="display:block">
      <rect width="960" height="470" fill="{C.PET2}"/>
      <rect x="0" y="400" width="960" height="70" fill="{C.PET}"/><line x1="0" y1="400" x2="960" y2="400" stroke="#fff" stroke-width="3"/>
      <rect x="40" y="114" width="16" height="286" fill="#fff"/><rect x="904" y="114" width="16" height="286" fill="#fff"/>
      <path d="M56 130 Q480 208 904 130" fill="none" stroke="#fff" stroke-width="10"/>
      <path d="M56 130 Q480 208 904 130 L904 400 L56 400 Z" fill="url(#mesh)" opacity=".5"/>
      <defs><pattern id="mesh" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M0 0 L22 22 M22 0 L0 22" stroke="#fff" stroke-width="1.2"/></pattern></defs>
      <line x1="480" y1="169" x2="480" y2="400" stroke="{LIME}" stroke-width="5" stroke-dasharray="12 8"/>
      <text x="500" y="300" font-family="Syne" font-weight="800" font-size="74" fill="{LIME}">91 cm</text>
      <text x="500" y="345" font-family="JB" font-weight="700" font-size="24" fill="{LIME}" letter-spacing="2">NO CENTRO</text>
      <text x="80" y="95" font-family="Syne" font-weight="800" font-size="56" fill="#fff">107 cm</text>
      <text x="460" y="95" font-family="JB" font-weight="700" font-size="24" fill="#fff" letter-spacing="2">NOS POSTES</text></svg>'''
    s.append(page(head(3) + f'''
      <div class="a tag" style="left:60px;top:150px;background:{LIME};color:{INK}">CRUZADA</div>
      <div class="a t" style="left:60px;top:230px;width:960px;font-size:92px">E passa onde a rede é <span class="hl">mais baixa.</span></div>
      <div class="a court" style="top:470px">{net}</div>
      <div class="a body" style="left:60px;top:1000px;width:960px">A rede tem <b>91 cm no centro e 107 cm nos postes</b>. A bola cruzada passa pelo meio: mais margem pra não errar na rede.</div>''' + foot()))
    # 4 · paralela
    s.append(page(head(4) + f'''
      <div class="a tag" style="left:60px;top:150px;background:#fff;color:{INK}">PARALELA</div>
      <div class="a t" style="left:60px;top:230px;width:960px;font-size:92px">A paralela é a <span class="hl">bola surpresa.</span></div>
      {court(you() + adv(24.6, 8.2) + C.arrow(LINE, '#FFFFFF') + C.label(7.2, 1.15, '23,8 m', '#fff', 1.0), 470)}
      <div class="a body" style="left:60px;top:1000px;width:960px">É <b>mais curta</b> e passa pela parte <b>mais alta</b> da rede. Menos margem de erro, mas pega o adversário longe da bola.</div>''' + foot()))
    # 5 · quando usar
    s.append(page(head(5) + f'''
      <div class="a tag" style="left:60px;top:150px;background:{GREEN};color:{INK}">QUANDO USAR A PARALELA</div>
      <div class="a t" style="left:60px;top:230px;width:960px;font-size:84px">Com o adversário <span class="hl">fora da quadra.</span></div>
      {court(C.zone(15.5, 1.37, 8.27, 3.6, GREEN, 'QUADRA ABERTA', lsize=.75) + C.arrow([(-.4, 2.4), (21.8, 9.4)], '#FFFFFF', dashed=True, w=.14) + C.label(15.5, 8.2, '1 · CRUZADA', '#C9C9C4', .7)
              + C.arrow([(-.4, 2.4), (20.5, 2.4)], LIME) + C.label(4.5, 1.05, '2 · PARALELA', LIME, .7) + you(-1.1, 2.4) + adv(24.5, 10.2), 470)}
      <div class="a body" style="left:60px;top:1000px;width:960px">Primeiro a cruzada tira ele do lugar. <b>Abriu a quadra, aí a paralela finaliza</b>, de preferência com a bola confortável.</div>''' + foot()))
    # 6 · erro comum
    s.append(page(head(6) + f'''
      <div class="a tag" style="left:60px;top:150px;background:{RED};color:{INK}">ERRO COMUM</div>
      <div class="a t" style="left:60px;top:230px;width:960px;font-size:84px">Mudar a direção de uma <span style="color:{RED}">bola difícil.</span></div>
      {court(C.arrow([(24.2, 8.6), (.2, 2.6)], '#FFFFFF', dashed=True) + C.label(16.5, 8.9, 'BOLA RÁPIDA E FUNDA', '#fff', .7)
              + C.arrow([(-.4, 2.4), (11.5, 2.4)], RED, head=False) + C.xmark(11.5, 2.4) + C.label(5.2, 1.05, 'PARALELA', RED, .7) + you(-1.1, 2.4) + adv(25.0, 8.6), 470)}
      <div class="a body" style="left:60px;top:1000px;width:960px">Veio cruzada, rápida e funda? <b>Devolva cruzada.</b> Inverter a direção de uma bola assim é onde ela costuma parar na rede.</div>''' + foot()))
    # 7 · fecho
    s.append(page(head(7, True) + f'''
      <div class="a t" style="left:60px;top:150px;width:960px;font-size:116px">Na dúvida,<br>cruzada.<br>Na chance,<br>paralela.</div>
      <div class="a" style="left:60px;top:660px;width:960px;font-size:46px;font-weight:700;line-height:1.25">E você: qual é a sua bola de segurança? Conta nos comentários.</div>
      <div class="a m" style="left:60px;top:830px;font-size:30px">↓ Salve pra lembrar no próximo jogo</div>
      <div class="a" style="left:60px;right:60px;top:930px;border-top:3px solid {INK};padding-top:36px;font-size:40px;line-height:1.3">Seu estilo de jogo muda a raquete ideal. <b>Teste grátis em 3 minutos.</b></div>
      <div class="a m" style="left:60px;top:1120px;font-size:30px">SPORTDNA.COM.BR/RACKET</div>''' + foot(True), True))
    return s

async def main():
    html = f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>D-C24</title><meta name="viewport" content="width=1080"><style>{CSS}</style><body>{"".join(slides())}</body></html>'
    (OUT / 'D-C24.html').write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        await pg.set_content(html); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        for i, el in enumerate(await pg.query_selector_all('section.page'), 1):
            await el.screenshot(path=str(OUT / f'D-C24-{i}.png'))
        await b.close()
asyncio.run(main())

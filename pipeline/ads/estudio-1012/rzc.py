"""Retrozap CASAL · 8 ads estáticos (pedido 10/12): mostrar as imagens que o app gera e convidar a fazer a de vocês.
Público sugerido: mulheres 20–40. Varia fundo, layout e CTA. Formatos 4:5 (feed) e 9:16 (stories/reels)."""
import sys, asyncio, base64
from pathlib import Path
H = Path(__file__).resolve().parent; W = H.parent; sys.path.insert(0, str(W / 'wa2'))
_a = sys.argv; sys.argv = sys.argv[:1]
import wa2
sys.argv = _a
K = wa2.K; ic = wa2.ic; P = wa2.P; OUT = H / 'out'
def u(p): return 'data:image/png;base64,' + base64.b64encode(Path(p).read_bytes()).decode()
LOGO_C = K.svg(W / 'n1' / 'rz-logo-c.svg', h=50)
TI = "font-family:'Bricolage Grotesque',sans-serif;font-weight:800;letter-spacing:-.035em"
BG = {'creme': ('#FFF3EC', '#5E0B2B', '#E0245E', '#E0245E', '#fff'), 'rosa': ('#FFD6E2', '#5E0B2B', '#CC1D59', '#5E0B2B', '#fff'),
      'cereja': ('#E0245E', '#fff', '#FFD6E2', '#fff', '#CC1D59'), 'vinho': ('#4A0822', '#fff', '#FF8FB1', '#FFD6E2', '#4A0822')}
# (fundo, texto, destaque, botão bg, botão fg)
ADS = [
 ('ADC-RZ-40', 'cereja', 'rays', 'Quem ama mais? *O WhatsApp não mente.*', 'Um contra o outro, mensagem por mensagem.', ['casal-placar.png', 'casal-nos-dois.png'], 'Descubram quem ganha', ['💘', '👀', '💞']),
 ('ADC-RZ-41', 'creme', 'plain', 'O recibo do amor *que vocês precisam ver* 🧾', 'Quem paga o jantar? A conversa decide.', ['casal-recibo.png'], 'Façam o de vocês', ['🍕', '💌', '💘']),
 ('ADC-RZ-42', 'rosa', 'grid', 'Vocês passam de ano? *Descubram hoje.*', 'O boletim do casal, tirado da conversa de vocês.', ['casal-boletim.png'], 'Ver as notas de vocês', ['🌙', '💘', '👀']),
 ('ADC-RZ-43', 'vinho', 'stars', 'O mapa astral *que vocês precisam fazer* ✨', 'Sol em Tagarela, Lua em Áudio. E vocês?', ['casal-mapa-astral.png'], 'Descobrir o nosso', ['🌙', '☀️', '💞']),
 ('ADC-RZ-44', 'rosa', 'rays', '8 troféus. *Só vocês dois* na disputa.', 'Quem é o Tagarela? Quem pede desculpas?', ['casal-trofeus.png'], 'Começar a nossa', ['🏆', '🗣️', '🥰']),
 ('ADC-RZ-45', 'vinho', 'grid', 'A retrospectiva *que vocês precisam fazer* 👀', 'Manda isso pro seu amor.', ['casal-recibo.png', 'casal-placar.png', 'casal-boletim.png', 'casal-trofeus.png'], 'Fazer a nossa', ['💌', '💘', '😂']),
 ('ADC-RZ-46', 'cereja', 'grid', 'Vocês contra os *casais do Brasil*', 'Em que vocês ficam no Top?', ['casal-ranking.png'], 'Ver onde vocês ficam', ['💞', '🗣️', '❤️']),
 ('ADC-RZ-48', 'vinho', 'stars', 'Não terminem 2026 *sem fazer a de vocês*', 'A retrospectiva do WhatsApp do casal.', ['casal-trofeus.png', 'casal-recibo.png'], 'Fazer a nossa agora', ['💘', '🌙', '💌']),
 ('ADC-RZ-47', 'creme', 'rays', '17.690 mensagens *depois…*', 'A retrospectiva de vocês dois, troféu por troféu.', ['casal-resumo.png', 'casal-nos-dois.png'], 'Comecem grátis', ['💌', '☀️', '🥰']),
]
def hl(s, c): return s.replace('*', f'<span style="color:{c}">', 1).replace('*', '</span>', 1)
def page(ad, fmt):
    aid, bgk, deco, h, sub, imgs, cta, st = ad
    bg, fg, hi, bb, bf = BG[bgk]; Wd, Hd = (1080, 1350) if fmt == '45' else (1080, 1920)
    top = 120 if fmt == '45' else 260
    d = {'rays': f'<div style="position:absolute;left:50%;top:60%;width:3000px;height:3000px;margin:-1500px 0 0 -1500px;background:repeating-conic-gradient({"rgba(255,255,255,.10)" if bgk in ("cereja","vinho") else "rgba(224,36,94,.07)"} 0 10deg,transparent 10deg 20deg)"></div>',
         'grid': f'<div style="position:absolute;inset:0;background-image:linear-gradient({"rgba(255,255,255,.07)" if bgk in ("cereja","vinho") else "rgba(94,11,43,.06)"} 2px,transparent 2px),linear-gradient(90deg,{"rgba(255,255,255,.07)" if bgk in ("cereja","vinho") else "rgba(94,11,43,.06)"} 2px,transparent 2px);background-size:90px 90px"></div>',
         'stars': ''.join(f'<div style="position:absolute;left:{(i*137)%1080}px;top:{(i*263)%Hd}px;width:{4+i%3*3}px;height:{4+i%3*3}px;border-radius:50%;background:#FFD6E2;opacity:{.3+(i%4)*.15}"></div>' for i in range(60)) + '<div style="position:absolute;width:900px;height:900px;border-radius:50%;filter:blur(150px);background:#E0245E;opacity:.45;right:-350px;bottom:-250px"></div>',
         'plain': '<div style="position:absolute;width:800px;height:800px;border-radius:50%;filter:blur(140px);background:#FFD6E2;opacity:.9;left:-300px;top:-200px"></div>'}[deco]
    n = len(imgs); avail = (Hd - top - 330) - (300 if fmt == '45' else 420)
    ch = min(avail, 1000); cw = int(ch * 9 / 16)
    if n == 1: pos = [((Wd - cw) // 2, 0, -3, cw, ch)]
    elif n == 2:
        cw2 = int(cw * .92); ch2 = int(ch * .92); pos = [(Wd // 2 - cw2 - 10, 30, -6, cw2, ch2), (Wd // 2 + 10, 0, 5, cw2, ch2)]
    else:
        cw4 = int(cw * .78); ch4 = int(ch * .78); xs = [60, 280, 520, 740][:n]; pos = [(x, [60, 10, 30, 70][i], [-10, -3, 4, 10][i], cw4, ch4) for i, x in enumerate(xs)]
    y0 = top + (300 if fmt == '45' else 420)
    cards = ''.join(f'<img src="{u(P / im)}" style="position:absolute;left:{x}px;top:{y0 + y}px;width:{w}px;height:{hh}px;object-fit:cover;object-position:top;border-radius:30px;transform:rotate({r}deg);box-shadow:0 30px 70px rgba(60,0,20,.35);border:5px solid #fff;z-index:{i+2}">' for i, (im, (x, y, r, w, hh)) in enumerate(zip(imgs, pos)))
    sp = [(30, y0 - 40, -12), (Wd - 170, y0 + 120, 12), (40, y0 + ch - 160, 8)]
    sts = ''.join(f'<img src="{ic(e, True)}" style="position:absolute;left:{x}px;top:{y}px;width:150px;height:150px;transform:rotate({r}deg);filter:drop-shadow(0 12px 22px rgba(0,0,0,.25));z-index:9">' for e, (x, y, r) in zip(st, sp))
    fs = 88 if len(h) < 30 else 76
    body = (d + f'<div style="position:absolute;left:0;right:0;top:{50 if fmt=="45" else 150}px;display:flex;justify-content:center;filter:{"brightness(0) invert(1)" if bgk in ("cereja","vinho") else "none"}">{LOGO_C}</div>'
            f'<div style="position:absolute;left:60px;right:60px;top:{top}px;text-align:center;{TI};font-size:{fs}px;line-height:1.02;color:{fg}">{hl(h, hi)}</div>'
            f'<div style="position:absolute;left:80px;right:80px;top:{top + (190 if len(h) > 22 else 110)}px;text-align:center;font-size:38px;font-weight:700;color:{fg};opacity:.85">{sub}</div>'
            + cards + sts +
            f'<div style="position:absolute;left:110px;right:110px;bottom:{110 if fmt=="45" else 250}px;height:130px;border-radius:999px;background:{bb};color:{bf};display:flex;align-items:center;justify-content:center;{TI};font-size:52px;box-shadow:0 18px 44px rgba(60,0,20,.3);z-index:10">{cta} →</div>'
            f'<div style="position:absolute;left:0;right:0;bottom:{48 if fmt=="45" else 180}px;text-align:center;font-size:32px;font-weight:800;color:{fg};opacity:.85;z-index:10">A retrospectiva do casal é grátis · retrozap.com.br</div>')
    return f'<!doctype html><meta charset="utf-8"><style>{K.FONTS}*{{margin:0;padding:0;box-sizing:border-box}}body{{width:{Wd}px;height:{Hd}px;overflow:hidden;font-family:"DM Sans",sans-serif;background:{bg}}}</style><div style="position:absolute;inset:0;overflow:hidden">{body}</div>'
async def go():
    async with K.async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        for ad in ADS:
            for fmt, (w, h) in (('45', (1080, 1350)), ('916', (1080, 1920))):
                await pg.set_viewport_size({'width': w, 'height': h}); await pg.set_content(page(ad, fmt))
                await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(120)
                await pg.screenshot(path=str(OUT / f'{ad[0]}-v1_{"feed-4x5" if fmt=="45" else "stories-reels-9x16"}.png'))
        await b.close()
if __name__ == '__main__': asyncio.run(go())

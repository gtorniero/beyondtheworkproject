"""Retrozap · lote conversão 12/12 (pedido do Gui: "mais ads com mais copy chamativo, pra conversão"). Grupo + casal.
Motor rzc.py; paletas novas para grupo; rodapé certo por produto (1º grupo grátis / casal grátis)."""
import sys, asyncio
import rzc
rzc.BG.update({'roxo': ('#2A0F4A', '#fff', '#B49CFF', '#FFE45C', '#1A1A1A'), 'amarelo': ('#FFE45C', '#1A1A1A', '#7B3FE4', '#1A1A1A', '#FFE45C'),
               'verde': ('#0F3D2B', '#fff', '#FFE45C', '#FFE45C', '#0F3D2B')})
G = 'A retrospectiva do 1º grupo é grátis · retrozap.com.br'
ADS = [
 ('ADC-RZ-49', 'roxo', 'stars', 'Todo grupo tem *um fantasma.* Quem é o do seu?', 'Visualiza e não responde. Agora tem prova.', ['grupo-procura-se.png'], 'Descobrir o fantasma', ['👻', '👀', '😂'], G),
 ('ADC-RZ-50', 'cereja', 'rays', 'Seu grupo mandou *quantas mensagens* em 2026?', 'Spoiler: alguém mandou 30% sozinho.', ['grupo-numero.png', 'grupo-plantao.png'], 'Ver o número do meu grupo', ['🔥', '🗣️', '💬'], G),
 ('ADC-RZ-51', 'amarelo', 'grid', 'Quem é o *Tagarela* do seu grupo?', 'Troféus, ranking e quem sumiu no ano.', ['grupo-trofeus.png', 'grupo-ranking.png'], 'Ver os troféus do meu grupo', ['🏆', '🗣️', '😂'], G),
 ('ADC-RZ-52', 'roxo', 'grid', 'A retrospectiva *que o seu grupo precisa ver* 👀', 'Manda no grupo e espera o caos.', ['grupo-diario.png', 'grupo-procura-se.png', 'grupo-radio.png', 'grupo-ranking.png'], 'Fazer a do meu grupo', ['🔥', '😂', '👻'], G),
 ('ADC-RZ-53', 'verde', 'rays', 'Seu grupo está no *top 2% do Brasil?*', 'Compare o caos do seu grupo com os grupos do país.', ['grupo-ranking.png'], 'Ver o ranking do meu grupo', ['📈', '🏆', '🔥'], G),
 ('ADC-RZ-54', 'cereja', 'grid', 'Antes do Natal, *manda isso no grupo.*', 'A retrospectiva 2026 do seu grupo de WhatsApp.', ['grupo-diario.png', 'grupo-trofeus.png'], 'Fazer a do meu grupo agora', ['📰', '😂', '🏆'], G),
 ('ADC-RZ-55', 'rosa', 'rays', 'Quem manda mais áudio? *Agora tem prova.*', 'Placar do casal, mensagem por mensagem.', ['casal-placar.png'], 'Tirar a prova', ['🎙️', '💘', '👀'], None),
 ('ADC-RZ-56', 'vinho', 'stars', 'Fim da discussão: *o WhatsApp responde.*', 'Quem fala mais, quem some, quem pede desculpas.', ['casal-trofeus.png', 'casal-placar.png'], 'Ver quem ganha', ['💘', '🏆', '😂'], None),
]
async def go(only=None):
    async with rzc.K.async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        for ad in ADS:
            if only and ad[0] not in only: continue
            for fmt, (w, h) in (('45', (1080, 1350)), ('916', (1080, 1920))):
                html = rzc.page(ad[:8], fmt)
                if ad[8]: html = html.replace('A retrospectiva do casal é grátis · retrozap.com.br', ad[8])
                await pg.set_viewport_size({'width': w, 'height': h}); await pg.set_content(html)
                await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(120)
                await pg.screenshot(path=str(rzc.OUT / f'{ad[0]}-v1_{"feed-4x5" if fmt=="45" else "stories-reels-9x16"}.png'))
            print('ok', ad[0])
        await b.close()
if __name__ == '__main__': asyncio.run(go(sys.argv[1:] or None))

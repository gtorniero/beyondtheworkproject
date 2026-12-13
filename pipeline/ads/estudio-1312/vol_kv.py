"""SURF DNA · "volume" no lugar de "litros/litragem" (pedido do Gui via Growth, 13/12: leitores corrigiram; tom de apoio, sem promessa).
Refaz no mesmo motor (kvx/kv_dna) os ADs SURF que tinham o termo. Telas sem a palavra "litros" na interface (surf_res, surf_cards).
Uso: python3 vol_kv.py hero|motion [IDs]"""
import sys, asyncio
_a = sys.argv; sys.argv = sys.argv[:1]
import kvx
sys.argv = _a
K = kvx.K; RS = K.RS; PH = K.PH
K.SP['surfcalc'] = dict(K.SP['surf'], cta='Calcular grátis')
kvx.THEME['surfcalc'] = kvx.THEME['surf']
SPEC = {
 'ADC-SF-02-v3': dict(sp='surfcalc', title='Calcule o volume *da sua prancha.*', kick='Calculadora grátis', ph=PH('surf_res.jpg'),
                      nums=[('Grátis', 'a calculadora de volume, pelo seu peso e pelo seu nível'), ('3 min', 'pro SURF DNA mostrar também o tipo de prancha')],
                      post='O volume é o quanto a prancha boia. Um bom ponto de partida para a sua escolha.'),
 'ADC-SF-05-v2': dict(sp='surf', title='Duas 6\'0" podem ter *10 L de volume* de diferença.', kick='Volume', ph=PH('surf_res.jpg'),
                      nums=[('10&nbsp;L', 'de volume de diferença entre duas pranchas do mesmo tamanho'), ('416', 'tamanhos de 35 modelos, comparados medida por medida')],
                      post='O SURF DNA mostra quanto a sua deve boiar.'),
 'ADC-SF-07-v2': dict(sp='surf', title='A prancha do amigo foi feita pra *outro surfista.*', kick='Erro comum', ph=PH('surf_cards.jpg'),
                      nums=[('422', 'casos reais de lojas, revistas, marcas, atletas e fóruns na calibração'), ('1.000+', 'fontes de surf mapeadas, em mais de 400 sites')],
                      post='O volume dela foi pensado para outro peso, outro nível e outro mar.'),
 'ADC-SF-11-v2': dict(sp='surf', title='Qual prancha é *a certa* pra você?', kick='Teste Surf DNA', ph=PH('surf_res.jpg'),
                      nums=[('3 min', 'para contar seu corpo, seu surf e o seu mar'), ('13', 'tipos de prancha disputam o seu resultado')],
                      post='Sai com medidas e volume prontos para a loja ou o shaper.'),
 'ADC-SF-12-v2': dict(sp='surf', title='Antes de comprar prancha, *faça o teste.*', kick='Antes de comprar', ph=PH('surf_res.jpg'),
                      nums=[(RS + '19,99', 'relatório completo. Uma prancha nova sai por R$ 1.500 a R$ 4.000.'), ('17', 'medidas na ficha técnica, prontas para qualquer shaper')],
                      post='Prévia grátis · 3 minutos · sem cadastro.'),
 'ADC-SF-13-v2': dict(sp='surf', title='Sua prancha tem *o volume certo?*', kick='Volume', ph=PH('surf_res.jpg'),
                      nums=[('34,2&nbsp;L', 'de volume para 70 kg no nível intermediário. E para você?'), ('3 min', 'pra descobrir o seu')],
                      post='Prévia grátis · sem cadastro.'),
 'ADC-SF-15-v2': dict(sp='surf', title='Vai encomendar no shaper? *Leve a ficha.*', kick='Sob medida', ph=PH('surf_cards.jpg'),
                      nums=[('17', 'medidas: comprimento, largura, espessura, volume e mais'), ('13', 'tipos de prancha disputam o seu resultado')],
                      post='Prévia grátis · 3 minutos · sem cadastro.'),
}
kvx.SPEC.update(SPEC); K.HERO.update({v: None for v in SPEC})
if __name__ == '__main__':
    mode = sys.argv[1]; ids = sys.argv[2:] or list(SPEC); out = kvx.HERE / 'out'
    async def go():
        async with K.async_playwright() as p:
            b = await p.chromium.launch(); pg = await b.new_page()
            if mode == 'hero':
                for v in ids:
                    d = out / v; d.mkdir(parents=True, exist_ok=True)
                    for f in ('feed45', 'sq', 'story', 'land'):
                        W, H = K.FMT[f]; await K.shot(pg, kvx.page(v, f), d / f'{v}-{f}.png', W, H)
                    print(v, flush=True)
            else:
                for v in ids: (out / v).mkdir(parents=True, exist_ok=True)
                jobs = [K.motion(b, v, f, out / v) for v in ids for f in ('story', 'feed45', 'sq')]
                for i in range(0, len(jobs), 6): await asyncio.gather(*jobs[i:i + 6])
            await b.close()
    asyncio.run(go())

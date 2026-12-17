#!/usr/bin/env python3
"""Puxa da Meta (Graph API) os insights por anúncio e por dia de TODAS as campanhas da conta
e grava: ad_daily.json (bruto), ads_struct.json (anúncios + criativo), sportdna_meta_diario.csv
(só SPORT DNA, formato do painel) e todas_meta_diario.csv (todas as marcas).
Uso: python3 growth/anuncios/meta_diario.py SAIDA_DIR [DE] [ATE]   (datas AAAA-MM-DD)
Só leitura. Token pelo postar.Graph()."""
import sys, os, json, csv, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'postagem'))
import postar
ACT = 'act_1471479281571654'
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
de = sys.argv[2] if len(sys.argv) > 2 else '2026-11-16'
ate = sys.argv[3] if len(sys.argv) > 3 else dt.date.today().isoformat()
g = postar.Graph()
def pag(path):
    res = []; r = g.get(path)
    while True:
        res += r.get('data', []); nxt = (r.get('paging') or {}).get('next')
        if not nxt: break
        r = g.chamar('GET', '', url=nxt)
    return res
ads = pag(f"{ACT}/ads?fields=id,name,effective_status,adset_id,campaign_id,created_time,creative{{id,body,title,call_to_action_type,object_story_spec,asset_feed_spec}}&limit=200")
json.dump(ads, open(f'{out}/ads_struct.json', 'w'), ensure_ascii=False)
F = 'ad_id,ad_name,adset_id,adset_name,campaign_id,campaign_name,spend,impressions,reach,inline_link_clicks,actions,action_values,video_thruplay_watched_actions,video_p25_watched_actions'
rows = []
d0 = dt.date.fromisoformat(de)
while d0 <= dt.date.fromisoformat(ate):
    d1 = min(d0 + dt.timedelta(days=13), dt.date.fromisoformat(ate))
    tr = json.dumps({'since': d0.isoformat(), 'until': d1.isoformat()})
    rows += pag(f"{ACT}/insights?level=ad&time_increment=1&time_range={tr}&fields={F}&limit=500")
    d0 = d1 + dt.timedelta(days=1)
json.dump(rows, open(f'{out}/ad_daily.json', 'w'), ensure_ascii=False)
A = {a['id']: a for a in ads}
def act(r, k, key='actions'):
    for a in r.get(key) or []:
        if a['action_type'] == k: return float(a['value'])
    return 0
def camp(n):
    if 'Avaliar' in n: return 'Compra (Avaliar, pausada)'
    if 'Compra' in n: return 'Compra'
    if 'Teste concluído' in n: return 'Relatório'
    if 'RUN' in n: return 'RUN teste'
    return n
def esporte(n):
    for k in ('RACKET', 'SURF', 'RUN'):
        if k in n: return k
    return ''
def marca(n):
    if 'Retrozap' in n: return 'Retrozap'
    if 'Quiddo' in n: return 'Quiddo'
    return 'SPORT DNA'
def creat(a):
    c = (a or {}).get('creative') or {}; oss = c.get('object_story_spec') or {}
    fmt = 'vídeo' if ('video_data' in oss or (c.get('asset_feed_spec') or {}).get('videos')) else 'imagem'
    return c.get('title', ''), c.get('body', ''), c.get('call_to_action_type', ''), fmt
H = ['data','campanha','conjunto','anuncio','nome','esporte','status','formato','gasto','impressoes','alcance','cliques','visitas','testes','compras','receita','thruplay','plays25','titulo','texto','cta','marca','campanha_nome']
tudo = []
for r in rows:
    a = A.get(r['ad_id'], {}); t, b, cta, fmt = creat(a)
    segs = [x.strip() for x in r['ad_name'].split('|')]; cod = next((x for x in segs if x.startswith('ADC-')), segs[-1])
    if cod != segs[-1] and segs[-1] != cod: cod = cod + (' (cópia)' if 'ópia' in segs[-1] else '')
    tudo.append(dict(data=r['date_start'], campanha=camp(r['campaign_name']), conjunto=r['adset_name'], anuncio=cod, nome=r['ad_name'],
        esporte=esporte(r['campaign_name'] + r['adset_name'] + r['ad_name']), status=a.get('effective_status', ''), formato=fmt,
        gasto=r['spend'], impressoes=r['impressions'], alcance=r['reach'], cliques=r.get('inline_link_clicks', 0),
        visitas=int(act(r, 'landing_page_view')), testes=int(act(r, 'offsite_conversion.custom.29298631926430777')),
        compras=int(act(r, 'offsite_conversion.fb_pixel_purchase')), receita=act(r, 'offsite_conversion.fb_pixel_purchase', 'action_values'),
        thruplay=int(act(r, 'video_view', 'video_thruplay_watched_actions')), plays25=int(act(r, 'video_view', 'video_p25_watched_actions')),
        titulo=t, texto=b[:200], cta=cta, marca=marca(r['campaign_name']), campanha_nome=r['campaign_name']))
tudo.sort(key=lambda x: (x['data'], x['campanha_nome'], x['anuncio']))
for nome, sel in (('todas_meta_diario.csv', tudo), ('sportdna_meta_diario.csv', [x for x in tudo if x['marca'] == 'SPORT DNA'])):
    with open(f'{out}/{nome}', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=H if nome.startswith('todas') else H[:-2], extrasaction='ignore'); w.writeheader(); w.writerows(sel)
print('ads', len(ads), 'linhas', len(rows), 'sportdna', sum(1 for x in tudo if x['marca']=='SPORT DNA'))

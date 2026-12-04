import json, re, shutil, subprocess, hashlib
from pathlib import Path
L=Path(__file__).resolve().parent; W=L.parent; S=W.parent/'social'; MED=W/'mesa'/'media'; O=L/'out'/'wa'; PK=S/'packs'/'RZ-LANCAMENTO'/'whatsapp'
H5=lambda p: hashlib.md5(Path(p).read_bytes()).hexdigest()[:10]
M=W/'mesa'/'index.html'; s=M.read_text(); RX=r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
m=re.search(RX,s,re.S); D=json.loads(m.group(2)); UP=[]
WA=[('WA-GRUPO','A RETROSPECTIVA do seu grupo · vídeo de 15 s para WhatsApp (hero 1)','Grupo: cards reais (resumo, troféus, ranking, procura-se, rádio), reação em emoji, CTA "Faça a sua. retrozap.com.br. O primeiro grupo é grátis."'),
    ('WA-CASAL','A RETROSPECTIVA de vocês dois · vídeo de 15 s para WhatsApp (hero 2)','Casal, tema oficial creme/rosa/cereja/vinho: recibo do amor, placar, um contra o outro, boletim, mapa astral. CTA "Faça a sua. retrozap.com.br". Não cita grátis (casal é pago).'),
    ('WA-ANO','Seu ano ficou nas conversas · Sua RETROSPECTIVA do WhatsApp · 15 s (grupo + casal)','Grupo e casal alternados. CTA "Faça a sua. retrozap.com.br. O primeiro grupo é grátis."')]
for k,t,n in WA:
    for suf in ('-master-1080x1920.mp4','-whatsapp.mp4','-capa.jpg'): shutil.copy(O/f'{k}{suf}', PK/f'{k}{suf}')
    nm=f'{k}.mp4'; shutil.copy(O/f'{k}-whatsapp.mp4', MED/nm); cp=f'{k}-capa.jpg'; shutil.copy(O/cp, MED/cp); UP+=['media/'+nm,'media/'+cp]
    e=dict(id=k,brand='Retrozap',fmt='reel',day=2,dia='qua 09/12',slot='WhatsApp',title=t,kind='whatsapp',
           caption='(vídeo para enviar no WhatsApp; texto de convite no LEIA-ME do pack RZ-LANCAMENTO/whatsapp)',
           notes=n+' Master 1080×1920 H.264 + versão leve para WhatsApp. Leitura sem som, música de banco Mixkit, sem voz. Conversa de demonstração do site; nenhum chat privado nem depoimento. Sem preço.',
           version=f'{k}-v1',v=1,hash=H5(O/f'{k}-master-1080x1920.mp4'),media=[nm],poster=cp,cover=cp,cover45=cp,duration=15.0,sticker='',
           mudou='Peça nova: pedido expresso do Gui (04/12), RETROSPECTIVA desde o 1º segundo. Aprovar antes das adaptações restantes.')
    D['pieces']=[x for x in D['pieces'] if x['id']!=k]; D['pieces'].insert(0,e)
NOTA=' · ATENÇÃO (briefing do Gui, 2ª versão, 04/12): pede copies novas sem preço, grupo e casal separados e sem vídeo pequeno em moldura de celular. Este fica como RESERVA; a versão em tela cheia vem depois da aprovação dos heroes do WhatsApp.'
for a in D['ads']:
    if a['id'] in ('ADC-RZ-33','ADC-RZ-34','ADC-RZ-35','ADC-RZ-03-D','ADC-RZ-03-E') and 'RESERVA' not in a.get('notes',''): a['notes']=(a.get('notes','')+NOTA).strip(' ·')
js=json.dumps(D,ensure_ascii=False).replace('</','<\\/'); s=s[:m.start(2)]+js+s[m.end(2):]; M.write_text(s)
(L/'files-wa.json').write_text(json.dumps({x:'work/mesa/'+x for x in UP})); print('ok',UP)

"""Oferta nova (04/12, confirmada pelo Gui): casal grátis até o fim. Atualiza peças de casal + R-L2 (estrutura nova) + WA-* v2 (roteiro da v1, look do app)."""
import json, re, shutil, hashlib, subprocess, csv, io
from pathlib import Path
from PIL import Image
L=Path(__file__).resolve().parent; W=L.parent; S=W.parent/'social'; MED=W/'mesa'/'media'; OUT=L/'out'; PK=S/'packs'/'RZ-LANCAMENTO'; WA=W/'wa2'/'out'
H5=lambda p: hashlib.md5(Path(p).read_bytes()).hexdigest()[:10]
dur=lambda p: float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p)]))
UP={}
def mp4(src,nm):
    subprocess.run(['ffmpeg','-y','-v','error','-i',str(src),'-vf','scale=720:-2','-c:v','libx264','-crf','24','-c:a','aac','-b:a','128k','-movflags','+faststart',str(MED/nm)],check=True)
    cp=nm.replace('.mp4','-capa.jpg'); subprocess.run(['ffmpeg','-y','-v','error','-ss','0.4','-i',str(MED/nm),'-frames:v','1',str(MED/cp)],check=True)
    UP['media/'+nm]='work/mesa/media/'+nm; UP['media/'+cp]='work/mesa/media/'+cp; return cp
def jpg(src,nm): Image.open(src).convert('RGB').save(MED/nm,quality=88); UP['media/'+nm]='work/mesa/media/'+nm; return nm
CAP={
'R-L3':(None,"Quem manda mais \"te amo\" aí? 💌\nNa retrospectiva do casal, cada um vira troféu: coração, bom dia, mensagem por mensagem.\nA retrospectiva do casal é grátis.\n\nManda pro seu amor e confiram 👇\nLink na bio.\n#casal #namorados #retrozap #retrospectiva2026",
 "v2 (04/12, oferta nova): casal grátis. O placar (que fica no acesso ilimitado) saiu; entrou o quadro de troféus do casal, que é grátis. CTA: \"A retrospectiva do casal é grátis.\""),
'R-L5':(None,"Como o seu grupo se compara com os outros grupos do Brasil? 🇧🇷\nRisada, áudio, madrugada: o Retrozap coloca o seu grupo no ranking dos grupos do Brasil.\n\nFaça sua retrospectiva grátis e veja onde vocês ficam 👇\nO primeiro grupo é grátis: link na bio.\n#retrozap #retrospectiva2026 #grupodeamigos #whatsapp",
 "v2 (rodada 2, comentário do Gui \"seu grupo ganha do Brasil é nada a ver; tem que ser algo de comparar aos outros grupos do BR\"): gancho trocado para \"Seu grupo no ranking dos grupos do Brasil\" e \"Comparado com os outros grupos\"; CTA \"Veja onde o seu fica\"."),
'R-LS7':(None,None,"v2 (rodada 2, mesmo comentário do R-L5): \"Seu grupo no ranking dos grupos do Brasil\" + \"Veja onde o seu fica\"."),
}
ADS={
'ADC-RZ-35':("Quem paga o jantar em 2026? 🍝\nA retrospectiva do casal é grátis: os troféus de vocês dois, um contra o outro. O recibo do amor vem com o vídeo e as outras imagens de vocês.",
             "Oferta nova (04/12): casal grátis. Sem preço; o recibo aparece como parte do vídeo e das outras imagens de vocês."),
'ADC-RZ-03-D':("Quem dá bom dia primeiro no casal de vocês? ☀️\nCoração, bom dia, mensagem: tudo vira troféu.\nA retrospectiva do casal é grátis.","Oferta nova (04/12): casal grátis. O boletim (acesso ilimitado) saiu; entrou o quadro de troféus do casal."),
'ADC-RZ-03-E':("Quem fala mais no casal de vocês? 💬\nTroféu pra cada um dos dois. E ainda o vídeo e as outras imagens de vocês.\nA retrospectiva do casal é grátis.","Oferta nova (04/12): casal grátis. \"Nós dois\" saiu; entrou o quadro de troféus; o mapa astral aparece como \"o vídeo e as outras imagens\"."),
}
M=W/'mesa'/'index.html'; s=M.read_text(); RX=r'(<script id="manifest" type="application/json">)(.*?)(</script>)'
m=re.search(RX,s,re.S); D=json.loads(m.group(2))
# --- orgânico
for p in D['pieces']:
    pid=p['id']
    if pid=='R-L3':
        cp=mp4(OUT/'R-L3.mp4','LZ-R-L3-v2.mp4'); shutil.copy(OUT/'R-L3.mp4',PK/'retrozap'/'reels'/'R-L3.mp4'); p.update(media=['LZ-R-L3-v2.mp4'],poster=cp,cover=cp,cover45=cp,hash=H5(OUT/'R-L3.mp4'))
    if pid=='R-LS7':
        nm=jpg(OUT/'R-LS7.png','LZ-R-LS7-v2.jpg'); shutil.copy(OUT/'R-LS7.png',PK/'retrozap'/'stories'/'R-LS7.png'); p.update(media=[nm],previews=[nm],hash=H5(OUT/'R-LS7.png'))
    if pid=='R-L5':
        cp=mp4(OUT/'R-L5.mp4','LZ-R-L5-v2.mp4'); shutil.copy(OUT/'R-L5.mp4',PK/'retrozap'/'reels'/'R-L5.mp4'); p.update(media=['LZ-R-L5-v2.mp4'],poster=cp,cover=cp,cover45=cp,hash=H5(OUT/'R-L5.mp4'))
    if pid in CAP:
        t,c,mu=CAP[pid]
        if t: p['title']=t
        if c: p['caption']=c
        p.update(version=f'LZ-{pid}-v2',v=2,mudou=mu)
    if pid in ('WA-GRUPO','WA-CASAL','WA-ANO'):
        k=pid
        for suf in ('-master-1080x1920.mp4','-whatsapp.mp4','-capa.jpg'): shutil.copy(WA/f'{k}{suf}',PK/'whatsapp'/f'{k}{suf}')
        nm=f'{k}-v3.mp4'; cp=f'{k}-v3-capa.jpg'; shutil.copy(WA/f'{k}-whatsapp.mp4',MED/nm); shutil.copy(WA/f'{k}-capa.jpg',MED/cp); UP['media/'+nm]='work/mesa/media/'+nm; UP['media/'+cp]='work/mesa/media/'+cp
        p.update(version=f'{k}-v2',v=2,media=[nm],poster=cp,cover=cp,cover45=cp,hash=H5(WA/f'{k}-master-1080x1920.mp4'),
                 mudou='v2 (04/12): mesmo roteiro da v1, só o look & feel do vídeo do próprio app (fundos chapados com sunburst e ondas, figurinhas oficiais, cards reais entrando inclinados, botão \"Comece grátis · retrozap.com.br\" já na abertura; fechamento \"Comece grátis.\" (atualização do Gui, 04/12: aquisição centrada em GRÁTIS)).'
                       + (' Oferta nova: o último card virou os troféus de vocês (grátis) e o fechamento diz \"A retrospectiva do casal é gratuita.\"' if k=='WA-CASAL' else ' Fechamento: \"Faça sua retrospectiva grátis. Do grupo ou de vocês dois.\"' if k=='WA-ANO' else ''))
# --- ads
for a in D['ads']:
    if a['id'] in ADS:
        v2=a['id']+'-v2'; c,n=ADS[a['id']]; src=OUT/f"{a['id']}.mp4"; nm=f'{v2}.mp4'; cp=mp4(src,nm); media=[nm]
        old=S/'ads'/'em-aprovacao'/'retrozap'/(a['id']+'-v1'); new=S/'ads'/'em-aprovacao'/'retrozap'/v2
        if old.exists(): shutil.move(str(old),str(new))
        for f in new.glob('*'):
            if f.suffix in ('.mp4','.png'): f.unlink()
        shutil.copy(src,new/f'{v2}_reels-stories-9x16.mp4')
        if a['id']=='ADC-RZ-35':
            shutil.copy(OUT/'ADC-RZ-35-1x1.png',new/f'{v2}_feed-1x1.png'); im=jpg(OUT/'ADC-RZ-35-1x1.png',f'{v2}-1x1.jpg'); a['imgs']=[dict(src=im,label='Estático 1:1 (feed)',w='100%')]
        url=a['url'].replace(a['id']+'-v1',v2)
        (new/'LEIA-ME.md').write_text(f"# {a['id']} · {a['title']}\n\nVersão: {v2} · aguardando aprovação na Mesa · oferta nova do casal (04/12)\n\n- **CTA:** {a['cta']}\n- **URL final:** {url}\n- **Nota:** {n}\n\n## Copy\n\n{c}\n\nTítulo: {a['titulo']}\n\nSem voz, sem preço. Nada foi enviado à conta de anúncios.\n")
        a.update(version=v2,v=2,copy=c,url=url,media=media,cover=cp,hash=H5(src),notes=(n+' '+a.get('notes','')).strip(),
                 mudou='v2 (04/12): oferta nova, casal grátis. '+n,arquivos=[dict(label='LEIA-ME',path=f"https://raw.githubusercontent.com/gtorniero/beyondtheworkproject/social/ads/em-aprovacao/retrozap/{v2}/LEIA-ME.md")])
        a['objetivo']='Retrospectiva do casal grátis (lançamento); venda do vídeo e das outras imagens de vocês no acesso ilimitado.'
js=json.dumps(D,ensure_ascii=False).replace('</','<\\/'); s=s[:m.start(2)]+js+s[m.end(2):]; M.write_text(s)
# --- pack: agenda/STATUS/LEGENDAS
f=PK/'agenda.csv'; rows=list(csv.reader(open(f))); h=rows[0]
for r in rows[1:]:
    if r[h.index('peca')] in CAP: r[h.index('versao')]=f"LZ-{r[h.index('peca')]}-v2"
w=io.StringIO(); csv.writer(w,lineterminator='\n').writerows(rows); f.write_text(w.getvalue())
st=json.load(open(PK/'STATUS.json'))
for p in st['pecas']:
    if p['peca'] in CAP: p['versao']=f"LZ-{p['peca']}-v2"
json.dump(st,open(PK/'STATUS.json','w'),ensure_ascii=False,indent=1)
lg=(PK/'retrozap'/'LEGENDAS.txt').read_text()
for pid,(t,c,mu) in CAP.items():
    lg=lg.replace(f'LZ-{pid}-v1',f'LZ-{pid}-v2')
    blk=re.search(rf'(LZ-{pid}-v2 · [^\n]*\n)(.*?)(\n-{{60}})',lg,re.S)
    if blk and c:
        b=blk.group(2); b=re.sub(r'LEGENDA\n.*?\n\nNotas:',f'LEGENDA\n{c}\n\nNotas:',b,flags=re.S); lg=lg[:blk.start(2)]+b+lg[blk.end(2):]
    pass
(PK/'retrozap'/'LEGENDAS.txt').write_text(lg)
assert not re.search(r'pago|desbloque',lg,re.I)
json.dump(UP,open(L/'files-casal.json','w')); print(len(UP),'arquivos')

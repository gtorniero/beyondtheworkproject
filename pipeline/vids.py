import lz, sys
from pathlib import Path
O=Path('out'); O.mkdir(exist_ok=True); P=lz.RZOUT; C=lz.CHICLETE
def cta(cap,small,btn='Teste agora →'): return dict(dur=3.2, cta=(cap,btn,'retrozap.com.br',small))
V={
# ORGÂNICO
'R-L1':(dict(m='1063',s=2.0),[
 dict(dur=3.0, cap='Chegou a retrospectiva *do seu grupo.*', media=('rec','grupo',7.3)),
 dict(dur=3.6, cap='Exporta a conversa *do grupo.*', media=('exp',8.2)),
 dict(dur=4.2, cap='Cada um leva *um troféu.*', media=('rec','grupo',15.6)),
 dict(dur=3.4, cap='Os números *do ano de vocês.*', media=('rec','grupo',44.0)),
 dict(dur=3.2, cap='E o card pronto *pro grupo.*', media=('img',P/'grupo-trofeus.png',1.08)),
 dict(dur=3.0, cap='Seu grupo *contra o Brasil.*', media=('img',P/'grupo-ranking.png',1.08)),
 cta('Faça a *do seu grupo.*','O 1º grupo é grátis.')]),
'R-L3':(dict(m='644',s=0.0),[
 dict(dur=2.8, cap='Quem manda mais *te amo?*', media=('rec','casal',21.9), tint=C),
 dict(dur=3.8, cap='Vira troféu. *Um contra o outro.*', media=('rec','casal',28.2), tint=C),
 dict(dur=3.6, cap='Quem dá *bom dia* primeiro?', media=('rec','casal',35.9), tint=C),
 dict(dur=3.0, cap='O quadro de troféus *de vocês.*', media=('img',P/'casal-trofeus.png',1.08), tint=C),
 cta('Façam a *de vocês.*','A retrospectiva do casal é grátis.')]),
'R-L4':(dict(m='801',s=0.0),[
 dict(dur=3.0, cap='Quem é o *fantasma* do grupo?', media=('img',P/'grupo-procura-se.png',1.10)),
 dict(dur=3.4, cap='Visualiza e *não responde.*', media=('rec','grupo',37.9)),
 dict(dur=3.4, cap='Agora tem *troféu pra isso.*', media=('img',P/'grupo-trofeus.png',1.08)),
 cta('Marca o *fantasma* aqui.','Faça a retrospectiva do seu grupo.')]),
'R-L5':(dict(m='780',s=0.0),[
 dict(dur=3.0, cap='Seu grupo no ranking *dos grupos do Brasil.*', media=('img',P/'grupo-ranking.png',1.10), size=84),
 dict(dur=3.6, cap='Risada, áudio, *madrugada.*', media=('rec','grupo',44.0)),
 dict(dur=3.2, cap='Comparado com *os outros grupos.*', media=('img',P/'grupo-plantao.png',1.08)),
 cta('Veja onde *o seu fica.*','Comece grátis. O primeiro grupo é grátis.')]),
'R-L6':(dict(m='859',s=0.0),[
 dict(dur=3.0, cap='Você viu o que *ouviu* em 2026.', media=('img',P/'grupo-radio.png',1.08)),
 dict(dur=3.2, cap='E o que o grupo *falou?*', media=('rec','grupo',7.3)),
 dict(dur=3.6, cap='Troféu pra *cada um.*', media=('rec','grupo',15.6)),
 dict(dur=3.0, cap='As mais faladas *do grupo.*', media=('img',P/'grupo-resumo.png',1.08)),
 cta('Faça a *do seu grupo.*','O 1º grupo é grátis.')]),
# ADS 9:16
'ADC-RZ-33':(dict(m='1005',s=0.0),[
 dict(dur=2.8, cap='Sua retrospectiva musical *já saiu.*', media=('img',P/'grupo-radio.png',1.08)),
 dict(dur=3.0, cap='E a *do seu grupo?*', media=('rec','grupo',7.3)),
 dict(dur=3.4, cap='Troféu pra *cada um.*', media=('rec','grupo',15.6)),
 cta('Faça a *do seu grupo.*','O 1º grupo é grátis.')]),
'ADC-RZ-34':(dict(m='1076',s=0.0),[
 dict(dur=2.8, cap='A retrospectiva *do grupo inteiro.*', media=('rec','grupo',7.3)),
 dict(dur=3.2, cap='Troféu pra *cada um.*', media=('rec','grupo',15.6)),
 dict(dur=2.8, cap='Seu grupo *contra o Brasil.*', media=('img',P/'grupo-ranking.png',1.08)),
 cta('*R$ 8,99* até 31/12.','De R$ 13,99. Pix ou cartão.')]),
'ADC-RZ-35':(dict(m='644',s=4.0),[
 dict(dur=3.0, cap='Quem paga o jantar *em 2026?*', media=('img',P/'casal-recibo.png',1.08), tint=C),
 dict(dur=3.4, cap='Quem fala mais *no casal.*', media=('rec','casal',17.8), tint=C),
 dict(dur=2.8, cap='Troféu pra *cada um dos dois.*', media=('img',P/'casal-trofeus.png',1.08), tint=C),
 cta('Façam a *de vocês.*','A retrospectiva do casal é grátis.')]),
'ADC-RZ-03-D':(dict(m='830',s=0.0),[
 dict(dur=3.0, cap='Quem dá *bom dia* primeiro?', media=('rec','casal',35.9), tint=C),
 dict(dur=3.0, cap='Quem manda *mais coração?*', media=('rec','casal',28.2), tint=C),
 dict(dur=2.8, cap='O quadro de troféus *de vocês.*', media=('img',P/'casal-trofeus.png',1.08), tint=C),
 cta('Façam a *de vocês.*','A retrospectiva do casal é grátis.')]),
'ADC-RZ-03-E':(dict(m='5',s=0.0),[
 dict(dur=3.0, cap='Quem fala mais *no casal?*', media=('rec','casal',17.8), tint=C),
 dict(dur=3.0, cap='Troféu pra *cada um dos dois.*', media=('img',P/'casal-trofeus.png',1.08), tint=C),
 dict(dur=2.8, cap='E o vídeo e *as outras imagens.*', media=('img',P/'casal-mapa-astral.png',1.08), tint=C),
 cta('Façam a *de vocês.*','A retrospectiva do casal é grátis.')]),
}
ids=sys.argv[1:] or list(V)
for k in ids:
    o,spec=V[k]; lz.video(spec, O/f'{k}.mp4', music=o['m'], mstart=o['s']); print('ok',k)

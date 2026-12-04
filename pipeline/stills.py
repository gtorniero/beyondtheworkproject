"""Stories, carrossel (4:5) e estáticos 1:1 do lançamento do Retrozap. Telas reais (scr/) e cards reais exportados do app."""
import lz, base64, io
from PIL import Image
_C={}
def uri(p):
    p=str(p)
    if p not in _C:
        im=Image.open(p).convert("RGB"); im.thumbnail((1080,1920)); b=io.BytesIO(); im.save(b,"JPEG",quality=90); _C[p]="data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
    return _C[p]
from pathlib import Path
O=Path('out'); P=lz.RZOUT; S=Path('scr').resolve(); M,N,C,U=lz.MANGA,lz.NOITE,lz.CHICLETE,lz.UVA
hl=lz.hl; LOGO=lz.LOGO
def img(p,x,y,w,h,r=36,shadow=True):
    return f'<img class="a" src="{uri(p)}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:cover;object-position:top;border-radius:{r}px;{"box-shadow:0 40px 110px rgba(0,0,0,.55),0 0 0 3px rgba(255,255,255,.18)" if shadow else ""}">'
def phone(p,x,y,w):
    h=round(w*844/390); return (f'<div class="a" style="left:{x-14}px;top:{y-14}px;width:{w+28}px;height:{h+28}px;border-radius:{w*0.12}px;background:#0B0614;box-shadow:0 0 0 3px rgba(255,255,255,.2),0 50px 120px rgba(0,0,0,.6)"></div>'
                                 + img(p,x,y,w,h,r=w*0.1,shadow=False))
def cap(t,top,size=96,x=64,w=None,align='left',color='#fff'):
    return f'<div class="a hd" style="left:{x}px;{"width:%dpx;"%w if w else "right:%dpx;"%x}top:{top}px;font-size:{size}px;text-align:{align};color:{color}">{hl(t)}</div>'
def txt(t,top,size=42,x=64,color='#E9DDF7',align='left',w=None,weight=600):
    return f'<div class="a" style="left:{x}px;{"width:%dpx;"%w if w else "right:%dpx;"%x}top:{top}px;font-size:{size}px;font-weight:{weight};line-height:1.3;color:{color};text-align:{align}">{t}</div>'
def btn(t,top,x=110,w=None,h=150,size=58):
    return f'<div class="a" style="left:{x}px;{"width:%dpx;"%w if w else "right:%dpx;"%x}top:{top}px;height:{h}px;border-radius:36px;background:{M};color:{N};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:{size}px">{t}</div>'
def chip(t,top,x=64,bg=C,color='#fff'):
    return f'<div class="a" style="left:{x}px;top:{top}px;padding:12px 26px;border-radius:999px;background:{bg};color:{color};font-family:\'JetBrains Mono\',monospace;font-weight:700;font-size:30px;letter-spacing:.08em">{t}</div>'
def base(tint=C,w=1080,h=1920): return lz.bg_html(w,h,tint)+f'<div class="a" style="left:64px;top:62px">{LOGO}</div>'
J=[]
def add(name,html,w=1080,h=1920): J.append((html,O/f'{name}.png',w,h,False))
# ---------- STORIES ----------
add('R-T1', base()+chip('FALTAM 2 DIAS',420)+cap('Quarta tem *novidade* no seu grupo.',520,118)
    +f'<div class="a" style="left:240px;top:1050px;width:600px;height:600px;border-radius:60px;overflow:hidden;filter:blur(26px);opacity:.85">{img(P/"grupo-trofeus.png",0,0,600,600,0,False)}</div>'
    +f'<div class="a hd" style="left:0;right:0;top:1250px;text-align:center;font-size:200px">🏆</div>'+txt('Ativa o lembrete 🔔',1760,44,align='center',color='#fff'))
add('R-T2', base(U)+chip('AMANHÃ',420,bg=M,color=N)+cap('Seu grupo vai ganhar *troféu.*',520,124)
    +f'<div class="a" style="left:0;right:0;top:980px;text-align:center"><span class="hd" style="font-size:420px;color:{M}">1</span><div class="hd" style="font-size:60px;margin-top:-40px">dia</div></div>'
    +txt('Quem leva o Tagarela? 👀',1640,48,align='center',color='#fff'))
add('R-LS1', base()+chip('CHEGOU',400)+cap('A retrospectiva *do seu grupo.*',500,124)+phone(S/'podio.png',300,1010,480))
add('R-LS2', base(U)+cap('Quem é o *Tagarela* do seu?',300,110)+img(P/'grupo-trofeus.png',140,760,800,1060)
    +txt('Marca ele aqui 👇',1840-40,44,align='center',color='#fff'))
add('R-LS3-A', base()+chip('PROMOÇÃO DE LANÇAMENTO',420,bg=M,color=N)+cap('*R$ 8,99* até 31/12.',540,150)
    +txt('De R$ 13,99. Pix ou cartão.<br>O 1º grupo é grátis.',980,54,color='#fff')+img(P/'grupo-resumo.png',250,1240,580,580))
add('R-LS3-B', base()+chip('LANÇAMENTO',420,bg=M,color=N)+cap('O 1º grupo *é grátis.*',540,150)
    +txt('Troféus, ranking contra o Brasil<br>e os cards pro grupo.',980,54,color='#fff')+img(P/'grupo-resumo.png',250,1240,580,580))
add('R-LS4', base(U)+cap('Faça a *do seu grupo.*',520,140)+btn('Teste agora →',1000)+txt('Toque no link 👇',1200,48,align='center',color='#fff')
    +f'<div class="a" style="left:300px;top:1330px;width:480px;height:110px;border-radius:24px;border:4px dashed rgba(255,255,255,.55);display:flex;align-items:center;justify-content:center;font-size:36px;font-weight:700;color:rgba(255,255,255,.75)">espaço do link</div>')
add('R-LS5', base()+cap('Quem é o *fantasma* do seu grupo?',300,104)+img(P/'grupo-procura-se.png',170,900,740,920)+txt('Marca aqui 👻',1840,44,align='center',color='#fff'))
add('R-LS6', base(C)+cap('Quem manda mais *te amo* aí?',300,104)+img(P/'casal-trofeus.png',170,900,740,920)+txt('A retrospectiva do casal é grátis 💌',1840,44,align='center',color='#fff'))
add('R-LS7', base(U)+cap('Seu grupo no ranking *dos grupos do Brasil.*',300,96)+img(P/'grupo-ranking.png',170,900,740,920)+txt('Veja onde o seu fica 👇',1840,44,align='center',color='#fff'))
add('R-LS8', base()+cap('Ouviu sua retrospectiva musical?',300,96)+cap('Agora *a do grupo.*',560,110)+img(P/'grupo-radio.png',170,900,740,920)+txt('retrozap.com.br',1840,44,align='center',color='#fff'))
# ---------- CARROSSEL 4:5 (R-L2) ----------
def c45(n,body,tint=C,swipe=True):
    return (base(tint,1080,1350)+f'<div class="a" style="right:64px;top:74px;font-family:\'JetBrains Mono\',monospace;font-weight:700;font-size:24px;color:#B9A8CC">{n} / 6</div>'+body
            +(f'<div class="a" style="right:64px;bottom:56px;font-weight:800;font-size:34px;color:{M}">arraste →</div>' if swipe else ''))
add('R-L2-1', c45(1, cap('Retrospectiva do WhatsApp: *o que é grátis?*',190,96,w=560)+phone(S/'podio.png',660,200,330)+txt('Grupo e casal, do jeito que está no site hoje.',760,42,w=560)),1080,1350)
add('R-L2-2', c45(2, chip('GRUPO',190,bg=M,color=N)+cap('O 1º grupo *é grátis.*',290,96,w=560)+txt('A cerimônia inteira e o quadro de troféus. Do 2º grupo em diante, acesso ilimitado.',560,40,w=560)+phone(S/'podio.png',680,200,320)),1080,1350)
add('R-L2-3', c45(3, chip('CASAL',190)+cap('O casal é grátis *até o fim.*',290,92,w=560)+txt('A cerimônia de vocês dois, troféu por troféu, sem pagar nada.',660,40,w=560)+phone(S/'casal-cerimonia.png',680,200,320)),1080,1350)
add('R-L2-4', c45(4, cap('Grátis nos dois: *o quadro de troféus.*',190,88)+img(P/'grupo-trofeus.png',140,480,380,676,24)+img(P/'casal-trofeus.png',560,480,380,676,24)
    +txt('Pronto pra mandar no grupo (ou pro seu amor).',1215,34,align='center')),1080,1350)
add('R-L2-5', c45(5, chip('ACESSO ILIMITADO',190,bg=U,color=N)+cap('E ainda: *o vídeo e as outras imagens* de vocês.',290,84)+img(P/'casal-recibo.png',64,700,300,533,24)+img(P/'casal-boletim.png',390,700,300,533,24)+img(P/'grupo-radio.png',716,700,300,533,24)),1080,1350)
add('R-L2-6', c45(6, cap('Faça a *de vocês.*',300,120,align='center')+btn('Teste agora →',640)+txt('retrozap.com.br',830,40,align='center',color='#fff')
    +txt('Grupo: o 1º é grátis. Casal: grátis até o fim.',900,40,align='center')+txt('🔖 Salva pra fazer no fim do ano.',1040,36,align='center',color='#fff'),swipe=False),1080,1350)
# ---------- ADS 1:1 ----------
def sq(capt,sub,card,ctab,tint=C,small=''):
    return (base(tint,1080,1080)+cap(capt,150,74,w=540)+txt(sub,520,38,w=540)+btn(ctab,800,x=64,w=520,h=130,size=48)
            +(txt(small,950,30,w=540) if small else '')+img(card,640,150,380,676,28))
add('ADC-RZ-33-1x1', sq('Sua retrospectiva musical *já saiu.*','E a do seu grupo? Troféu pra cada um, ranking contra o Brasil.',P/'grupo-radio.png','Teste agora →',U,'O 1º grupo é grátis.'),1080,1080)
add('ADC-RZ-34-1x1', sq('A retrospectiva *do grupo inteiro.*','*R$ 8,99* até 31/12. De R$ 13,99. Pix ou cartão.'.replace('*',''),P/'grupo-trofeus.png','Teste agora →',C,'O 1º grupo é grátis.'),1080,1080)
add('ADC-RZ-35-1x1', sq('Quem paga o jantar *em 2026?*','Os troféus de vocês dois, um contra o outro.',P/'casal-recibo.png','Teste o de vocês →',C,'A retrospectiva do casal é grátis.'),1080,1080)
lz.shots(J); print(len(J))

"""RACKET DNA · vídeos 9:16 do brief de 04/12 (RK-19 hexágono, RK-06 raquete do ídolo), nas cores da página do RACKET.
Telas reais do teste (sportdna.com.br/racket). Sem voz, música de banco. Usa o motor lz.py com a paleta trocada."""
import lz, sys
from pathlib import Path
O=Path('out'); S=lz.W/'n1'/'scr'
BG,SUR,PRI,BALL='#08222C','#0E3442','#7FD0E6','#DDF247'
lz.NOITE, lz.MANGA, lz.UVA, lz.CHICLETE = BG, BALL, PRI, '#12404F'
lz.LOGO = lz.K.svg(lz.K.SD / 'racketdna-logo-fundo-escuro.svg', h=46)
_hl=lz.hl; lz.hl=lambda s,c=BALL: _hl(s,c)
def cta(cap,small): return dict(dur=3.2, cta=(cap,'Teste o seu agora →','sportdna.com.br/racket',small,'#12404F'))
I=lambda n,z=1.06: ('img',(Path('scr').resolve() if n in ('racket_an','racket_land') else S)/f'{n}.jpg',z)
V={
'ADC-RK-19-A':('1076',[dict(dur=3.0,cap='Seu jogo *tem 6 lados.*',media=I('racket_radar',1.10)),
  dict(dur=3.0,cap='Potência, controle, spin *e conforto.*',media=I('racket_radar',1.0),size=84),
  dict(dur=3.0,cap='E a raquete *ideal pra ele.*',media=I('racket_free_ficha')),
  cta('Descubra *o seu hexágono.*','Prévia grátis. Sem cadastro.')]),
'ADC-RK-19-B':('1063',[dict(dur=3.2,cap='Qual lado do seu jogo *a raquete atrapalha?*',media=I('racket_radar',1.10),size=80),
  dict(dur=3.0,cap='Sua atual *× a ideal.*',media=I('racket_troca')),
  dict(dur=3.0,cap='Quanto ela *combina com você.*',media=I('racket_an')),
  cta('Avalie a sua *grátis.*','Prévia grátis. Sem cadastro.')]),
'ADC-RK-19-C':('801',[dict(dur=3.0,cap='Seu hexágono *em 3 minutos.*',media=I('racket_q2')),
  dict(dur=3.0,cap='Responda sobre *seu jogo e seu braço.*',media=I('racket_q2',1.0),size=84),
  dict(dur=3.0,cap='Veja *seu perfil de jogo.*',media=I('racket_radar')),
  cta('Faça *o teste.*','Prévia grátis. Sem cadastro.')]),
'ADC-RK-06-PAIS':('780',[dict(dur=3.2,cap='Seu filho quer a raquete *do ídolo?*',media=I('racket_land'),size=84),
  dict(dur=3.2,cap='Pesada demais, *o golpe atrasa.*',media=I('racket_free_pesa')),
  dict(dur=3.2,cap='Ache a que combina *com o jogo dele.*',media=I('racket_top10'),size=84),
  cta('Faça o teste *com ele.*','Prévia grátis. Sem cadastro.')]),
'ADC-RK-06-INI':('859',[dict(dur=3.2,cap='Começando no tênis? *Não copie o ídolo.*',media=I('racket_land'),size=84),
  dict(dur=3.2,cap='A raquete dele *é pra outro jogo.*',media=I('racket_free_pesa')),
  dict(dur=3.2,cap='Ache *a do seu nível.*',media=I('racket_top10')),
  cta('Descubra *a sua.*','Prévia grátis. Sem cadastro.')]),
}
for k in (sys.argv[1:] or list(V)):
    m,spec=V[k]; lz.video(spec,O/f'{k}.mp4',music=m); print('ok',k)

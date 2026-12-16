const {chromium}=require('playwright');
const BLUR=['Head Speed Pro','Boom MP','Clash 100 v3','Blade 104 v9','HEAD · 2026','WILSON · 2025','WILSON · 2024','Na linha Boom','Também existe em outra versão','Speed MP','Phantom 100X','Head Boom'];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:430,height:932},deviceScaleFactor:2.5,isMobile:true,hasTouch:true});
await p.goto('https://sportdna.com.br/racket/',{waitUntil:'networkidle'});
const rec=p.getByRole('button',{name:'Recusar'}); if(await rec.count()) await rec.first().click().catch(()=>{});
await p.getByText('Ver um exemplo pronto').first().click();await p.waitForTimeout(5000);
await p.evaluate(()=>{
  const RX=/(Wilson|WILSON|Head|HEAD|Babolat|Yonex|Prince|Tecnifibre|Dunlop|Boom( MP| Pro| MP L| MP UL)?|Clash 100( v3)?|Blade( 98| 104)?( 16x19)?( v9)?|Pure (Drive|Aero|Strike)( 100)?|Percept 100|Speed (MP|Pro)|Phantom 100X( 290 g)?|Pro Staff|EZONE|VCORE|Coco Gauff|Lorenzo Musetti|Mariano Navone|Marco Trungelliti)/g;
  const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);const nodes=[];while(w.nextNode())nodes.push(w.currentNode);
  for(const n of nodes){const t=n.textContent;if(!RX.test(t))continue;RX.lastIndex=0;const f=document.createDocumentFragment();let last=0;let m;
    while((m=RX.exec(t))){f.append(t.slice(last,m.index));const s=document.createElement('span');s.textContent=m[0];s.style.filter='blur(6px)';f.append(s);last=m.index+m[0].length;}
    f.append(t.slice(last));n.replaceWith(f);}
  document.querySelectorAll('main img, section img').forEach(i=>{if(i.closest('header'))return;i.style.filter='blur(14px)';});
  for(const e of [...document.querySelectorAll('body *')]){const t=(e.innerText||'').trim();
    if(/^(EXEMPLO PRONTO|Este é o relatório completo|Jogador intermediário de 38|Nada borrado)/.test(t)&&e.children.length<4) e.style.visibility='hidden';
    if(/^Ofertas no Mercado Livre/.test(t)){let c=e;for(let k=0;k<3&&c.parentElement;k++){if(/Comprar agora/.test(c.innerText))break;c=c.parentElement;}c.style.display='none';}
    if(/^Publicidade · link de afiliado$/.test(t)) e.style.display='none';}
});
async function shotAt(text,name,off=20){
  const y=await p.evaluate((text)=>{const el=[...document.querySelectorAll('body *')].find(e=>(e.innerText||'').trim().startsWith(text)&&e.children.length<3);if(!el)return null;return el.getBoundingClientRect().top+scrollY},text);
  if(y===null){console.log('miss',text);return}
  await p.evaluate((y)=>window.scrollTo(0,y),y-off);await p.waitForTimeout(500);
  await p.screenshot({path:name});console.log(name,y);
}
await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(300);await p.screenshot({path:'ex-blur-full.png',fullPage:true});
const Y=await p.evaluate(()=>{const f=t=>{const el=[...document.querySelectorAll('body *')].find(e=>(e.innerText||'').trim().startsWith(t)&&e.children.length<3);return el?el.getBoundingClientRect().top+scrollY:null};return {atual:f('SUA RAQUETE ATUAL'),rank:f('Ranking dos 10 melhores'),mapa:f('Mapa do catálogo'),alt:f('2º LUGAR')}});console.log(JSON.stringify(Y));
await shotAt('SUA RAQUETE ATUAL','scr_atual.png',90);
await shotAt('SEU RESULTADO','scr_res.png',40);
await shotAt('Alternativas','scr_top.png',30);
await shotAt('Ranking dos 10 melhores','scr_rank.png',110);
await b.close()})();

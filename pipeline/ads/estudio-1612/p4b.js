const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:430,height:932},deviceScaleFactor:2.5,isMobile:true,hasTouch:true});
await p.goto('https://sportdna.com.br/racket/',{waitUntil:'networkidle'});
const rec=p.getByRole('button',{name:'Recusar'}); if(await rec.count()) await rec.first().click().catch(()=>{});
await p.getByText('Fazer meu teste grátis').first().click();await p.waitForTimeout(800);
const vals={q_age:'38',q_height:'178',q_weight:'80'};
for(let s=0;s<20;s++){
  const done=await p.evaluate(()=>!document.querySelector('#next')||document.querySelector('#next').offsetParent===null);
  if(done) break;
  await p.evaluate((vals)=>{
    for(const [id,v] of Object.entries(vals)){const e=document.getElementById(id);if(e&&e.offsetParent){e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}}
    document.querySelectorAll('input[type=number]').forEach(e=>{if(e.offsetParent&&!e.value){e.value=e.placeholder||'1';e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}});
    document.querySelectorAll('input[type=range].unset').forEach(e=>{if(e.offsetParent){e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}});
    document.querySelectorAll('fieldset.q').forEach(f=>{if(!f.offsetParent)return;const o=[...f.querySelectorAll('button.opt')];if(!o.length)return;if(o.some(x=>x.getAttribute('aria-pressed')==='true'))return;(o[1]||o[0]).click();});
    document.querySelectorAll('select').forEach(e=>{if(e.offsetParent&&e.selectedIndex<1&&e.options.length>1){e.selectedIndex=1;e.dispatchEvent(new Event('change',{bubbles:true}));}});
  },vals);
  const pd=p.getByText('Babolat Pure Drive · 300 g'); if(await pd.count() && await pd.first().isVisible()) { await pd.first().click().catch(()=>{}); await p.waitForTimeout(300);
    await p.evaluate(()=>document.querySelectorAll('fieldset.q').forEach(f=>{if(!f.offsetParent)return;const o=[...f.querySelectorAll('button.opt')];if(!o.length)return;if(o.some(x=>x.getAttribute('aria-pressed')==='true'))return;(o[1]||o[0]).click();})); }
  await p.waitForTimeout(300);
  const err=await p.evaluate(()=>{const e=document.getElementById('err');return e&&!e.hidden?e.innerText:''});
  console.log(s, await p.evaluate(()=>document.querySelector('.stepl,.step,[class*=step]')?.innerText?.slice(0,40)||''), err);
  if(s%2==0) await p.screenshot({path:`q${s}.png`});
  await p.click('#next').catch(e=>console.log('noclick'));await p.waitForTimeout(700);
}
await p.waitForTimeout(9000);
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
await shotAt('GRÁTIS · SUA RAQUETE','scr_prev.png',40);
await shotAt('SEU RANKING','scr_prevrank.png',40);
await shotAt('O QUE ESTÁ PRONTO PARA VOCÊ','scr_prevpronto.png',40);

await p.screenshot({path:'res-top.png'});await p.screenshot({path:'res-full.png',fullPage:true});
require('fs').writeFileSync('res.html',await p.evaluate(()=>document.body.innerText));
console.log(p.url());await b.close()})();

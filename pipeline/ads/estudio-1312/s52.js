const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve('D-S52/D-S52.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(8000);
const els=await p.$$('.page');for(let i=0;i<els.length;i++)await els[i].screenshot({path:`D-S52/D-S52-${i+1}.png`});
console.log(els.length);await b.close()})();

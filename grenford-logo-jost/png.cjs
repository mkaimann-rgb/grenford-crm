const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const f of fs.readdirSync('svg')){if(f.includes('current'))continue;
const s=fs.readFileSync('svg/'+f,'utf8');const w=+s.match(/width="(\d+)"/)[1],h=+s.match(/height="(\d+)"/)[1];
await p.setViewportSize({width:w,height:h});await p.setContent(`<style>body{margin:0}</style>${s}`);
await p.screenshot({path:'png/'+f.replace('.svg','.png'),omitBackground:true,clip:{x:0,y:0,width:w,height:h}});}
await b.close();})();

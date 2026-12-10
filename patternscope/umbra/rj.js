const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const [file,w,h,pdf,pw,ph,shots]=process.argv.slice(2);
const p=await b.newPage({viewport:{width:+w,height:+h}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+__dirname+'/'+file,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const info=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((s,i)=>{const b=s.querySelector('.bd');const q=s.getBoundingClientRect();let wide=0;b.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();if(r.width)wide=Math.max(wide,r.right-(q.right-20))});return [i+1,b.scrollHeight-b.clientHeight,Math.round(wide)]}).filter(x=>x[1]>1||x[2]>0));
console.log('pages',await p.locator('.page').count(),'overflow',JSON.stringify(info),errs);
for(const i of shots.split(','))await p.locator('.page').nth(i-1).screenshot({path:file.replace('.html','')+'-p'+i+'.png'});
await p.pdf({path:pdf,width:pw,height:ph,printBackground:true});await b.close()})()

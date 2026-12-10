const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1056,height:816},deviceScaleFactor:1});const errs=[];p.on('console',m=>m.type()=='error'&&errs.push(m.text()));p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+__dirname+'/playbook2.html',{waitUntil:'networkidle'});await p.waitForSelector('body[data-ready]');
const info=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((s,i)=>{const b=s.querySelector('.bd'),q=s.getBoundingClientRect();let over=0,wide=0;b.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&!e.closest('svg')){over=Math.max(over,r.bottom-(q.bottom-22));wide=Math.max(wide,r.right-(q.right-20))}});return [i+1,Math.round(over),Math.round(wide),b.scrollHeight-b.clientHeight]}).filter(x=>x[1]>0||x[2]>0||x[3]>1));
console.log('pages',await p.locator('.page').count(),'overflow',JSON.stringify(info),'font',await p.evaluate(()=>document.fonts.check('12px "JetBrains Mono"')),errs.slice(0,3));
for(const i of (process.argv[2]||'1,2,4,6,7').split(',')){await p.locator('.page').nth(i-1).screenshot({path:`p${i}.png`})}
if(process.argv[3]){await p.pdf({path:'Swing-Scorecard-Pattern-Terminal.pdf',width:'11in',height:'8.5in',printBackground:true})}
await b.close()})()

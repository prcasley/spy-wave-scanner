// Etsy listing images for the two books. Run after build2.py and build_journal.py: node etsy/shots.js
const {chromium}=require('playwright');const fs=require('fs');const D=__dirname;
(async()=>{const b=await chromium.launch();
const grab=async(file,w,h,pages,sel,pre)=>{const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});await p.goto('file://'+D+'/../'+file,{waitUntil:'networkidle'});if(sel)await p.waitForSelector(sel);await p.evaluate(()=>document.fonts.ready);
 for(const i of pages)await p.locator('.page').nth(i-1).screenshot({path:`${D}/_p/${pre}${i}.png`});await p.close()};
await grab('playbook2.html',1056,816,[1,3,4,5,12,20],'body[data-ready]','pb');
await grab('journal.html',816,1056,[1,3,4,5,6,8,10],null,'jr');
const hero=(lab,title,sub,facts,imgs,portrait)=>`<!doctype html><meta charset=utf-8><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;600&family=IBM+Plex+Sans:wght@400;600&display=swap" rel=stylesheet>
<style>*{box-sizing:border-box;margin:0}body{width:2000px;height:1500px;background:#0b0e11;color:#eaecef;font-family:'IBM Plex Sans';display:grid;grid-template-columns:${portrait?'820px 1fr':'760px 1fr'};overflow:hidden}
.l{padding:110px 0 0 100px}.b{display:flex;align-items:center;gap:16px;font:600 28px 'IBM Plex Mono';letter-spacing:.08em;color:#fff}.b i{width:24px;height:24px;background:#7132f5}
.lab{font:600 28px 'IBM Plex Mono';letter-spacing:.1em;color:#f0b90b;text-transform:uppercase;margin-top:150px}h1{font-weight:600;font-size:132px;line-height:1;letter-spacing:-.03em;color:#fff;margin-top:26px}
p{font-size:44px;line-height:1.3;margin-top:40px;max-width:620px}.f{margin-top:70px;border-top:2px solid #fff;width:600px}.f div{display:flex;justify-content:space-between;align-items:baseline;padding:22px 0;border-bottom:1px solid #2b3139;font-size:32px;color:#848e9c}.f b{font:500 56px 'IBM Plex Mono';color:#fff}
.r{position:relative}.r img{position:absolute;border:1px solid #2b3139;background:#fff}
.tag{position:absolute;left:100px;bottom:70px;font:500 24px 'IBM Plex Mono';letter-spacing:.06em;color:#848e9c;text-transform:uppercase}</style>
<body><div class=l><div class=b><i></i>SWING SCORECARD</div><div class=lab>${lab}</div><h1>${title}</h1><p>${sub}</p><div class=f>${facts.map(f=>`<div><b>${f[0]}</b>${f[1]}</div>`).join('')}</div></div>
<div class=r>${imgs.map(i=>`<img src="_p/${i[0]}.png" style="left:${i[1]}px;top:${i[2]}px;width:${i[3]}px">`).join('')}</div><div class=tag>Instant download · PDF · Educational, not investment advice</div></body>`;
const jobs={
 'playbook-1-hero':hero('Backtested chart pattern playbook','Pattern<br>Terminal','112 chart patterns tested on the S&amp;P 500. One page each.',[['62','pages'],['4.29M','backtested trades'],['503','stocks tested']],[['pb12',120,170,1250],['pb5',330,820,1250]],false),
 'journal-1-hero':hero('Printable trading journal','Trading<br>Journal','Plan the trade, log it in R, review the week.',[['13','printable pages'],['US Letter','PDF'],['74','backtested setups listed']],[['jr4',60,150,620],['jr5',420,330,620],['jr10',760,560,620]],true)};
for(const [n,h] of Object.entries(jobs)){fs.writeFileSync(`${D}/_h.html`,h);const p=await b.newPage({viewport:{width:2000,height:1500}});await p.goto('file://'+D+'/_h.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${D}/${n}.jpg`,type:'jpeg',quality:90});await p.close()}
fs.unlinkSync(`${D}/_h.html`);await b.close()})()

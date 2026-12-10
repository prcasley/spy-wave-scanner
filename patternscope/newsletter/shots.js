// Renders the product pages shown on the sales site. Run after the three builds: node shots.js
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const out=__dirname+'/../../docs/scorecard/img/';
const jobs=[['weekly.html',1056,816,{1:'issue-brief',2:'issue-board',3:'issue-charts',4:'issue-scorecard'},'body[data-ready]'],['playbook2.html',1056,816,{1:'playbook-cover',5:'playbook-live',12:'playbook-page'},'body[data-ready]'],['journal.html',816,1056,{1:'journal-cover',4:'journal-tickets',10:'journal-reference'},null]];
for(const [f,w,h,m,sel] of jobs){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});await p.goto('file://'+__dirname+'/'+f,{waitUntil:'networkidle'});if(sel)await p.waitForSelector(sel);await p.evaluate(()=>document.fonts.ready);
 for(const [i,n] of Object.entries(m))await p.locator('.page').nth(i-1).screenshot({path:out+n+'.png'});await p.close()}
await b.close()})()

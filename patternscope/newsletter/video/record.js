// Renders promo.html frame by frame into an MP4. Usage: node record.js [out.mp4] [fps]
const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const out=process.argv[2]||__dirname+'/../../../docs/scorecard/swing-scorecard-promo.mp4';const fps=+(process.argv[3]||30);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+__dirname+'/promo.html',{waitUntil:'networkidle'});await p.waitForSelector('body[data-ready]');await p.evaluate(()=>document.fonts.ready);
const dur=await p.evaluate(()=>window.DUR);
if(process.argv[4]){for(const t of process.argv[4].split(',')){await p.evaluate(t=>window.render(t),+t);await p.screenshot({path:`${__dirname}/f${t}.png`})}console.log('stills',errs);await b.close();return}
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',fps,'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','medium','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<dur*fps;i++){await p.evaluate(t=>window.render(t),i/fps);const buf=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('frames',dur*fps,'errors',errs);await b.close()})()

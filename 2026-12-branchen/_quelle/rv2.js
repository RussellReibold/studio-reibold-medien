// resumable: node rv2.js html dir W H fps dur
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [html,dir,w,h,fps,dur]=process.argv.slice(2);fs.mkdirSync(dir,{recursive:true});
const N=Math.round(+dur*+fps);const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:1});
await p.goto('file://'+html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.evaluate(()=>document.getAnimations().forEach(a=>a.pause()));
for(let i=0;i<N;i++){const f=dir+'/f'+String(i).padStart(4,'0')+'.jpg';if(fs.existsSync(f)&&i<N-1&&fs.existsSync(dir+'/f'+String(i+1).padStart(4,'0')+'.jpg'))continue;
 await p.evaluate(ms=>document.getAnimations().forEach(a=>{a.currentTime=ms}),i/+fps*1000);await p.screenshot({path:f,type:'jpeg',quality:92});}
await b.close();})();

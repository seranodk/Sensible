// Sætter et mål op i det rigtige spil og gemmer billeder af lysspor og net
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:393,height:700},deviceScaleFactor:2});const er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(300);
const r=await p.evaluate(()=>{window.requestAnimationFrame=()=>0;const f=m=>TEAMS.findIndex(t=>t[0]==m);newMatch(f('Arsenal'),f('Manchester City'));NIGHT=false;document.querySelectorAll('body>*').forEach(e=>{if(e.tagName!='CANVAS'&&!e.querySelector('canvas'))e.style.visibility='hidden'});S.intro=0;S.mode='play';S.freeze=0;S.gkx=S.cor=S.fk=S.ob=null;for(const q of P){q.x=q.t?80:920;q.y=B-120+q.i*4}const c=P.find(q=>q.t==0&&q.i==9);ctl=c;c.x=440;c.y=T+230;ball.owner=null;Object.assign(ball,{x:445,y:T+215,z:1,vx:3.6,vy:-11,vz:1.7,isPass:false,last:0,tr:[],sp:0,kt:0,kicker:c,cl:null});FX=500;FY=T+150;cx=260;cam=T-100;
 window.stp=n=>{for(let i=0;i<n;i++){update();for(const q of P)if(q.t){q.x=80;q.vx=q.vy=0}draw()}return[S.mode,S.score.join('-'),ball.x|0,(ball.y-T)|0,ball.z|0]};return stp(13)});console.log(r);await p.screenshot({path:'/tmp/t0.png'});
for(const[i,n]of[[1,9],[2,5],[3,18]]){console.log(await p.evaluate(n=>stp(n),n));await p.screenshot({path:`/tmp/t${i}.png`})}
console.log('fejl:',er.length,er[0]||'');await b.close()})()

const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.stack.slice(0,300)));await p.goto('file://'+process.argv[2]);await p.waitForTimeout(500);console.log(await p.evaluate(()=>{window.requestAnimationFrame=()=>0;pick('pl','pg-main');const out=[];
for(const half of[1,2])for(const sc of['midtbane','indkast','frispark','straffe','hjørne','i feltet','pc i feltet']){const R={};for(let r=0;r<12;r++){newMatch(0,1);DIFF=1;S.intro=0;S.half=half;S.freeze=0;for(let i=0;i<60;i++)update();const o=P.find(q=>q.t==0&&q.i==9),q=P.find(q=>q.t==1&&q.i==2),L=half==1?45:90;S.ob=S.fk=S.cor=null;S.foulT=-9999;S.freeze=0;
 if(sc=='midtbane'){o.x=500;o.y=700;setOwner(o)}
 if(sc=='indkast'){o.x=8;o.y=600;setOwner(o);o.th=1;S.fk={p:o,kind:'ti',pen:false,st:0,n:0,w:0,team:0,x:8,y:600,wall:[]}}
 if(sc=='frispark'){o.x=500;o.y=T+280;foul(q,o)}
 if(sc=='straffe'){o.x=500;o.y=T+90;foul(q,o)}
 if(sc=='hjørne')(ball.owner=null,obEnd({top:true,last:1,x:100}));
 if(sc=='i feltet'){o.x=560;o.y=T+150;setOwner(o)}
 if(sc=='pc i feltet'){const z=P.find(q=>q.t==1&&q.i==9);z.x=560;z.y=B-150;setOwner(z)}
 const g0=S.score[0];S.clock=L-.001;let k=0,sk=-1;for(;k<4000;k++){inp.kx=inp.ky=0;inp.press=inp.release=0;if((sc=='frispark'||sc=='straffe')&&S.fk&&S.fk.st==0){if(k==300){inp.press=1;inp.fire=1}if(k==318){inp.fire=0;inp.release=1;sk=k}}if(sc=='hjørne'&&S.cor&&k==200){inp.passP=1}
  if(sc=='i feltet'&&k<200&&ball.owner===ctl){inp.ky=0}
  update();if(S.mode=='half'||S.mode=='end')break}
 const key=S.mode+(S.score[0]>g0?' mål':'');(R[key]=R[key]||[]).push(k)}out.push(half+'. halvleg '+sc+': '+Object.entries(R).map(([k,v])=>k+' ×'+v.length+' efter '+Math.min(...v)+'-'+Math.max(...v)+' billeder').join(' | '))}return out.join('\n')}));await b.close()})()

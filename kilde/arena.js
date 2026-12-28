// --- Stadion, tilskuere, mål, LED-bander, bold, sol og sidelinje (0.110) ---
// Tribunerne tegnes i felter, der gemmes, så der kun skal kopieres færdige billeder under kampen
const MX=40,MT=72,MB=46,BX0=-MX,BX1=W+MX,BY0=T-MT,BY1=B+MB;
const SOL=()=>!NIGHT&&!WX;
const ARENA=(()=>{
const rs=s=>()=>{s=(s*16807)%2147483647;return s/2147483647},C6={};
function dk(c,f){const k=c+f;return C6[k]||(C6[k]='rgb('+(c[0]=='r'?c.match(/\d+/g).map(Number):rgbOf(c)).slice(0,3).map(v=>Math.min(255,Math.round(v*f))).join(',')+')')}
const lys=c=>lumOf(c)>.6,sat=c=>{const q=rgbOf(c);return Math.max(...q)-Math.min(...q)};
function lav(w,h,k,f){const c=document.createElement('canvas');c.width=Math.max(1,Math.ceil(w*k));c.height=Math.max(1,Math.ceil(h*k));const x=c.getContext('2d'),G0=g;g=x;try{x.setTransform(k,0,0,k,0,0);f(x)}finally{g=G0}return c}
const skala=()=>Math.min(2,RS*ZM0);
/* tilskuere */
const TW=18,THH=24;let TCA={},KEY='';
const JAK=['#1f2430','#2a2f3a','#14161c','#4a4f58','#5b4636','#2f3d2c','#243a5e','#6b6f78','#7a2430','#d9dce2'],HUD=['#f3cdb0','#eabf98','#dca77c','#b67f52','#84543a','#5a3826'],HAA=['#17110e','#2e2019','#4d3522','#7b5a36','#c9a15c','#9a9a9a','#e4e1da','#8a4522'];
function tilsk(tm,v,pose,dir,uni){const key=tm+'|'+v+'|'+pose+'|'+dir+(uni||'');if(TCA[key])return TCA[key];return TCA[key]=lav(TW,THH,skala(),x=>{x.translate(TW/2,THH-1);const R=rs(v*977+tm*131+7);for(let i=0;i<4;i++)R();
 const c1=TM[tm][1],c2=TM[tm][2]==c1?'#ffffff':TM[tm][2],q=R(),shirt=uni||(q<.56?c1:q<.66?c2:JAK[Math.floor(R()*JAK.length)]),sk=HUD[Math.floor(R()*6)],hr=HAA[Math.floor(R()*8)],hs=Math.floor(R()*5),br=5.9+R()*1.2,hg=R()*.9,cap=R()<.13&&!uni,scf=(R()<.34||pose==2)&&!uni,isJ=q>=.66,lr=dir=='l'?-1:dir=='r'?1:0,by=dir=='b';
 const G=(x0,x1,col)=>{const a=x.createLinearGradient(x0,0,x1,0);a.addColorStop(0,dk(col,1.13));a.addColorStop(.45,dk(col,1));a.addColorStop(1,dk(col,.66));return a};
 const bw=lr?br*.74:br,up=pose==1||pose==2||pose==4?1.5:0;x.translate(0,-up);
 const arm=(a,b,e,f,w,col)=>{x.strokeStyle=col;x.lineWidth=w;x.lineCap='round';x.beginPath();x.moveTo(a,b);x.lineTo(e,f);x.stroke()},hnd=(a,b)=>{x.fillStyle=sk;x.beginPath();x.arc(a,b,.85,0,7);x.fill()};
 x.fillStyle='rgba(0,0,0,.35)';x.beginPath();x.ellipse(.6,1,bw*.62,1.5,0,0,7);x.fill();if(up){x.fillStyle='#23283a';x.fillRect(-bw*.36,-1.6,bw*.72,3.4)}
 x.fillStyle=G(-bw/2,bw/2,shirt);x.beginPath();x.moveTo(-bw*.44,0);x.quadraticCurveTo(-bw*.56,-5,-bw*.46,-6.6-hg*.3);x.quadraticCurveTo(-bw*.3,-8,0,-8);x.quadraticCurveTo(bw*.3,-8,bw*.46,-6.6-hg*.3);x.quadraticCurveTo(bw*.56,-5,bw*.44,0);x.closePath();x.fill();
 if(isJ&&!by){x.strokeStyle='rgba(0,0,0,.35)';x.lineWidth=.35;x.beginPath();x.moveTo(lr*1.2,-7.4);x.lineTo(lr*1.2,0);x.stroke()}
 const s1=dk(shirt,.86),s2=dk(shirt,.7);if(pose==0){if(!by){arm(-bw*.46,-6,-bw*.36,-2.6,1.7,s1);arm(bw*.46,-6,bw*.36,-2.6,1.7,s2);hnd(-bw*.18+lr,-2);hnd(bw*.18+lr,-2)}else{arm(-bw*.47,-6,-bw*.45,-2,1.7,s1);arm(bw*.47,-6,bw*.45,-2,1.7,s2)}}
 else if(pose==1){const a=.6+R()*1.2;arm(-bw*.44,-6.4,-bw*.7-a*.4,-11,1.7,s1);arm(-bw*.7-a*.4,-11,-bw*.62,-15-a*.5,1.4,s1);hnd(-bw*.62,-15.8-a*.5);arm(bw*.44,-6.4,bw*.7+a*.4,-11,1.7,s2);arm(bw*.7+a*.4,-11,bw*.62,-15.4,1.4,s2);hnd(bw*.62,-16.2)}
 else if(pose==3){arm(-bw*.46,-6,-.9+lr*2,-6,1.6,s1);arm(bw*.46,-6,.9+lr*2,-6,1.6,s2);hnd(-.5+lr*2.2,-6.4);hnd(.5+lr*2.2,-6.4)}
 else if(pose==4){arm(-bw*.46,-6,-bw*.4,-2.6,1.7,s1);arm(bw*.44,-6.4,bw*.66,-11,1.7,s2);arm(bw*.66,-11,bw*.5,-14.8,1.4,s2);hnd(bw*.5,-15.6)}
 const hy=-10-hg*.4,hx0=lr*.45;x.fillStyle=dk(sk,.74);x.fillRect(-.8+hx0*.6,-8.8,1.6,1.7);
 if(scf&&pose!=2)for(let i=0;i<4;i++){x.fillStyle=i%2?c2:c1;x.fillRect(-2.1+i*1.05,-8.5,1.06,1.35)}
 const gh=x.createRadialGradient(hx0-.8,hy-.7,.3,hx0,hy,2.7);gh.addColorStop(0,dk(sk,1.08));gh.addColorStop(.6,sk);gh.addColorStop(1,dk(sk,.66));x.fillStyle=gh;x.beginPath();x.ellipse(hx0,hy,2.02,2.45,0,0,7);x.fill();
 if(!by){x.fillStyle='rgba(30,16,10,.8)';if(lr){x.fillRect(hx0+lr*1.05-.2,hy-.25,.42,.5);x.fillStyle=dk(sk,.85);x.beginPath();x.arc(hx0+lr*2,hy+.3,.42,0,7);x.fill()}else{x.fillRect(-1,hy-.25,.46,.5);x.fillRect(.56,hy-.25,.46,.5);x.fillStyle=dk(sk,.78);x.fillRect(-.16,hy+.15,.36,.65)}if(up){x.fillStyle='#5a1f1c';x.beginPath();x.ellipse(hx0+lr*1.1,hy+1.3,.62,.5,0,0,7);x.fill()}else{x.fillStyle='rgba(120,50,40,.7)';x.fillRect(hx0+lr*1.1-.5,hy+1.2,1,.28)}}
 const gr=x.createLinearGradient(-2,hy-2.6,2,hy);gr.addColorStop(0,dk(hr,1.5));gr.addColorStop(1,dk(hr,.75));x.fillStyle=cap?G(-2,2,R()<.6?c1:'#222633'):gr;
 if(cap){x.beginPath();x.arc(hx0,hy-.5,2.2,Math.PI,0);x.fill();if(!by)x.fillRect(hx0+(lr?lr*1.2-1.1:-1.7),hy-.75,lr?2.6:3.4,.6)}
 else if(by){x.beginPath();x.ellipse(0,hy-.15,2.15,hs==1?3:2.4,0,0,7);x.fill()}
 else if(hs!=4||lr){x.beginPath();x.ellipse(hx0-lr*.35,hy-.75,2.15,1.95,0,Math.PI*(lr>0?.72:.98),Math.PI*(lr<0?2.28:2.02));x.closePath();x.fill();if(hs==1){x.fillRect(hx0-2.2,hy-.9,.95,3.4);if(!lr)x.fillRect(hx0+1.25,hy-.9,.95,3.4)}}
 if(pose==2){const w=bw+5;for(let i=0;i<8;i++){x.fillStyle=G(-w/2,w/2,i%2?c2:c1);x.fillRect(-w/2+i*w/8,-15.7+Math.sin(i*.9+v)*.35,w/8+.05,2.5)}arm(-bw*.44,-6.6,-w/2+.8,-14,1.6,s1);arm(bw*.44,-6.6,w/2-.8,-14,1.6,s2);hnd(-w/2+.7,-14.4);hnd(w/2-.7,-14.4)}})}
function flag(x,y,a,b,s,i,t){g.strokeStyle='#cfd3da';g.lineWidth=1.1;g.beginPath();g.moveTo(x,y);g.lineTo(x+2.5*s,y-27*s);g.stroke();for(let k=0;k<14;k++){const u=k/14,f=u*6.5+i*1.7-t,w=Math.sin(f)*(1+u*2.2),xx=x+2.5*s+u*26*s,yy=y-27*s+w,l=Math.cos(f);g.fillStyle=(i%3==0?(k<5||k>8):i%3==1?k<7:true)?a:b;g.fillRect(xx,yy,26*s/14+.3,15*s);if(i%3==2){g.fillStyle=b;g.fillRect(xx,yy+5*s,26*s/14+.3,5*s)}g.fillStyle=l>0?'rgba(255,255,255,'+(l*.2).toFixed(2)+')':'rgba(0,0,10,'+(-l*.34).toFixed(2)+')';g.fillRect(xx,yy,26*s/14+.3,15*s)}}
/* tribuner */
const AK={left:0,right:1,top:2,bottom:3},side=(k)=>{const v=k<2,sg=k==0||k==2?-1:1,b0=[BX0,BX1,BY0,BY1][k];return{v,sg,L0:v?BY0-DP[2]:BX0,L1:v?BY1+DP[3]:BX1,dp:DP[k],XY:(l,c)=>v?[b0+sg*c,l]:[l,b0+sg*c]}};
const etager=(k)=>(SPC.tr[k]>=3?[.44,.86]:SPC.tr[k]==2?[.5]:[]).map(f=>f*DP[k]);
const hj=()=>{const t=(STAD[SI]||STAD[0]).team;return t&&t==TM[1][0]&&t!=TM[0][0]?1:0};
function iUde(k,l){const av=(STAD[SI]||STAD[0]).away||['bottom',.5,1];if(AK[av[0]]!=k)return false;const a=k<2?BY0:BX0,b=k<2?BY1:BX1,q=(l-a)/(b-a);return q>=av[1]&&q<=av[2]}
// s: 0 rolig, 1 hjemmeholdet jubler, 2 udeholdet jubler. f: to skiftende billeder
function mal(r,s,f){const st=STAD[SI]||STAD[0],H=hj(),hm=TM[H][1],SX=7.9,rx1=r.x+r.w,ry1=r.y+r.h;setSpec(st);g.fillStyle='#0d1117';g.fillRect(r.x,r.y,r.w,r.h);
 g.save();g.beginPath();olV(DP);g.rect(BX0,BY0,BX1-BX0,BY1-BY0);g.clip('evenodd');
 for(let k=0;k<4;k++){const{v:vert,sg,L0,L1,dp,XY}=side(k),dir='rlfb'[k],RD=vert?7.5:8.4,bar=(c0,c1,col,l0,l1)=>{const a=XY(l0==null?L0:l0,c0),b=XY(l1==null?L1:l1,c1);g.fillStyle=col;g.fillRect(Math.min(a[0],b[0]),Math.min(a[1],b[1]),Math.abs(b[0]-a[0]),Math.abs(b[1]-a[1]))},lin=(c0,c1,a0,a1)=>{const a=XY(0,c0),b=XY(0,c1),q=vert?g.createLinearGradient(a[0],0,b[0],0):g.createLinearGradient(0,a[1],0,b[1]);q.addColorStop(0,a0);q.addColorStop(1,a1);return q};
  {const p=XY(L0,0),q=XY(L1,dp);if(Math.max(p[0],q[0])<r.x-20||Math.min(p[0],q[0])>rx1+20||Math.max(p[1],q[1])<r.y-24||Math.min(p[1],q[1])>ry1+24)continue}
  bar(0,dp,lin(0,dp,'#5a5e67','#31353d'));const fr=etager(k),rows=[];for(let c=12;c<dp;c+=RD)if(fr.findIndex(q=>c>q-3&&c<q+9)<0)rows.push(c);
  const gang=l=>(((l-(vert?T:0))%94+94)%94)<10,vom=(l,c)=>{const m=((l-(vert?T:0)-52)%188+188)%188,q=fr[0]||dp*.5;return m<19&&c>q+8&&c<q+27};
  for(const c of rows)bar(c-RD*.5,c+RD*.5,vert||sg>0?lin(c-RD*.5,c+RD*.5,'rgba(255,255,255,.10)','rgba(0,0,0,.38)'):lin(c-RD*.5,c+RD*.5,'rgba(0,0,0,.38)','rgba(255,255,255,.10)'));
  const l0=Math.max(L0,(vert?r.y:r.x)-14),l1=Math.min(L1,(vert?ry1:rx1)+26),O=[];
  for(let ri=0;ri<rows.length;ri++){const c=rows[ri];for(let i=Math.floor((l0-L0)/SX);i<(l1-L0)/SX;i++){const l=L0+i*SX+(ri%2?SX/2:0),[x,y]=XY(l,c);if(x<r.x-14||x>rx1+14||y<r.y-6||y>ry1+26)continue;if(gang(l)){O.push([y,0,x,y]);continue}if(vom(l,c))continue;const q=rs((Math.abs(i)*7919+ri*104729+k*999983)%2147483000+11);q();O.push([y,1,x,y,q(),q(),q(),iUde(k,l)?1-H:H])}}
  O.sort((a,b)=>a[0]-b[0]);
  for(const e of O){const x=e[2],y=e[3];if(!e[1]){g.fillStyle='#a3a7ae';g.fillRect(x-4.7,y-4.6,9.4,9.2);g.fillStyle='rgba(0,0,0,.28)';if(vert){g.fillRect(x-4.7,y-4.6,1.4,9.2);g.fillStyle='rgba(255,214,60,.75)';g.fillRect(x+3.6,y-4.6,.8,9.2)}else{g.fillRect(x-4.7,y+2.6,9.4,1.6);g.fillStyle='rgba(255,214,60,.75)';g.fillRect(x-4.7,y-4.4,9.4,.8)}continue}
   const u=e[4],u2=e[5],u3=e[6],tm=e[7],sc=tm!=H?'#7d828c':hm;g.fillStyle=dk(sc,.5);g.beginPath();g.rect(x-3.3,y-3.4,6.6,5.6);g.fill();g.fillStyle=dk(sc,.92);g.beginPath();g.rect(x-3.1,y-3.8,6.2,3);g.fill();if(u<.045)continue;
   const glad=s&&s-1==tm,trist=s&&!glad;let pose=glad?(u2<.52?1:u2<.68?2:u2<.86?4:3):trist?0:(u2<.02?1:u2<.045?2:u2<.14?3:0),ju=0;if(glad)ju=f?u3*3:(1-u3)*3;else if(!trist&&f){if(pose==3)pose=0;else if(u3<.06)pose=3;ju=u3>.86?.6:0}
   g.drawImage(tilsk(tm,Math.floor(u*997)%28,pose,dir),x-TW/2,y-THH+3.4-ju,TW,THH)}
  for(const q of fr){for(let i=0;i<7;i++)bar(q-3-i*2.1,q-3,'rgba(0,0,8,.1)');bar(q-3,q+7,'#d4d8df');bar(q-3,q-1.6,'#7e8590');bar(q-1,q+4.6,'#0c1230');bar(q+7,q+8.2,'#f4f6f9');
   const nv=String(st.team&&SPC.tx[k]||TM[H][0]).toUpperCase();g.font='bold 4.6px Arial,sans-serif';g.textBaseline='middle';g.textAlign='center';for(let l=Math.floor(l0/84)*84;l<l1+60;l+=84){const p=XY(l,q+1.9);g.save();g.translate(p[0],p[1]);if(vert)g.rotate(k?Math.PI/2:-Math.PI/2);g.fillStyle=l%168?'#ffe27a':'#ffffff';g.fillText(l%168?nv:'KOM SÅ!',0,.2);g.restore()}
   if(q===fr[0])for(let l=(vert?T:0)+52-188*3;l<L1;l+=188){if(l<l0-24||l>l1+20||l<L0+6)continue;const p=XY(l,q+9),e=XY(l+18,q+26),x=Math.min(p[0],e[0]),y=Math.min(p[1],e[1]),w=Math.abs(e[0]-p[0]),h=Math.abs(e[1]-p[1]);g.fillStyle='#b9bdc5';g.fillRect(x-1.8,y-1.8,w+3.6,h+3.6);const gr=vert?g.createLinearGradient(x,0,x+w,0):g.createLinearGradient(0,y,0,y+h);gr.addColorStop(0,k==0?'#07080c':'#2b2f38');gr.addColorStop(1,k==0?'#3a3f4a':'#07080c');g.fillStyle=gr;g.fillRect(x,y,w,h)}}
  // mur, glas og gelænder forrest
  bar(0,5,'#c9cdd5');bar(0,1.4,'#8b919c');bar(4,5,'#f6f7f9');bar(5,8.4,'rgba(170,215,240,.35)');bar(8.4,9.4,'#f2f4f7');bar(0,dp,lin(dp*.2,dp,'rgba(0,4,20,0)','rgba(0,4,20,.42)'))}
 g.restore();tag(st)}
function tag(st){const rc=SPC.rc,ci=DP.map((v,k)=>v*(1-rc[k])),ud=DP.map(v=>v+6);g.save();for(let i=0;i<7;i++){g.strokeStyle='rgba(0,2,14,.085)';g.lineWidth=2+i*4;g.beginPath();olV(ci.map(v=>Math.max(0,v-1)));g.stroke()}
 g.beginPath();olV(ud);olV(ci);g.fillStyle='#b9c0ca';g.fill('evenodd');g.clip('evenodd');if(st.rf&&st.rf.f&&st.rf.f!=RF0.f){g.fillStyle=st.rf.f;g.fill('evenodd')}
 g.strokeStyle='rgba(60,70,88,.30)';g.lineWidth=1;sideRibs(0,0,7.5,ci,ud);g.strokeStyle='rgba(255,255,255,.4)';g.lineWidth=.8;g.save();g.translate(1.3,1.3);sideRibs(0,0,7.5,ci,ud);g.restore();
 g.strokeStyle='rgba(214,234,246,.7)';g.lineWidth=16;g.beginPath();olV(ci);g.stroke();for(let i=0;i<7;i++){g.strokeStyle='rgba(20,28,48,.07)';g.lineWidth=5+i*6;g.beginPath();olV(ud);g.stroke()}
 g.strokeStyle='rgba(25,32,48,.35)';g.lineWidth=5;g.save();g.translate(2,2.6);sideRibs(0,0,64,ci,ud);g.restore();g.strokeStyle='#eef1f5';g.lineWidth=3.2;sideRibs(0,0,64,ci,ud);g.strokeStyle='#9aa3b1';g.lineWidth=.9;sideRibs(0,0,64,ci,ud);g.restore();
 g.save();for(const[w,c,d]of[[5,'rgba(0,0,0,.45)',1.5],[3.4,'#ffffff',0],[1,'#98a1af',1.4]]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();olV(ci.map(v=>v-d));g.stroke()}g.strokeStyle='#e6e9ee';g.lineWidth=4;g.beginPath();olV(ud);g.stroke();g.restore()}
let FL=[],TIL=new Map(),FG=[];
function ny(){const st=STAD[SI]||STAD[0],key=[SI,TM[0][0],TM[1][0],TM[0][1],TM[1][1],skala().toFixed(2)].join('|');if(key===KEY)return;KEY=key;TCA={};TIL=new Map();ANN=null;BNK=null;setSpec(st);
 const x0=BX0-DP[0]-8,x1=BX1+DP[1]+8,y0=BY0-DP[2]-8,y1=BY1+DP[3]+8;FL=[];const del=(a,b,m,f)=>{const n=Math.ceil((b-a)/m);for(let i=0;i<n;i++)f(a+(b-a)*i/n,(b-a)/n)};
 del(x0,x1,230,(x,w)=>{FL.push({x,y:y0,w,h:BY0-y0});FL.push({x,y:BY1,w,h:y1-BY1})});del(BY0,BY1,230,(y,h)=>{FL.push({x:x0,y,w:BX0-x0,h});FL.push({x:BX1,y,w:x1-BX1,h})});FL.forEach((q,i)=>q.i=i);
 FG=[];const R=rs(4711);for(let k=0;k<4;k++){const q=side(k);for(let i=0;i<13;i++){const l=q.L0+(i+.5)*(q.L1-q.L0)/13+R()*30,c=14+R()*q.dp*(1-SPC.rc[k])*.5,p=q.XY(l,c);FG.push([p[0],p[1],iUde(k,l)?1-hj():hj(),.7+R()*.4,i])}}}
function stands(){ny();const f=S.cheer||[0,0],cf=S.cf||0,s=f[0]>0?1:f[1]>0?2:0,ph=s?(cf>>3)&1:(cf>>6)&1,vw=VW/ZM,vh=VH/ZM,k=skala(),t0=performance.now();let nye=0;
 const inde=q=>q.x<cx+vw&&q.x+q.w>cx&&q.y<cam+vh&&q.y+q.h>cam,hent=(q,s,ph,maa)=>{const key=q.i+'|'+s+ph;let c=TIL.get(key);if(c){TIL.delete(key);TIL.set(key,c);return c}if(!maa)return null;nye++;if(TIL.size>=72)TIL.delete(TIL.keys().next().value);c=lav(q.w,q.h,k,()=>{g.translate(-q.x,-q.y);mal(q,s,ph)});TIL.set(key,c);return c};
 const maa=()=>!nye||performance.now()-t0<7;
 for(const q of FL){if(!inde(q))continue;const c=hent(q,s,ph,maa())||hent(q,s,1-ph)||hent(q,0,0)||hent(q,0,1);if(c)g.drawImage(c,q.x,q.y,q.w+.4,q.h+.4);else{g.fillStyle=dk(TM[hj()][1],.4);g.fillRect(q.x,q.y,q.w+.4,q.h+.4)}}
 // felterne lige uden for billedet gøres klar på forhånd
 if(!nye&&!(cf&3))for(const q of FL)if(q.x<cx+vw+160&&q.x+q.w>cx-160&&q.y<cam+vh+200&&q.y+q.h>cam-200&&!TIL.has(q.i+'|0'+ph)){hent(q,0,ph,1);break}
 if(s)for(const q of FG)if(q[2]==s-1&&q[0]>cx-40&&q[0]<cx+vw+10&&q[1]>cam-4&&q[1]<cam+vh+40)flag(q[0],q[1],TM[s-1][1],TM[s-1][2]==TM[s-1][1]?'#ffffff':TM[s-1][2],q[3],q[4],cf*.13)}
/* mål */
function maske(a,b,c,d,nu,nv,sag,al,wv,dd){const P=(u,v)=>{if(u>1)u=1;const s=Math.sin(u*Math.PI*(nu>12?6:1))*.5+.5;return wv((a[0]*(1-u)+b[0]*u)*(1-v)+(d[0]*(1-u)+c[0]*u)*v,(a[1]*(1-u)+b[1]*u)*(1-v)+(d[1]*(1-u)+c[1]*u)*v+Math.sin(v*Math.PI)*sag*(.6+.4*s),dd(u,v))},Q=[];
 for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){const o=j%2?.5:0;Q.push([P((i+o)/nu,j/nv),P((i+o+.28)/nu,(j+.34)/nv),P((i+o+.72)/nu,(j+.34)/nv),P((i+o+1)/nu,j/nv),P((i+o+.5)/nu,(j+1)/nv)])}
 for(const[ox,oy,col,w]of[[.7,.8,'rgba(0,10,0,.28)',.55],[0,0,'rgba(255,255,255,'+al+')',.62]]){g.strokeStyle=col;g.lineWidth=w;g.beginPath();for(const[p,q,r,e,z]of Q){g.moveTo(p[0]+ox,p[1]+oy);g.lineTo(q[0]+ox,q[1]+oy);g.lineTo(r[0]+ox,r[1]+oy);g.lineTo(e[0]+ox,e[1]+oy);g.moveTo((q[0]+r[0])/2+ox,q[1]+oy);g.lineTo(z[0]+ox,z[1]+oy)}g.stroke()}}
function roer(x0,y0,x1,y1,w){const dx=x1-x0,dy=y1-y0,m=Math.hypot(dx,dy)||1,nx=-dy/m,ny=dx/m,gr=g.createLinearGradient(x0+nx*w/2,y0+ny*w/2,x0-nx*w/2,y0-ny*w/2),fl=nx+ny>0;gr.addColorStop(fl?1:0,'#ffffff');gr.addColorStop(fl?.62:.38,'#f4f6f8');gr.addColorStop(fl?.2:.8,'#a9b1bc');gr.addColorStop(fl?0:1,'#737c8a');g.strokeStyle=gr;g.lineWidth=w;g.lineCap='round';g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);g.stroke()}
function maalDel(gy,od,top){const{F1,B0,B1,xl,xr,wv}=netGeo(gy,od);g.save();
 if(!top){g.fillStyle='rgba(0,14,0,.13)';g.beginPath();g.moveTo(GX0,gy);g.lineTo(GX1,gy);g.lineTo(GX1+26,gy+11);g.lineTo(GX0+26,gy+11);g.fill();g.strokeStyle='rgba(0,14,0,.26)';g.lineWidth=3;g.beginPath();g.moveTo(GX0,gy);g.lineTo(GX0+26,gy+11);g.lineTo(GX1+26,gy+11);g.lineTo(GX1,gy);g.stroke();
  g.fillStyle='rgba(8,20,10,.24)';g.fillRect(xl,B1,xr-xl,B0-B1);maske([xl,B0],[xr,B0],[xr,B1],[xl,B1],44,8,1.5,.62,wv,()=>1);maske([GX0,gy],[xl,B0],[xl,B1],[GX0,F1],5,9,1,.55,wv,u=>u);maske([GX1,gy],[xr,B0],[xr,B1],[GX1,F1],5,9,1,.55,wv,u=>u);
  roer(xl,B0,xr,B0,1.8);roer(GX0,gy,xl,B0,1.8);roer(GX1,gy,xr,B0,1.8);roer(xl,B0,xl,B1,1.7);roer(xr,B0,xr,B1,1.7)}
 else{g.fillStyle='rgba(255,255,255,.05)';g.beginPath();g.moveTo(GX0,F1);g.lineTo(GX1,F1);g.lineTo(xr,B1);g.lineTo(xl,B1);g.fill();maske([GX0,F1],[GX1,F1],[xr,B1],[xl,B1],44,5,3,.72,wv,(u,v)=>v);roer(xl,B1,xr,B1,1.6);roer(GX0,F1,xl,B1,1.6);roer(GX1,F1,xr,B1,1.6);
  for(const x of[GX0,GX1]){g.fillStyle='rgba(0,14,0,.45)';g.beginPath();g.ellipse(x+1.2,gy+.8,4.4,2,0,0,7);g.fill()}roer(GX0,gy,GX0,F1,4.4);roer(GX1,gy,GX1,F1,4.4);roer(GX0,F1,GX1,F1,4.4)}g.restore()}
let MC={},MK=0;function maal(gy,od,top){if(gy-70>cam+VH/ZM||gy+44<cam)return;if(S.nw&&S.nw.y==gy&&S.cf-S.nw.t<110){maalDel(gy,od,top);return}const k=Math.min(2.4,RS*ZM0*1.1),x0=GX0-10,y0=gy-64,w=GX1-GX0+52,h=108;if(k!=MK){MC={};MK=k}const c=MC[od+'|'+top]||(MC[od+'|'+top]=lav(w,h,k,()=>{g.translate(-x0,-y0);maalDel(gy,od,top)}));g.drawImage(c,x0,y0,w,h)}
/* LED-bander */
let ANN=null;const BH=14;
function annoncer(){const st=STAD[SI]||STAD[0],h=TM[hj()],kort=h[0].toUpperCase(),mk=c=>lys(c)?'#111318':'#ffffff',k=Math.min(2.4,RS*ZM0*1.1);let b=h[2]==h[1]?'#ffffff':h[2];if(sat(b)<30&&sat(h[1])<30)b='#c8102e';
 const L=[['VI ER '+kort,h[1],mk(h[1])],['SENSIBLE FODBOLD','#0b2bd6','#ffe600'],['KOM SÅ '+kort,b,sat(h[1])>60&&lys(b)?h[1]:mk(b)],['KÆMP FOR HINANDEN','#0a0d1c','#5fe0ff'],[String(st.n||'').toUpperCase(),'#ffb400','#1a1000']];
 ANN=L.map(a=>({rgb:rgbOf(a[1]).join(','),l:lumOf(a[1]),c:lav(200,BH,k,x=>{const w=200,h2=BH;x.fillStyle=a[1];x.fillRect(0,0,w,h2);const gr=x.createLinearGradient(0,0,0,h2);gr.addColorStop(0,'rgba(255,255,255,.3)');gr.addColorStop(.4,'rgba(255,255,255,0)');gr.addColorStop(1,'rgba(0,0,0,.28)');x.fillStyle=gr;x.fillRect(0,0,w,h2);x.font='900 10px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillStyle=a[2];x.shadowColor=a[2];x.shadowBlur=5;x.fillText(a[0],100,BH/2+.7,184);x.shadowBlur=0;x.fillStyle='rgba(0,0,0,.15)';for(let q=0;q<w;q+=1.5)x.fillRect(q,0,.45,h2);for(let q=0;q<h2;q+=1.5)x.fillRect(0,q,w,.45);x.fillStyle='#e9edf3';x.fillRect(0,0,w,1)})}));
 for(const a of ANN)a.s=lav(64,64,1,x=>{const G=x.createRadialGradient(32,32,0,32,32,32);G.addColorStop(0,'rgba('+a.rgb+',.5)');G.addColorStop(1,'rgba('+a.rgb+',0)');x.fillStyle=G;x.fillRect(0,0,64,64)})}
const FELT=(()=>{const L=[],my=(T+B)/2,del=(a,b,n,f)=>{for(let i=0;i<n;i++)f(a+(b-a)*i/n,(b-a)/n-1,i)};del(0,W,5,(x,l,i)=>{L.push([x+l/2,T-MT+9,l,0,0,1,i]);L.push([x+l/2,B+MB-9,l,0,0,-1,i+3])});del(T,my-156,2,(y,l,i)=>L.push([-MX+9,y+l/2,l,-1,1,0,i+1]));del(my+156,B,2,(y,l,i)=>L.push([-MX+9,y+l/2,l,-1,1,0,i+3]));del(T,B,6,(y,l,i)=>L.push([W+MX-9,y+l/2,l,1,-1,0,i+2]));return L})();
function led(over){if(!ANN)annoncer();const cf=S.cf||0,p=Math.floor(cf/540),q=cf%540,vw=VW/ZM,vh=VH/ZM;for(const[x,y,l,ro,dx,dy,i]of FELT){const hx2=ro?60:l/2+20,hy=ro?l/2+20:60;if(x+hx2<cx||x-hx2>cx+vw||y+hy<cam||y-hy>cam+vh)continue;
  const a=ANN[(i+p)%5],b=q>510?ANN[(i+p+1)%5]:null,m=b?(q-510)/30:0;
  if(!over){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=NIGHT?.5:.18;const w=ro?104:l*1.25,h=ro?l*1.25:104;g.drawImage((m>.5?b:a).s,x+dx*20-w/2,y+dy*20-h/2,w,h);g.restore();g.fillStyle='rgba(0,0,0,.4)';ro?g.fillRect(x-BH/2+2,y-l/2+3,BH,l):g.fillRect(x-l/2+2,y-BH/2+3,l,BH)}
  g.save();g.translate(x,y);if(ro)g.rotate(ro*Math.PI/2);const ga=over?.8:1;g.globalAlpha=ga;g.drawImage(a.c,-l/2,-BH/2,l,BH);if(b){g.globalAlpha=ga*m;g.drawImage(b.c,-l/2,-BH/2,l,BH)}g.restore()}}
/* udskiftningsbænke */
let BNK=null;function baenke(){const my=(T+B)/2,X=-MX-48,Y=my-150;if(cx>0||Y>cam+VH/ZM||Y+300<cam)return;if(!BNK)BNK=lav(90,300,skala(),()=>{g.translate(-X,-Y);const st=STAD[SI]||STAD[0];
  g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=1.5;g.setLineDash([5,4]);g.beginPath();g.moveTo(-6,my-146);g.lineTo(-MX+3,my-146);g.moveTo(-6,my-146);g.lineTo(-6,my-5);g.lineTo(-MX+3,my-5);g.moveTo(-MX+3,my+5);g.lineTo(-6,my+5);g.lineTo(-6,my+146);g.lineTo(-MX+3,my+146);g.stroke();g.setLineDash([]);
  for(const t of[0,1]){const y0=t?my-142:my+6,h=136,x0=-MX-40,w=42,c=TM[t][1];g.fillStyle='rgba(0,0,0,.35)';g.fillRect(x0+3,y0+4,w,h);const gr=g.createLinearGradient(x0,0,x0+w,0);gr.addColorStop(0,'#15181f');gr.addColorStop(1,'#3a404c');g.fillStyle=gr;g.fillRect(x0,y0,w,h);
   for(let k=0;k<9;k++){const y=y0+13+k*14.2;g.fillStyle=dk(c,.55);g.fillRect(x0+18,y-9,11,11.5);g.fillStyle=dk(c,.95);g.fillRect(x0+18,y-9,4,11.5);if(k<8)g.drawImage(tilsk(t,40+k*7+t*3,0,'r',k<6?(lys(c)?'#26407a':'#e8eaee'):'#1b2030'),x0+15,y-THH+4,TW,THH)}
   const gl=g.createLinearGradient(x0,0,x0+24,0);gl.addColorStop(0,'rgba(205,228,245,.75)');gl.addColorStop(1,'rgba(205,228,245,.22)');g.fillStyle=gl;g.fillRect(x0,y0,22,h);g.strokeStyle='#eef1f5';g.lineWidth=1.4;for(let k=0;k<5;k++){g.beginPath();g.moveTo(x0,y0+h*k/4);g.lineTo(x0+22,y0+h*k/4);g.stroke()}g.fillStyle=c;g.fillRect(x0,y0-1.5,w,3);g.fillRect(x0,y0+h-1.5,w,3);g.fillStyle='#fff';g.fillRect(x0+21,y0,1.4,h)}});g.drawImage(BNK,X,Y,90,300)}
/* bold: 12 femkanter på en kugle, der drejer med den vej, bolden faktisk ruller */
const V=(()=>{const f=(1+Math.sqrt(5))/2,m=Math.hypot(1,f),v=[];for(const a of[-1,1])for(const b of[-f,f])v.push([0,a,b],[a,b,0],[b,0,a]);return v.map(q=>q.map(z=>z/m))})();let BC=null,BX=null,BI=null,BP=null;
function rul(b){if(BP){const dx=b.x-BP[0],dy=b.y-BP[1],d=Math.hypot(dx,dy);if(d>.02&&d<60){const a=Math.min(.42,d*.13),ux=-dy/d,uy=dx/d,c=Math.cos(a),s=Math.sin(a);for(const p of V){const k=(p[0]*ux+p[1]*uy)*(1-c),X=p[0]*c+uy*p[2]*s+ux*k,Y=p[1]*c-ux*p[2]*s+uy*k,Z=p[2]*c+(ux*p[1]-uy*p[0])*s,m=Math.hypot(X,Y,Z);p[0]=X/m;p[1]=Y/m;p[2]=Z/m}}}BP=[b.x,b.y]}
function kugle(x0,y0,R){const S2=RS*ZM*1.25,n=Math.min(96,Math.ceil(R*2*S2)+4);if(!BC||BC.width!=n){BC=document.createElement('canvas');BC.width=BC.height=n;BX=BC.getContext('2d');BI=BX.createImageData(n,n)}if(!BI||!BI.data)return;const D=BI.data;D.fill(0);
 for(let j=0;j<n;j++)for(let i=0;i<n;i++){const u=(i+.5-n/2)/(R*S2),w=(j+.5-n/2)/(R*S2),r=u*u+w*w,al=Math.min(1,(1-Math.sqrt(r))*R*S2+.5);if(al<=0)continue;const z=Math.sqrt(Math.max(0,1-r)),o=(j*n+i)*4;let b1=-1,b2=-1,b3=-1;for(const p of V){const d=p[0]*u+p[1]*w+p[2]*z;if(d>b1){b3=b2;b2=b1;b1=d}else if(d>b2){b3=b2;b2=d}else if(d>b3)b3=d}
  const pe=b1>.88?Math.min(1,Math.max(0,(1.258-b2-b3)/.05)):0,sm=pe?1:.74+.26*Math.min(1,Math.abs(b1-b2)/.03),lt=.44+.66*Math.max(0,-.42*u-.62*w+.66*z)-.1*Math.max(0,w),sp=Math.pow(Math.max(0,-.25*u-.38*w+.89*z),26)*70;D[o]=(247*(1-pe)+22*pe)*sm*lt+sp;D[o+1]=(248*(1-pe)+26*pe)*sm*lt+sp;D[o+2]=(251*(1-pe)+44*pe)*sm*lt+sp;D[o+3]=255*al}
 BX.putImageData(BI,0,0);g.drawImage(BC,x0-n/S2/2,y0-n/S2/2,n/S2,n/S2)}
let BS=null;function boldskygge(){const b=ball,h=Math.min(Math.max(b.z,0),90),s=1+h/60;if(!BS)BS=lav(64,64,1,x=>{const G=x.createRadialGradient(32,32,0,32,32,32);G.addColorStop(0,'rgba(0,14,0,1)');G.addColorStop(.5,'rgba(0,14,0,.7)');G.addColorStop(1,'rgba(0,14,0,0)');x.fillStyle=G;x.fillRect(0,0,64,64)});
 g.save();g.globalAlpha=.5/(1+h/38);g.drawImage(BS,b.x+h*.42+1.4-6.6*s,b.y+h*.12+.4-3.6*s,13.2*s,7.2*s);g.restore();
 // diskret ring, hvor en høj bold lander
 if(h>28&&!b.owner){const t=(b.vz+Math.sqrt(b.vz*b.vz+.24*b.z))/.12;g.strokeStyle='rgba(255,255,255,.3)';g.lineWidth=1.2;g.beginPath();g.ellipse(b.x+b.vx*t*.93,b.y+b.vy*t*.93,7,3.5,0,0,7);g.stroke()}}
/* sol: blød skygge fra taget, bages ned i græsset */
const iSkygge=(x,y)=>y<T+26||x<74;
function solBag(x){x.save();x.globalCompositeOperation='soft-light';x.fillStyle='rgba(255,222,140,.3)';x.fillRect(-MX,-MT,W+2*MX,LEN+MT+MB);x.restore();for(let i=0;i<10;i++){const q=i*2;x.fillStyle='rgba(3,18,24,.017)';x.beginPath();x.moveTo(-MX,-MT);x.lineTo(W+MX,-MT);x.lineTo(W+MX,8+q);x.lineTo(150+q,24+q);x.lineTo(88+q,96+q);x.lineTo(58+q,LEN+MB);x.lineTo(-MX,LEN+MB);x.fill()}}
/* trænere og linjedommere */
let FO=null;function folk(){const cf=S.cf||0,my=(T+B)/2;if(!FO||FO.k!==KEY+TM[1][0]){const C=(n,t,sh,i,fo=FIG.folkFor(n,i,''))=>({id:'F'+n+i+t,fo,sk:'rgb('+FIG.FOLK[fo].sk.join(',')+')',t,sl:t,ls:t,sh,bu:sh,so:sh,bt:FIG.BOOT[1]}),lt=TM[2][1],lj=(i)=>{const c=C('Linjedommer',lt,'#111318',i);c.bu=0;c.ls=0;c.id+='x';c.so='#111318';return c};
  const mk=(c)=>lys(c)||sat(c)<30?'#1b2030':dk(c,.62);FO={k:KEY+TM[1][0],t:[0,1].map(t=>({t,x:-23,y:t?my-60:my+60,ty:t?my-60:my+60,C:C('Træner'+TM[t][0],t?mk(TM[1][1]):'#1b2030','#15181f',t),n:t*70+20,p:0})),l:[{x:W+11,y:T+300,a:T+8,b:my-6,s:1},{x:-13,y:B-300,a:my+6,b:B-8,s:-1}]};FO.l.forEach((q,i)=>{q.C=lj(i);q.ph=0;q.v=0});FO.cf=cf}
 const dt=clamp(cf-FO.cf,0,4);FO.cf=cf;const L=[],R=FIG.runPose,W0=(o)=>Object.assign(R(0,0),o),vw=VW/ZM,ude=o=>o.x<cx-30||o.x>cx+vw+30||o.y<cam-10||o.y>cam+VH/ZM+50,sk=(o)=>{g.fillStyle='rgba(0,0,0,.28)';g.beginPath();g.ellipse(o.x+1,o.y,7,3.2,0,0,7);g.fill()};
 for(const q of FO.t){q.n-=dt;if(q.n<=0){q.p=[0,1,2,3,4,0,1][Math.floor(Math.random()*7)];q.n=110+Math.random()*170;if(q.p==3)q.ty=(q.t?my-132:my+20)+Math.random()*112}const d=q.ty-q.y,gaar=q.p==3&&Math.abs(d)>2;if(gaar)q.y+=Math.sign(d)*Math.min(Math.abs(d),.75*dt);if(ude(q))continue;
  const gl=S.cheer&&S.cheer[q.t]>0,tr=S.cheer&&S.cheer[1-q.t]>0,f=(cf>>2)%14,a=Math.round(Math.atan2(ball.y-q.y,ball.x-q.x)/(Math.PI/8));let K,dir=((a+16)%16);
  if(gl)K=['cj'+f,()=>FIG.jubel(2,f/14)];else if(tr)K=['ct',()=>W0({aL:{s:120,e:140,ab:40},aR:{s:120,e:140,ab:40}})];else if(gaar){const r=(cf>>2)%10;dir=d>0?4:12;K=['cg'+r,()=>R(r/10,.45)]}
  else if(q.p==1)K=['c1',()=>W0({aR:{s:88,e:6,ab:8},aL:{s:14,e:70,ab:26}})];else if(q.p==2){const r=(cf>>2)%7;K=['c2'+r,()=>FIG.jubel(5,r/14)]}else if(q.p==4){const r=(cf>>4)%2;K=['c4'+r,()=>W0({aR:{s:60+r*18,e:44,ab:46},aL:{s:60+r*18,e:44,ab:46}})]}else K=['c0',()=>W0({aL:{s:16,e:98,ab:16,a2:-46},aR:{s:16,e:98,ab:16,a2:-46}})];
  L.push({y:q.y,tg(){sk(q);FIG.billede(q.C,K[0],dir,K[1],q.x,q.y)}})}
 // linjedommeren følger næstsidste forsvarer eller bolden
 FO.l.forEach((q,i)=>{const t=i?0:1,yy=P.filter(p=>p.t==t).map(p=>p.y).sort((a,b)=>i?b-a:a-b)[1],mv=clamp(i?Math.max(yy==null?my:yy,ball.y):Math.min(yy==null?my:yy,ball.y),q.a,q.b)-q.y,v=clamp(mv*.12,-2.7,2.7);q.v+=(v-q.v)*Math.min(1,.2*dt);q.y+=q.v*dt;q.ph+=Math.abs(q.v)*dt*.032;if(ude(q))return;
  const am=Math.abs(q.v)>.35?Math.min(1,Math.abs(q.v)/2.3):0,r=Math.floor((q.ph%1)*10),op=S.fk&&S.fk.st==0&&S.mode=='play'&&Math.abs(S.fk.p?S.fk.p.y-q.y:999)<420,dir=op||!am?(i?0:8):q.v>0?4:12,K=op?['lo',()=>W0({aR:{s:172,e:4,ab:6}})]:am?['l'+(am>.6?1:0)+r,()=>R(r/10,am>.6?.9:.45)]:['l',()=>R(0,0)];
  L.push({y:q.y,tg(){sk(q);FIG.billede(q.C,K[0],dir,K[1],q.x,q.y);const s=i?1:-1,hx=q.x+(op?s*.5:s*5),hy=q.y-(op?36:15),e=op?-13:9,w=Math.sin(cf*.2)*1.2;g.strokeStyle='#e8e8e8';g.lineWidth=1.2;g.beginPath();g.moveTo(hx,hy);g.lineTo(hx+s*1.5,hy+e);g.stroke();for(let a=0;a<2;a++)for(let b=0;b<2;b++){g.fillStyle=(a+b)&1?'#ffe600':'#ff4a1c';g.fillRect(hx+s*(1.5+a*4.5)+(s<0?-4.5:0),hy+e+(op?0:-7)+b*3.6+w*a,4.5,3.6)}}})});return L}
/* tv-tavle */
let GT=0,GN=0;function tavle(){const th=TH(),X=8,Y=8,c=S.clock,mi=Math.floor(c),se=Math.floor((c-mi)*60),lim=S.half==1?45:90,late=mi>=lim-3,F=(s,x,y,z,col,al,mw)=>{g.font='900 '+z+'px Arial,sans-serif';g.textAlign=al||'left';g.fillStyle=col;mw?g.fillText(s,x,y,mw):g.fillText(s,x,y)};
 g.save();g.textBaseline='alphabetic';g.fillStyle='rgba(0,0,0,.28)';g.beginPath();g.roundRect(X+1,Y+3,242,30,7);g.fill();g.beginPath();g.roundRect(X,Y,242,30,7);g.clip();g.fillStyle='#0d1226';g.fillRect(X,Y,242,30);g.fillStyle='#1f2747';g.fillRect(X,Y,52,30);F(String(mi).padStart(2,'0')+':'+String(se).padStart(2,'0'),X+26,Y+20,14,late&&(S.cf>>4&1)?'#ff6b5a':'#ffe27a','center');
 const s=(x,t)=>{g.fillStyle=TM[t][1];g.fillRect(x,Y,6,30);g.fillStyle=TM[t][3]||TM[t][2];g.fillRect(x,Y+20,6,10)};s(X+52,0);s(X+236,1);F(cd(TM[0]),X+64,Y+21,17,'#fff','left',44);F(cd(TM[1]),X+230,Y+21,17,'#fff','right',44);g.fillStyle='#fff';g.fillRect(X+114,Y,62,30);F(S.score[0]+' - '+S.score[1],X+145,Y+21.5,18,'#0d1226','center',56);
 const gl=g.createLinearGradient(0,Y,0,Y+30);gl.addColorStop(0,'rgba(255,255,255,.14)');gl.addColorStop(.5,'rgba(255,255,255,0)');g.fillStyle=gl;g.fillRect(X,Y,242,30);if(COMP=='pl')['#00ff85','#e90052','#04f5ff'].forEach((q,i)=>{g.fillStyle=q;g.fillRect(X+i*81,Y+27.5,81,2.5)});else{g.fillStyle=th.acc;g.fillRect(X,Y+27.5,242,2.5)}g.restore();
 // målscorere vises en stund efter hvert mål
 const G=S.goals||[];if(G.length!=GN){GN=G.length;GT=S.cf}if(G.length&&S.cf-GT<900&&S.mode=='play'){const a=Math.min(1,(900-(S.cf-GT))/60);g.save();g.globalAlpha=a;for(const t of[0,1]){const l=G.filter(q=>q.t==t).slice(-2).map(q=>String(q.nm||'')+' '+q.min+"'").join('  ');if(l){g.shadowColor='rgba(0,0,0,.8)';g.shadowBlur=3;F(l,t?X+240:X+2,Y+44,9.5,'#fff',t?'right':'left',116)}}g.restore()}
 if(S.cf<260&&(S.mode=='play'||S.mode=='goal')&&STAD[SI])txt(STAD[SI].n.toUpperCase(),VW/2,72,10,'rgba(255,255,255,'+Math.min(1,(260-S.cf)/60).toFixed(2)+')');
 if(ball.owner)S.hld=ball.owner;const p=S.hld;if(p&&S.mode!='title'){const no=String(p.no||''),nm=String(p.nm||'').toUpperCase();g.save();g.font='900 15px Arial,sans-serif';const w=Math.min(190,g.measureText?(g.measureText(nm)||{}).width||80:80)+44,x=VW-8-w;g.fillStyle='rgba(0,0,0,.28)';g.beginPath();g.roundRect(x+1,Y+3,w,30,7);g.fill();g.beginPath();g.roundRect(x,Y,w,30,7);g.clip();g.fillStyle='rgba(13,18,38,.95)';g.fillRect(x,Y,w,30);g.fillStyle=TM[p.t][1];g.fillRect(x,Y,5,30);F(no,x+20,Y+20.5,15,'#ffe27a','center');F(nm,x+34,Y+20.5,15,'#fff','left',190);g.restore()}}
return{stands,maal,led,baenke,rul,kugle,boldskygge,solBag,iSkygge,folk,tavle}})();

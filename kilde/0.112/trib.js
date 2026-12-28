function iUde(k,l){let av=(STAD[SI]||STAD[0]).away||['bottom',.5,1];if(!Array.isArray(av[0]))av=[av];const a=k<2?BY0:BX0,b=k<2?BY1:BX1,q=(l-a)/(b-a);for(const z of av)if(AK[z[0]]==k&&q>=z[1]&&q<=z[2])return true;return false}
const iZone=(z,k,l)=>{if(!z||AK[z[0]]!=k)return false;const a=k<2?BY0:BX0,b=k<2?BY1:BX1,q=(l-a)/(b-a);return q>=z[1]&&q<=z[2]};
// omgivelserne uden for tribunerne: by, parkering eller træer
function* omgiv(r,om){const by=om=='by',R0=(i,j)=>{const q=rs(((i+400)*7919+(j+400)*104729+13)%2147483000+1);q();q();return q};g.fillStyle=by?'#4a4e56':'#46603a';g.fillRect(r.x,r.y,r.w,r.h);const C=46;
 for(let j=Math.floor((r.y-30)/C);j<=(r.y+r.h+30)/C;j++){for(let i=Math.floor((r.x-30)/C);i<=(r.x+r.w+30)/C;i++){const q=R0(i,j),x=i*C,y=j*C,v=q(),sti=((i%5)+5)%5==2||((j%6)+6)%6==3;
   if(by){if(sti){g.fillStyle='#34373d';g.fillRect(x,y,C,C);g.fillStyle='rgba(255,255,255,.4)';g.fillRect(x+C/2-.6,y+6,1.2,14);continue}
    const hh=5+q()*10,c=['#8b4a3a','#a08a72','#7d828b','#94604a'][Math.floor(q()*4)];g.fillStyle='rgba(0,0,0,.35)';g.fillRect(x+3+hh*.6,y+3+hh*.6,C-6,C-6);g.fillStyle=c;g.fillRect(x+3,y+3,C-6,C-6);g.fillStyle='rgba(255,255,255,.16)';g.fillRect(x+3,y+3,(C-6)/2,C-6);g.fillStyle='rgba(20,24,34,.5)';for(let n=0;n<3;n++)g.fillRect(x+8+n*11,y+8+q()*20,5,5)}
   else if(sti){g.fillStyle='#565a60';g.fillRect(x,y,C,C);g.fillStyle='rgba(255,255,255,.5)';for(let n=0;n<4;n++)g.fillRect(x+1+n*11.5,y+4,.8,17);for(let n=0;n<4;n++)if(q()<.72){const cc=['#c9ced6','#23262d','#9a1f28','#2c4a86','#e8e8ea','#5a6068'][Math.floor(q()*6)];g.fillStyle='rgba(0,0,0,.35)';g.fillRect(x+4+n*11.5,y+6,7.6,14.5);g.fillStyle=cc;g.beginPath();g.roundRect(x+3+n*11.5,y+5,7.4,14.5,2);g.fill();g.fillStyle='rgba(20,28,40,.8)';g.fillRect(x+4+n*11.5,y+8.6,5.4,2.6);g.fillRect(x+4+n*11.5,y+15,5.4,1.8)}}
   else for(let n=0;n<(v<.75?2:1);n++){const px=x+8+q()*(C-14),py=y+8+q()*(C-14),rr=8+q()*7,gc=['#2f5a28','#3b6b2d','#274d24','#4a7434'][Math.floor(q()*4)];g.fillStyle='rgba(0,10,0,.35)';g.beginPath();g.ellipse(px+rr*.5,py+rr*.45,rr,rr*.9,0,0,7);g.fill();g.fillStyle=gc;g.beginPath();for(let a=0;a<6;a++){const u=a*1.05+v*6;g.moveTo(px+Math.cos(u)*rr*.5+rr*.55,py+Math.sin(u)*rr*.5);g.arc(px+Math.cos(u)*rr*.5,py+Math.sin(u)*rr*.5,rr*.55,0,7)}g.fill();g.fillStyle='rgba(200,235,130,.2)';g.beginPath();g.arc(px-rr*.3,py-rr*.35,rr*.5,0,7);g.fill()}
  }yield}}
// s: 0 rolig, 1 hjemmeholdet jubler, 2 udeholdet jubler. f: to skiftende billeder
function* mal(r,s,f){const st=STAD[SI]||STAD[0],H=hj(),hm=TM[H][1],SX=7.9,rx1=r.x+r.w,ry1=r.y+r.h;setSpec(st);const sp=SPC,cn=sp.cn,ro=sp.rc,LG=(c)=>lys(c)?c:dk(c,1.25);
 yield* omgiv(r,sp.om||'by');
 // belægning i åbne hjørner og skygge fra tribunerne
 g.fillStyle='#5b6069';for(const[n,x,y,sx,sy,a,b]of[[0,BX0,BY0,-1,-1,0,2],[1,BX1,BY0,1,-1,1,2],[2,BX1,BY1,1,1,1,3],[3,BX0,BY1,-1,1,0,3]])if(!cn[n]){const w=DP[a]+10,h=DP[b]+10;g.fillRect(sx<0?x-w:x,sy<0?y-h:y,w,h);g.fillStyle='rgba(255,255,255,.08)';for(let i=0;i<w;i+=12)g.fillRect(x+sx*i-.4,sy<0?y-h:y,.8,h);g.fillStyle='#5b6069'}
 for(let i=0;i<5;i++){g.save();g.translate(3+i*2.2,3+i*2.2);g.fillStyle='rgba(0,0,8,.13)';g.beginPath();olV(DP.map(v=>v+3));g.rect(BX0,BY0,BX1-BX0,BY1-BY0);g.fill('evenodd');g.restore()}yield;
 g.save();g.beginPath();olV(DP);g.rect(BX0,BY0,BX1-BX0,BY1-BY0);g.clip('evenodd');
 for(let k=0;k<4;k++){const{v:vert,sg,L0,L1,dp,XY}=side(k),dir='rlfb'[k],RD=vert?7.5:8.4,bar=(c0,c1,col,l0,l1)=>{const a=XY(l0==null?L0:l0,c0),b=XY(l1==null?L1:l1,c1);g.fillStyle=col;g.fillRect(Math.min(a[0],b[0]),Math.min(a[1],b[1]),Math.abs(b[0]-a[0]),Math.abs(b[1]-a[1]))},lin=(c0,c1,a0,a1)=>{const a=XY(0,c0),b=XY(0,c1),q=vert?g.createLinearGradient(a[0],0,b[0],0):g.createLinearGradient(0,a[1],0,b[1]);q.addColorStop(0,a0);q.addColorStop(1,a1);return q};
  {const p=XY(L0,0),q=XY(L1,dp);if(Math.max(p[0],q[0])<r.x-20||Math.min(p[0],q[0])>rx1+20||Math.max(p[1],q[1])<r.y-24||Math.min(p[1],q[1])>ry1+24)continue}
  const sta=sp.st&&sp.st[k],glas=sp.gl&&sp.gl[k],seat=sp.sd?sp.sd[k]||sp.sd[0]:hm;
  bar(0,dp,sta?lin(0,dp,'#8b8f96','#5d626a'):lin(0,dp,'#5a5e67','#31353d'));const fr=etager(k),rows=[],GB=glas?[dp*glas,dp*glas+15]:null;for(let c=12;c<dp-2;c+=RD)if(fr.findIndex(q=>c>q-3&&c<q+9)<0&&!(GB&&c>GB[0]-4&&c<GB[1]+4))rows.push(c);
  const gang=l=>(((l-(vert?T:0))%94+94)%94)<10,vom=(l,c)=>{const m=((l-(vert?T:0)-52)%188+188)%188,q=fr[0]||dp*.5;return dp>95&&m<19&&c>q+8&&c<q+27};
  for(const c of rows)bar(c-RD*.5,c+RD*.5,vert||sg>0?lin(c-RD*.5,c+RD*.5,'rgba(255,255,255,.10)','rgba(0,0,0,.38)'):lin(c-RD*.5,c+RD*.5,'rgba(0,0,0,.38)','rgba(255,255,255,.10)'));
  const l0=Math.max(L0,(vert?r.y:r.x)-14),l1=Math.min(L1,(vert?ry1:rx1)+26),O=[];
  for(let ri=0;ri<rows.length;ri++){const c=rows[ri];for(let i=Math.floor((l0-L0)/SX);i<(l1-L0)/SX;i++){const l=L0+i*SX+(ri%2?SX/2:0),[x,y]=XY(l,c);if(x<r.x-14||x>rx1+14||y<r.y-6||y>ry1+26)continue;if(gang(l)){O.push([y,0,x,y]);continue}if(vom(l,c))continue;const u=iUde(k,l);if(u!=iUde(k,l-9)||u!=iUde(k,l+9)){O.push([y,2,x,y,(ri+i)%2]);continue}const q=rs((Math.abs(i)*7919+ri*104729+k*999983)%2147483000+11);q();O.push([y,1,x,y,q(),q(),q(),u?1-H:H,u||iZone(sp.fan,k,l)?1:0])}}
  O.sort((a,b)=>a[0]-b[0]);
  let nr=0;yield;for(const e of O){if(!(++nr%14))yield;const x=e[2],y=e[3];if(!e[1]){g.fillStyle='#a3a7ae';g.fillRect(x-4.7,y-4.6,9.4,9.2);g.fillStyle='rgba(0,0,0,.28)';if(vert){g.fillRect(x-4.7,y-4.6,1.4,9.2);g.fillStyle='rgba(255,214,60,.75)';g.fillRect(x+3.6,y-4.6,.8,9.2)}else{g.fillRect(x-4.7,y+2.6,9.4,1.6);g.fillStyle='rgba(255,214,60,.75)';g.fillRect(x-4.7,y-4.4,9.4,.8)}continue}
   // hegn med vagter om udeafsnittet
   if(e[1]==2){if(e[4])g.drawImage(tilsk(H,90,0,dir,'#d6f21f'),x-TW/2,y-THH+3.4,TW,THH);g.fillStyle='rgba(225,232,240,.85)';vert?g.fillRect(x-4.4,y-.5,8.8,1):g.fillRect(x-.5,y-5,1,9.4);continue}
   const u=e[4],u2=e[5],u3=e[6],tm=e[7],Z=e[8];if(!sta&&!(sp.fs&&Z&&tm==H)){g.fillStyle=dk(seat,.5);g.fillRect(x-3.3,y-3.4,6.6,5.6);g.fillStyle=dk(seat,.92);g.fillRect(x-3.1,y-3.8,6.2,3)}else if(u2<.16){g.fillStyle='#d9dde3';g.fillRect(x-4,y-1.4,8,.9)}
   if(u<(Z?.012:sta?.16:.06))continue;
   const glad=s&&s-1==tm,trist=s&&!glad;let pose=glad?(u2<.52?1:u2<.68?2:u2<.86?4:3):trist?0:Z?(u2<.14?1:u2<.3?2:u2<.42?4:u2<.7?3:0):(u2<.02?1:u2<.045?2:u2<.14?3:0),ju=0;if(glad)ju=f?u3*3:(1-u3)*3;else if(!trist&&f){if(Z)ju=(u3>.4)*1.3;else{if(pose==3)pose=0;else if(u3<.06)pose=3;ju=u3>.86?.6:0}}
   g.drawImage(tilsk(tm,Math.floor(u*997)%28,pose,dir),x-TW/2,y-THH+3.4-ju,TW,THH)}
  yield;
  // glasfront med loger
  if(GB){bar(GB[0]-2,GB[1]+2,'#c4cad3');bar(GB[0],GB[1],'#16202f');for(let l=Math.floor(l0/16)*16;l<l1;l+=16){bar(GB[0]+1.4,GB[1]-1.4,((l/16)&3)?'rgba(255,226,160,.72)':'rgba(140,185,225,.65)',l+1,l+14.6);bar(GB[0]+1.4,GB[0]+4,'rgba(255,255,255,.35)',l+1,l+14.6)}}
  for(const q of fr){for(let i=0;i<7;i++)bar(q-3-i*2.1,q-3,'rgba(0,0,8,.1)');bar(q-3,q+7,'#d4d8df');bar(q-3,q-1.6,'#7e8590');bar(q-1,q+4.6,sp.bc||'#0c1230');bar(q+7,q+8.2,'#f4f6f9');
   const nv=String(st.team&&sp.tx[k]||TM[H][0]).toUpperCase();g.font='bold 4.6px Arial,sans-serif';g.textBaseline='middle';g.textAlign='center';for(let l=Math.floor(l0/84)*84;l<l1+60;l+=84){const p=XY(l,q+1.9);g.save();g.translate(p[0],p[1]);if(vert)g.rotate(k?Math.PI/2:-Math.PI/2);g.fillStyle=l%168?'#ffe27a':'#ffffff';g.fillText(l%168?nv:'KOM SÅ!',0,.2);g.restore()}
   if(q===fr[0]&&dp>95)for(let l=(vert?T:0)+52-188*3;l<L1;l+=188){if(l<l0-24||l>l1+20||l<L0+6)continue;const p=XY(l,q+9),e=XY(l+18,q+26),x=Math.min(p[0],e[0]),y=Math.min(p[1],e[1]),w=Math.abs(e[0]-p[0]),h=Math.abs(e[1]-p[1]);g.fillStyle='#b9bdc5';g.fillRect(x-1.8,y-1.8,w+3.6,h+3.6);const gr=vert?g.createLinearGradient(x,0,x+w,0):g.createLinearGradient(0,y,0,y+h);gr.addColorStop(0,k==0?'#07080c':'#2b2f38');gr.addColorStop(1,k==0?'#3a3f4a':'#07080c');g.fillStyle=gr;g.fillRect(x,y,w,h)}}
  yield;
  bar(0,5,'#c9cdd5');bar(0,1.4,'#8b919c');bar(4,5,'#f6f7f9');bar(5,8.4,'rgba(170,215,240,.35)');bar(8.4,9.4,'#f2f4f7');
  // bannere foran stemningsafsnittet og udeafsnittet
  const ban=(z,t,a,b)=>{if(!z||AK[z[0]]!=k)return;const A=k<2?BY0:BX0,B1=k<2?BY1:BX1,m=A+(B1-A)*(z[1]+z[2])/2,w=Math.min((B1-A)*(z[2]-z[1])*.8,t.length*10+26),p=XY(m,5);g.save();g.translate(p[0],p[1]);if(vert)g.rotate(k?Math.PI/2:-Math.PI/2);g.fillStyle='rgba(0,0,0,.35)';g.fillRect(-w/2+1,-4.4,w,12);g.fillStyle=a;g.fillRect(-w/2,-5.6,w,12);g.fillStyle=b;g.fillRect(-w/2,-5.6,w,1.2);g.fillRect(-w/2,5.2,w,1.2);g.font='900 9px Arial,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(t,0,.7,w-6);g.restore()},mod=c=>lys(c)?'#10131c':'#ffffff',c2=t=>TM[t][2]!=TM[t][1]&&Math.abs(lumOf(TM[t][2])-lumOf(TM[t][1]))>.3?TM[t][2]:mod(TM[t][1]);
  if(sp.fan)ban(sp.fan,sp.fan[3],TM[H][1],c2(H));{let av=st.away||['bottom',.5,1];if(!Array.isArray(av[0]))av=[av];ban(av[0],String(TM[1-H][0]).toUpperCase(),TM[1-H][1],c2(1-H))}
  bar(0,dp,lin(dp*.3,dp,'rgba(0,4,20,0)','rgba(0,4,20,.34)'))}
 g.restore();
 // endevægge, hvor tribunen stopper i et åbent hjørne
 g.save();g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=5;g.beginPath();olV(DP.map(v=>v+1));g.stroke();g.strokeStyle='#d5d9e0';g.lineWidth=2.6;g.beginPath();olV(DP.map(v=>v+1));g.stroke();g.restore();
 yield;yield* tag(st);yield* bygn(st,r)}
function* tag(st){const rc=SPC.rc,har=rc.map(v=>v>0),ci=DP.map((v,k)=>har[k]?v*(1-rc[k]):v),ud=DP.map((v,k)=>har[k]?v+7:v);if(!har.some(v=>v))return;
 // tag på én side ad gangen, når hjørnerne er åbne; ellers i ét stykke
 const hel=har.every(v=>v),far=SPC.rf||'#b9c0ca',mk=hel?[()=>{olV(ud);olV(ci)}]:[0,1,2,3].filter(k=>har[k]).map(k=>()=>{const v=k<2,b=[BX0,BX1,BY0,BY1][k],sg=k==0||k==2?-1:1,a=b+sg*ci[k],e=b+sg*ud[k];v?g.rect(Math.min(a,e),BY0-5,Math.abs(e-a),BY1-BY0+10):g.rect(BX0-5,Math.min(a,e),BX1-BX0+10,Math.abs(e-a))});
 for(const fo of mk){g.save();for(let i=0;i<6;i++){g.save();g.translate(1.5+i*1.6,2+i*2);g.fillStyle='rgba(0,2,14,.07)';g.beginPath();fo();g.fill('evenodd');g.restore()}
 g.beginPath();fo();g.fillStyle=far;g.fill('evenodd');g.clip('evenodd');if(!SPC.rf&&st.rf&&st.rf.f&&st.rf.f!=RF0.f){g.fillStyle=st.rf.f;g.fill('evenodd')}yield;
 const mo=lumOf(far)<.35;g.strokeStyle=mo?'rgba(0,0,0,.4)':'rgba(60,70,88,.30)';g.lineWidth=1;sideRibs(0,0,7.5,ci,ud);g.strokeStyle=mo?'rgba(255,255,255,.13)':'rgba(255,255,255,.4)';g.lineWidth=.8;g.save();g.translate(1.3,1.3);sideRibs(0,0,7.5,ci,ud);g.restore();yield;
 g.strokeStyle='rgba(214,234,246,'+(mo?.35:.7)+')';g.lineWidth=16;g.beginPath();fo();g.stroke();for(let i=0;i<5;i++){g.strokeStyle='rgba(20,28,48,.06)';g.lineWidth=4+i*6;g.beginPath();olV(ud);g.stroke()}yield;
 const sp=SPC.sp||64;g.strokeStyle='rgba(25,32,48,.35)';g.lineWidth=5;g.save();g.translate(2,2.6);sideRibs(0,0,sp,ci,ud);g.restore();g.strokeStyle='#eef1f5';g.lineWidth=3.2;sideRibs(0,0,sp,ci,ud);g.strokeStyle='#9aa3b1';g.lineWidth=.9;sideRibs(0,0,sp,ci,ud);g.restore();yield;
 g.save();g.lineJoin='round';for(const[w,c]of[[5,'rgba(0,0,0,.4)'],[3.2,'#ffffff'],[.9,'#98a1af']]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();fo();g.stroke()}g.restore()}}
// særlige bygninger: Parkens fire kontortårne, hotellet i Farum og lignende
function* bygn(st,r){for(const b of SPC.by||[]){const[x,y,w,h,col,gl]=b(DP);if(x>r.x+r.w+20||x+w<r.x-20||y>r.y+r.h+20||y+h<r.y-20)continue;for(let i=0;i<6;i++){g.fillStyle='rgba(0,0,8,.09)';g.fillRect(x+3+i*2,y+3+i*2,w,h)}g.fillStyle=col;g.fillRect(x,y,w,h);const gr=g.createLinearGradient(x,y,x+w,y+h);gr.addColorStop(0,'rgba(255,255,255,.35)');gr.addColorStop(.5,'rgba(255,255,255,.02)');gr.addColorStop(1,'rgba(0,0,0,.3)');g.fillStyle=gr;g.fillRect(x,y,w,h);
  const m=6;for(let j=0;j<Math.floor((h-m)/9);j++)for(let i=0;i<Math.floor((w-m)/9);i++){const e=i==0||j==0||i==Math.floor((w-m)/9)-1||j==Math.floor((h-m)/9)-1;g.fillStyle=e?((i*7+j*5)%4?'rgba(150,200,235,.85)':'rgba(255,228,165,.9)'):'rgba(255,255,255,.07)';g.fillRect(x+m/2+i*9+1,y+m/2+j*9+1,7,7)}
  g.strokeStyle='#eef2f6';g.lineWidth=2;g.strokeRect(x,y,w,h);if(gl){g.fillStyle='#fff';g.font='900 11px Arial,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(gl,x+w/2,y+h/2,w-8)}yield}}

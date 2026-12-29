# Bygger Sensible 0.116 ud fra 0.115: python3 byg-0.116.py ind.html ud.html
import sys
h=open(sys.argv[1]).read()
def one(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]);h=h.replace(a,b)
one('Sensible 0.115','Sensible 0.116',2)
# --- 1) tagene går længere bagud: UD er tagets og bygningens bagkant, DP er stadig siddepladserne ---
one("BANX=112,BANY=176;","BANX=140,BANY=292,OVS=489;")
one("SPC=q[0];DP=q[1];const b=SPC.bane?1:0;","SPC=q[0];DP=q[1];UD=q[2]||(q[2]=q[1].map((v,k)=>v+(q[0].rc[k]&&!(q[0].ov&&q[0].rc.some(z=>!z))?Math.min(125,Math.round(v*(st.team?.38:.2))):0)));const b=SPC.bane?1:0;")
one("function setSpec(st){","let UD=[0,0,0,0];function setSpec(st){")
one("const w=DP[a]+10,h=DP[b]+10;g.fillRect(sx<0","const w=UD[a]+4,h=UD[b]+4;g.fillRect(sx<0")
one("olV(DP.map(v=>v+3));g.rect(BX0,BY0,BX1-BX0,BY1-BY0);","olV(UD.map(v=>v+3));kant();")
one("olV(DP);g.rect(BX0,BY0,BX1-BX0,BY1-BY0);g.clip('evenodd');","olV(DP);kant();g.clip('evenodd');")
one("olV(DP.map(v=>v+1))","olV(UD.map(v=>v+1))",2)
one("ud=DP.map((v,k)=>har[k]?v+7:v);","ud=UD.map((v,k)=>har[k]?v+4:v);")
i=h.index("function* forplads(r){");e=h.index("const q=rs(991)",i);h=h[:i]+h[i:e].replace('DP','UD')+h[e:]
one("p=z.XY(l,z.dp+10+q()*24)","p=sp0?skaalP(q()*2*Math.PI,UD[0]+10+q()*24):z.XY(l,UD[k]+10+q()*24)")
one("const q=rs(991),","const sp0=SPC.bane,q=rs(991),")
one("const q=side(k),a=q.dp+15,","const q=side(k),a=UD[k]+15,")
i=h.index("if(sp.ribben){");e=h.index("if(sp.gitter)",i);h=h[:i]+h[i:e].replace('DP','UD')+h[e:]
one("const p=b.f(DP);if(","const p=b.f(UD);if(");one("function ting(b){const p=b.f(DP)","function ting(b){const p=b.f(UD)");one("gl]=b(DP);","gl]=b(UD);")
one("x0=BX0-DP[0]-OM,x1=BX1+DP[1]+OM,y0=BY0-DP[2]-OM,y1=BY1+DP[3]+OM;","x0=BX0-UD[0]-OM,x1=BX1+UD[1]+OM,y0=BY0-UD[2]-OM,y1=BY1+UD[3]+OM;")
i=h.index("const bagRect=()=>");e=h.index("\n",i);h=h[:i]+h[i:e].replace('DP','UD')+h[e:]
i=h.index("let LB=null;function stadionlys()");e=h.index("\n",i);h=h[:i]+h[i:e].replace('DP','UD')+h[e:]
i=h.index("const vd9=");e=h.index("k=e*e*(3-2*e)",i);h=h[:i]+h[i:e].replace('DP','UD')+h[e:]
i=h.index("const tg=clamp(FY-vh/2");e=h.index("const k=1-intro",i);h=h[:i]+h[i:e].replace('DP','UD')+h[e:]
i=h.index("cc=(BX0-DP[0]");e=h.index("-vh/2;",i);h=h[:i]+h[i:e].replace('DP','UD')+h[e:]
one("clamp(L*u/n/ZM0,.8,1)","clamp(L*u/n/ZM0,.74,1)");one("d=(k,m)=>DP[k]+","d=(k,m)=>UD[k]+");one("(DP[0]>150?1:0))*.06}","(DP[0]>150?1:0))*.08}")
# glasdelen af taget følger den nye dybde
one("dp*ro[k]*.4","(dp*ro[k]+UD[k]-dp)*.4");one("DP[n]*ro[n]*.4","(DP[n]*ro[n]+UD[n]-DP[n])*.4")
one("v*(1-SPC.rc[k]*(SPC.tt=='glas'||SPC.tt=='glasalt'?.6:1))+4","v*(1-SPC.rc[k])+(SPC.tt=='glas'||SPC.tt=='glasalt'?(v*SPC.rc[k]+UD[k]-v)*.4:0)+4")
one("fs=Math.min(34,b*.5)","fs=Math.min(42,b*.34)");one("(z.v?BY1-BY0:BX1-BX0)*(sp.cn[0]==3?.62:.8)","(sp.bane?(z.v?860:470):(z.v?BY1-BY0:BX1-BX0)*(sp.cn[0]==3?.62:.8))")
# --- 2) stadions med løbebane er ægte ovale: lige langsider og halve ellipser i enderne ---
one("function olV(dv){","""// oval: y inden for ±OVS er lige, resten er en halv ellipse. th 0..2π, c er afstanden ud fra forkanten
function skaalP(th,c){const cx9=W/2,cy9=(BY0+BY1)/2,a=(BX1-BX0)/2+c,b=(BY1-BY0)/2-OVS+c,C=Math.cos(th),Q=Math.sin(th);return[cx9+a*C,cy9+(Q<0?-OVS:OVS)*(Math.abs(Q)<1e-9?0:1)+b*Q]}
function oval9(c,d){const cx9=W/2,cy9=(BY0+BY1)/2,a=(BX1-BX0)/2+c,b=(BY1-BY0)/2-OVS+(d==null?c:d);g.moveTo(cx9+a,cy9+OVS);g.ellipse(cx9,cy9+OVS,a,b,0,0,Math.PI);g.lineTo(cx9-a,cy9-OVS);g.ellipse(cx9,cy9-OVS,a,b,0,Math.PI,Math.PI*2);g.closePath()}
const kant=()=>{SPC.bane?oval9(0):g.rect(BX0,BY0,BX1-BX0,BY1-BY0)};
function olV(dv){if(SPC.bane){oval9((dv[0]+dv[1])/2,(dv[2]+dv[3])/2);return}olV0(dv)}
function olV0(dv){""")
one("cn=SPC.cn,q=SPC.ov||0,o=k=>cn[k]==3?q:0;g.beginPath();const ln=(p,q,r,t)=>{g.moveTo(p,q);g.lineTo(r,t)};","cn=SPC.cn,q=SPC.ov||0,o=k=>cn[k]==3?q:0;g.beginPath();const ln=(p,q,r,t)=>{g.moveTo(p,q);g.lineTo(r,t)};\n if(SPC.bane){const A=(a[0]+a[1]+a[2]+a[3])/4,Z=(b[0]+b[1]+b[2]+b[3])/4,cy9=(BY0+BY1)/2,hw=(BX1-BX0)/2,n=Math.max(4,Math.round((hw+Z)*2.75/sp));for(let y=-OVS+sp/2;y<OVS;y+=sp)for(const s of[-1,1])ln(W/2+s*(hw+A),cy9+y,W/2+s*(hw+Z),cy9+y);for(let i=0;i<=n;i++)for(const s of[-1,1]){const t=s*Math.PI*Math.max(1e-6,Math.min(1-1e-6,i/n)),p=skaalP(t,A),e=skaalP(t,Z);ln(p[0],p[1],e[0],e[1])}g.stroke();return}")
one("for(let k=0;k<4;k++){const{v:vert,sg,L0,L1,dp,XY}=side(k)","if(sp.bane)yield* skaal(r,s,f,H,st);for(let k=sp.bane?4:0;k<4;k++){const{v:vert,sg,L0,L1,dp,XY}=side(k)")
one("if(sp.bane)yield* rundeHj(r,s,f,H);","")
i=h.index("// oval forkant: tilskuere fylder");e=h.index("function strimmel(n,k,r){",i)
h=h[:i]+"""// hvilken side og hvor langt henne på den: enderne måles langs buen, siderne langs den lige del
const skaalQ=(x,y)=>{const cy9=(BY0+BY1)/2;if(Math.abs(y-cy9)<=OVS)return[x<W/2?0:1,(y-cy9+OVS)/(2*OVS)];const s=y<cy9?-1:1,a=(BX1-BX0)/2,b=(BY1-BY0)/2-OVS,t=Math.atan2(Math.abs(y-cy9-s*OVS)/b,(x-W/2)/a);return[s<0?2:3,1-t/Math.PI]};
const skaalZ=(z,k,q,c)=>!!z&&AK[z[0]]==k&&q>=z[1]&&q<=z[2]&&(c==null||!z[3]||(z[3]=='n')==(c<etager(k)[0]));
function* skaal(r,s,f,H,st){const sp=SPC,dp=(DP[0]+DP[1]+DP[2]+DP[3])/4,seat=sp.sd?sp.sd[0]:TM[H][1],fr=etager(2).map(v=>v/DP[2]*dp),cy9=(BY0+BY1)/2,a0=(BX1-BX0)/2,b0=(BY1-BY0)/2-OVS,top=dp*(1-sp.rc[2])+9,rd=8.3;let av=st.away||[];if(!Array.isArray(av[0]))av=[av];
 const ring=(c0,c1,col)=>{g.beginPath();oval9(c1);oval9(c0);g.fillStyle=col;g.fill('evenodd')};ring(0,dp,'#474b54');const rows=[];for(let c=13;c<dp-2;c+=rd)if(fr.findIndex(q=>c>q-3&&c<q+10)<0)rows.push(c);
 for(const c of rows){ring(c+rd*.05,c+rd*.5,'rgba(0,0,0,.3)');ring(c-rd*.5,c-rd*.2,'rgba(255,255,255,.07)')}yield;
 const O=[],ude=(x,y,c)=>{const[k,q]=skaalQ(x,y);return av.some(z=>skaalZ(z,k,q,c))},NG9=13;let ri=0;
 for(const c of rows){ri++;if(c>top)break;const a=a0+c,b=b0+c,put=(x,y,lod,gn,nx,ny)=>{if(x<r.x-14||x>r.x+r.w+14||y<r.y-6||y>r.y+r.h+26)return;if(gn){O.push([y,0,x,y,nx,ny]);return}const fx=x-nx*(c),fy=y-ny*c,[k,q]=skaalQ(fx,fy),u=av.some(z=>skaalZ(z,k,q,c)),e=.009;if(u!=av.some(z=>skaalZ(z,k,q-e,c))||u!=av.some(z=>skaalZ(z,k,q+e,c))){O.push([y,2,x,y,(ri+lod)%2,nx,ny]);return}const R=rs((Math.abs(lod)*7919+ri*104729+(x>W/2?31337:0)+(y>cy9?77777:0))%2147483000+11);R();O.push([y,1,x,y,R(),R(),R(),u?1-H:H,u||skaalZ(sp.fan,k,q)?1:0,nx,ny])};
  for(let i=0;i<Math.floor(2*OVS/7.9);i++){const y=cy9-OVS+(i+(ri%2?.5:0))*7.9+3,g9=((y-cy9+5000)%98)<10;put(W/2-a,y,i,g9,-1,0);put(W/2+a,y,i,g9,1,0)}
  for(const s9 of[-1,1]){let t=.004,i=0;while(t<Math.PI){const nx=Math.cos(t),ny=s9*Math.sin(t),arc=Math.hypot(a*Math.sin(t),b*Math.cos(t)),w=t/Math.PI*(NG9*2),d=Math.abs(w-Math.round(w))*Math.PI/(NG9*2)*arc;put(W/2+a*nx,cy9+s9*(OVS+b*Math.sin(t)),i++,d<5,nx,ny);t+=7.9/arc}}}
 yield;O.sort((p,q)=>p[0]-q[0]);let nr=0;for(const e of O){if(!(++nr%14))yield;const x=e[2],y=e[3];if(!e[1]){g.save();g.translate(x,y);g.rotate(Math.atan2(e[5],e[4]));g.fillStyle='#a3a7ae';g.fillRect(-4.6,-4.7,9.2,9.4);g.fillStyle='rgba(0,0,0,.26)';g.fillRect(-4.6,-4.7,1.5,9.4);g.fillStyle='rgba(255,214,60,.7)';g.fillRect(3.4,-4.7,.8,9.4);g.restore();continue}
  const nx=e[1]==2?e[5]:e[9],ny=e[1]==2?e[6]:e[10],dir=Math.abs(nx)>.72?(nx<0?'r':'l'):ny<0?'f':'b';if(e[1]==2){if(e[4])g.drawImage(tilsk(H,90,0,dir,'#d6f21f'),x-TW/2,y-THH+3.4,TW,THH);g.strokeStyle='rgba(225,232,240,.85)';g.lineWidth=1;g.beginPath();g.moveTo(x-nx*4.5,y-ny*4.5);g.lineTo(x+nx*4.5,y+ny*4.5);g.stroke();continue}
  const u=e[4],u2=e[5],u3=e[6],tm=e[7],Z=e[8],sf=Array.isArray(seat)?seat[Math.floor(u3*seat.length)]:seat;g.fillStyle=dk(sf,.5);g.fillRect(x-3.3,y-3.4,6.6,5.6);g.fillStyle=dk(sf,.92);g.fillRect(x-3.1,y-3.8,6.2,3);if(u<(Z?.012:.06))continue;
  const glad=s&&s-1==tm,trist=s&&!glad;let pose=glad?(u2<.52?1:u2<.68?2:u2<.86?4:3):trist?0:Z?(u2<.14?1:u2<.3?2:u2<.42?4:u2<.7?3:0):(u2<.02?1:u2<.045?2:u2<.14?3:0),ju=0;if(glad)ju=f?u3*3:(1-u3)*3;else if(!trist&&f){if(Z)ju=(u3>.4)*1.3;else{if(pose==3)pose=0;else if(u3<.06)pose=3;ju=u3>.86?.6:0}}
  g.drawImage(tilsk(tm,Math.floor(u*997)%28,pose,dir),x-TW/2,y-THH+3.4-ju,TW,THH)}yield;
 // ringkanter med lysbånd, mundinger, forkant og bannere
 const drej=(p,q)=>Math.atan2(q,p)+Math.PI/2,skilt=(th,c,fn)=>{const p=skaalP(th,c),nx=Math.cos(th),ny=Math.sin(th);if(p[0]<r.x-190||p[0]>r.x+r.w+190||p[1]<r.y-190||p[1]>r.y+r.h+190)return;g.save();g.translate(p[0],p[1]);g.rotate(drej(nx,ny)+(ny>.05?Math.PI:0));fn();g.restore()};
 for(const q of fr){for(let i=0;i<6;i++)ring(q-3-i*2.2,q-3,'rgba(0,0,8,.1)');ring(q-3,q+7,'#d4d8df');ring(q-1,q+4.6,sp.bc||'#0c1230');ring(q+7,q+8.2,'#f4f6f9');const nv=String(TM[H][0]).toUpperCase();for(let i=0;i<40;i++)skilt((i+.5)/40*Math.PI*2,q+1.9,()=>{g.font='bold 4.6px Arial,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillStyle=i%2?'#ffe27a':'#ffffff';g.fillText(i%2?nv:'KOM SÅ!',0,.2)});
  for(let i=0;i<30;i++)skilt((i+.5)/30*Math.PI*2,q+18,()=>{g.fillStyle='#b9bdc5';g.fillRect(-10.8,-9.8,21.6,19.6);g.fillStyle='#14171e';g.fillRect(-9,-8,18,16);g.fillStyle='rgba(120,130,150,.35)';g.fillRect(-9,-8,18,5)})}
 yield;ring(0,5,'#c9cdd5');ring(0,1.4,'#8b919c');ring(4,5,'#f6f7f9');ring(5,8.4,'rgba(170,215,240,.35)');ring(8.4,9.4,'#f2f4f7');
 const mod=c=>lys(c)?'#10131c':'#ffffff',c2=t=>TM[t][2]!=TM[t][1]&&Math.abs(lumOf(TM[t][2])-lumOf(TM[t][1]))>.3?TM[t][2]:mod(TM[t][1]),ban=(z,t,A,B9)=>{const k=z&&AK[z[0]];if(!z||k<2)return;const m=(z[1]+z[2])/2,th=(k==2?-1:1)*Math.PI*(1-m),w=t.length*10+26;skilt(th,5,()=>{g.fillStyle='rgba(0,0,0,.35)';g.fillRect(-w/2+1,-4.4,w,12);g.fillStyle=A;g.fillRect(-w/2,-5.6,w,12);g.fillStyle=B9;g.fillRect(-w/2,-5.6,w,1.2);g.fillRect(-w/2,5.2,w,1.2);g.font='900 9px Arial,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(t,0,.7,w-6)})};
 if(sp.fan)ban(sp.fan,sp.fan[3],TM[H][1],c2(H));ban(av[0],String(TM[1-H][0]).toUpperCase(),TM[1-H][1],c2(1-H));yield}
"""+h[e:]
# løbebanen selv
i=h.index("function* loebebane(r){");e=h.index("// hvilken side og hvor langt henne",i)
h=h[:i]+"""function* loebebane(r){const X1=BX1-10,RR=i=>{g.beginPath();oval9(-10-i)};
 g.fillStyle='#5d636c';g.beginPath();oval9(0);g.fill();g.fillStyle=SPC.bane;RR(0);g.fill();yield;g.save();RR(0);g.clip();const q=rs(5);for(let i=0;i<260;i++){g.fillStyle=q()<.5?'rgba(0,0,0,.05)':'rgba(255,255,255,.05)';g.fillRect(BX0+q()*(BX1-BX0),BY0+q()*(BY1-BY0),30+q()*50,3+q()*5)}g.restore();
 g.strokeStyle='rgba(255,255,255,.88)';g.lineWidth=1.3;for(let i=0;i<=8;i++){RR(2+i*8.6);g.stroke()}g.fillStyle='#2f7d35';RR(73);g.fill();yield;
 g.save();RR(73);g.clip();for(let i=0;i<20;i++){g.fillStyle=i%2?'rgba(0,20,0,.08)':'rgba(220,255,190,.06)';g.fillRect(BX0,BY0+i*(BY1-BY0)/20,BX1-BX0,(BY1-BY0)/20)}g.restore();g.strokeStyle='#ffffff';g.lineWidth=2;RR(73);g.stroke();
 // startnumre og målstreg
 g.fillStyle='#fff';g.font='900 7px Arial,sans-serif';g.textAlign='center';g.textBaseline='middle';for(let i=0;i<8;i++){g.save();g.translate(X1-6.4-i*8.6,LEN*.72);g.rotate(Math.PI);g.fillText(String(i+1),0,0);g.restore()}g.fillRect(X1-71,LEN*.72+9,69,2.4);
 // bag målene: højdespringsfelt, længdespringsgrav og kuglestødsring
 for(const[y,s]of[[PY0-76,-1],[PY1+76,1]]){g.fillStyle=SPC.bane;g.beginPath();g.ellipse(W/2-150,y-s*46,150,92,0,s<0?Math.PI:0,s<0?Math.PI*2:Math.PI);g.fill();g.strokeStyle='#fff';g.lineWidth=1.6;g.stroke();g.fillStyle='rgba(0,0,0,.3)';g.fillRect(W/2-181,y+s*6-13,66,30);g.fillStyle='#2456b0';g.fillRect(W/2-184,y+s*6-16,66,30);g.fillStyle='rgba(255,255,255,.35)';g.fillRect(W/2-184,y+s*6-16,66,4);
  g.fillStyle=SPC.bane;g.fillRect(W/2+70,y-6,190,12);g.fillStyle='#fff';g.fillRect(W/2+240,y-6,3,12);g.fillStyle='#e2cf9c';g.fillRect(W/2+262,y-14,86,28);g.strokeStyle='#fff';g.lineWidth=1.4;g.strokeRect(W/2+262,y-14,86,28);g.fillStyle='#d9dde3';g.beginPath();g.arc(W/2+70,y+s*62,13,0,7);g.fill();g.strokeStyle='#8b919c';g.stroke()}yield}
"""+h[e:]
# græstæppets hjørner rundes, så banen kan løbe forbi, og felterne dækker lidt ind under
one("del(x0,x1,230,(x,w)=>{FL.push({x,y:y0,w,h:PY0-y0});FL.push({x,y:PY1,w,h:y1-PY1})});","const ind=SPC.bane?84:0;del(x0,x1,230,(x,w)=>{FL.push({x,y:y0,w,h:PY0+ind-y0});FL.push({x,y:PY1-ind,w,h:y1-PY1+ind})});")
one("del(PY0,PY1,230,(y,h)=>","del(PY0+ind,PY1-ind,230,(y,h)=>")
i=h.index("function mkTurf(){");e=h.index("return c}",i);h=h[:e]+"if((setSpec(st),SPC).bane){x.save();x.globalCompositeOperation='destination-in';x.beginPath();x.roundRect(-MX,-MT,w,h2,84);x.fillStyle='#000';x.fill();x.restore()}"+h[e:]
# flag, udeafsnit i køen, lamper og storskærme følger ovalen
one("p=q.XY(l,c);FG.push([p[0],p[1],iUde(k,l)?1-hj():hj(),.7+R()*.4,i,(iUde(k,l)||iZone(SPC.fan,k,l))&&i%2==0])}}","ba=SPC.bane,th=(k*13+i+.5)/52*Math.PI*2,p=ba?skaalP(th,c):q.XY(l,c);let ud=iUde(k,l),zo=iZone(SPC.fan,k,l);if(ba){const e=skaalP(th,0),[kk,qq]=skaalQ(e[0],e[1]);let av=st.away||[];if(!Array.isArray(av[0]))av=[av];ud=av.some(z=>skaalZ(z,kk,qq));zo=skaalZ(SPC.fan,kk,qq)}FG.push([p[0],p[1],ud?1-hj():hj(),.7+R()*.4,i,(ud||zo)&&i%2==0])}}")
one("function koe(){const H=hj(),ude=q=>{","function koe(){const H=hj(),ude=q=>{if(SPC.bane){let av=(STAD[SI]||STAD[0]).away||[];if(!Array.isArray(av[0]))av=[av];for(let i=0;i<240;i++){const t=(i+.5)/240*Math.PI*2,e=skaalP(t,0),p=skaalP(t,DP[2]*.35),[k,u]=skaalQ(e[0],e[1]);if(p[0]>q.x-90&&p[0]<q.x+q.w+90&&p[1]>q.y-90&&p[1]<q.y+q.h+90&&av.some(z=>skaalZ(z,k,u)))return true}return false}")
one(" else{const add=(n,f)=>{for(let i=0;i<n;i++)G.push(f((i+.5)/n))}"," else if(SPC.bane){const m=(ci[0]+ci[2])/2,cy9=(BY0+BY1)/2;for(let i=0;i<13;i++)for(const s of[-1,1])G.push({x:W/2+s*((BX1-BX0)/2+m),y:cy9-OVS+(i+.5)/13*2*OVS,dx:-s,dy:0});for(let i=0;i<14;i++)for(const s of[-1,1]){const t=s*Math.PI*(i+.5)/14,p=skaalP(t,m);G.push({x:p[0],y:p[1],dx:-Math.cos(t),dy:-Math.sin(t)})}}\n else{const add=(n,f)=>{for(let i=0;i<n;i++)G.push(f((i+.5)/n))}")
one("g.save();g.translate(X,Y);g.rotate(a);g.fillStyle='rgba(0,0,0,.4)';g.fillRect(-47,-10,100,32)","g.save();if(sp.bane){const t=x<0?-Math.PI*.75:Math.PI*.25,p=skaalP(t,ci[0]+4);g.translate(p[0],p[1]);g.rotate(-Math.PI/4)}else{g.translate(X,Y);g.rotate(a)}g.fillStyle='rgba(0,0,0,.4)';g.fillRect(-47,-10,100,32)")
one("ci[k]+b*(sp.tt=='glas'?.68:.56)),L=","ci[k]+b*(sp.tt=='glas'?.6:z.v?.42:.5)),L=")
one("g.font='900 '+fs+'px Arial,sans-serif';g.textAlign='center';g.textBaseline='middle';try","fs=Math.min(fs,L/(nv.length*.84));g.font='900 '+fs+'px Arial,sans-serif';g.textAlign='center';g.textBaseline='middle';try")
one("b=ud[k]-ci[k],fs=Math.min(","b=ud[k]-ci[k];let fs=Math.min(")
one("/2-2150;","/2-2700;");one("h:4300}","h:5400}");one("q=bagRect(),k=.36;","q=bagRect(),k=.32;");one("A=-1500,B9=3000","A=-2200,B9=3600")
open(sys.argv[2],'w').write(h)

# Bygger Sensible 0.117 ud fra 0.116: python3 byg-0.117.py ind.html ud.html
# Runde skåle: hver kontur er otte cirkelbuer (sider, hjørner, ender), så alle tilskuerrækker kan ligge parallelt med den
import sys
h=open(sys.argv[1]).read()
def one(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]);h=h.replace(a,b)
one('Sensible 0.116','Sensible 0.117',2)
# hvor rund den enkelte skål er (1 = næsten oval)
RUND={'Arsenal':1,'Brighton':.75,'Manchester City':1,'Tottenham Hotspur':.7,'Paris Saint-Germain':.85,'Barcelona':1,'Bayern München':1,'Atlético Madrid':1,'RB Leipzig':1,'Sporting CP':.85,'Real Betis':1,'VfB Stuttgart':1,'Porto':.6,'Galatasaray':.75,'Feyenoord':1,'Lille':.3,'Hull City':.25,'Coventry City':.25,'Slavia Praha':.15}
for n,v in RUND.items():
    i=h.index("\n'"+n+"':{d:")+1;j=h.index('{d:',i);h=h[:j]+'{ru:%s,d:'%v+h[j+3:]
i=h.index("\n'Arsenal':{");j=h.index('fagv:[1,1,0,0]',i);h=h[:j]+'fagv:[1,1,1,1]'+h[j+14:]
# --- opsætning ---
i=h.index("const b=SPC.bane?1:0;BX0=");e=h.index("}",i)
h=h[:i]+"""const b=SPC.bane?1:0,ru=SPC.ru||0;SK=b||ru?1:0;const gx=b?BANX:ru?(ru<.5?20:30+26*ru):0,gy=b?BANY:gx;BX0=PX0-gx;BX1=PX1+gx;BY0=PY0-gy;BY1=PY1+gy;if(ru&&BKS!==st){BKS=st;BK.clear();F0=null;F9=null}"""+h[e:]
one("let UD=[0,0,0,0];","let UD=[0,0,0,0],SK=0,BKS=null,F0=null,F9=null;const BK=new Map();")
i=h.index("// oval: y inden for ±OVS");e=h.index("function olV0(dv){",i)
h=h[:i]+"""// skål af otte buer: midtpunkter og radier for siden (Rs), enden (Rt) og hjørnet (r)
function bueK(A,B,Rs,Rt,r){const c1=A-Rs,c2=B-Rt,a=Rs-r,b=Rt-r,d=Math.hypot(c1,c2),m=(a*a-b*b+d*d)/(2*d),H9=Math.sqrt(Math.max(0,a*a-m*m)),ux=-c1/d,uy=c2/d,X=c1+ux*m,Y=uy*m;let px=X-uy*H9,py=Y+ux*H9;if(px+py<X+uy*H9+Y-ux*H9){px=X+uy*H9;py=Y-ux*H9}return{Rs,Rt,r,c1,c2,px,py,al:Math.atan2(py,px-c1),be:Math.atan2(py-c2,px)}}
function bueAf(dv){const k=dv.map(v=>Math.round(v)).join();let q=BK.get(k);if(q)return q;const ru=SPC.ru,mx=(a,b,t)=>a*Math.pow(b/a,t),hw=(BX1-BX0)/2,hh=(BY1-BY0)/2;q=[];for(const sy of[1,0])for(const sx of[1,0]){const dx=dv[sx?1:0],dy=dv[sy?3:2],t=clamp((dx+dy)/2/420,0,1.15);q.push(ru<.5?bueK(hw+dx,hh+dy,mx(14000,9000,t),mx(11000,7000,t),mx(100,330,t)):bueK(hw+dx,hh+dy,mx(5200-1900*ru,2900-900*ru,t),mx(4200-1700*ru,2300-800*ru,t),mx(110+45*ru,250+330*ru,t)))}
 // q: [højre-ned, venstre-ned, højre-op, venstre-op]
 BK.set(k,q);return q}
const buQ=(K,x,y)=>K[(y>=0?0:2)+(x>=0?0:1)];
function buPt(K,th,c){const C=Math.cos(th),Q=Math.sin(th),q=buQ(K,C,Q),f=Math.atan2(Math.abs(Q),Math.abs(C));let x,y;if(f<q.al){x=q.c1+(q.Rs+c)*Math.cos(f);y=(q.Rs+c)*Math.sin(f)}else if(f<=q.be){x=q.px+(q.r+c)*Math.cos(f);y=q.py+(q.r+c)*Math.sin(f)}else{x=(q.Rt+c)*Math.cos(f);y=q.c2+(q.Rt+c)*Math.sin(f)}return[W/2+(C<0?-x:x),(BY0+BY1)/2+(Q<0?-y:y)]}
function buSti(K,c){const X=W/2,Y=(BY0+BY1)/2,P=Math.PI;const kv=(q,sx,sy,om)=>{const A=f=>sx>0?(sy>0?f:-f):(sy>0?P-f:P+f),S=[[q.c1,0,q.Rs,0,q.al],[q.px,q.py,q.r,q.al,q.be],[0,q.c2,q.Rt,q.be,P/2]];if(om)S.reverse();for(const[a,b,R,f0,f1]of S)g.arc(X+sx*a,Y+sy*b,R+c,A(om?f1:f0),A(om?f0:f1))};g.moveTo(X+K[0].c1+K[0].Rs+c,Y);kv(K[0],1,1,0);kv(K[1],-1,1,1);kv(K[3],-1,-1,0);kv(K[2],1,-1,1);g.closePath()}
// afstand fra konturen, minus er indenfor
function buAfst(K,x,y){x-=W/2;y-=(BY0+BY1)/2;const q=buQ(K,x,y),X=Math.abs(x),Y=Math.abs(y),v=Math.atan2(Y-q.py,X-q.px);return v>=q.al&&v<=q.be?Math.hypot(X-q.px,Y-q.py)-q.r:v<q.al&&v>q.al-2.2?Math.hypot(X-q.c1,Y)-q.Rs:Math.hypot(X,Y-q.c2)-q.Rt}
const FOR0=()=>F0||(F0=bueAf([0,0,0,0])),buL=(q,f)=>q.Rs*Math.min(f,q.al)+q.r*clamp(f-q.al,0,q.be-q.al)+q.Rt*Math.max(0,f-q.be),buF=(q,l)=>{const a=q.Rs*q.al,b=a+q.r*(q.be-q.al);return l<a?l/q.Rs:l<b?q.al+(l-a)/q.r:q.be+(l-b)/q.Rt};
// u 0..1 rundt langs forkanten -> retning
function skaalT(u){if(SPC.bane)return u*Math.PI*2;const q=FOR0()[0],L=buL(q,Math.PI/2);u=(u%1+1)%1*4;const n=Math.floor(u),v=u-n,f=buF(q,(n%2?1-v:v)*L);return n==0?f:n==1?Math.PI-f:n==2?Math.PI+f:-f}
// oval: y inden for ±OVS er lige, resten er en halv ellipse. th 0..2π, c er afstanden ud fra forkanten
function skaalP(th,c){if(SPC.ru)return buPt(FOR0(),th,c);const cx9=W/2,cy9=(BY0+BY1)/2,a=(BX1-BX0)/2+c,b=(BY1-BY0)/2-OVS+c,C=Math.cos(th),Q=Math.sin(th);return[cx9+a*C,cy9+(Q<0?-OVS:OVS)*(Math.abs(Q)<1e-9?0:1)+b*Q]}
function oval9(c,d){if(SPC.ru){buSti(FOR0(),c);return}const cx9=W/2,cy9=(BY0+BY1)/2,a=(BX1-BX0)/2+c,b=(BY1-BY0)/2-OVS+(d==null?c:d);g.moveTo(cx9+a,cy9+OVS);g.ellipse(cx9,cy9+OVS,a,b,0,0,Math.PI);g.lineTo(cx9-a,cy9-OVS);g.ellipse(cx9,cy9-OVS,a,b,0,Math.PI,Math.PI*2);g.closePath()}
const kant=()=>{SK?oval9(0):g.rect(BX0,BY0,BX1-BX0,BY1-BY0)};
function olV(dv){if(SPC.ru){buSti(bueAf(dv),0);return}if(SPC.bane){oval9((dv[0]+dv[1])/2,(dv[2]+dv[3])/2);return}olV0(dv)}
"""+h[e:]
one(" if(SPC.bane){const A=(a[0]+a[1]"," if(SPC.ru){const K=bueAf(a),Z=bueAf(b);Z.forEach((q,i)=>{const sx=i%2?-1:1,sy=i<2?1:-1,L=buL(q,Math.PI/2),n=Math.max(2,Math.round(L/sp));for(let j=0;j<n;j++){const f=buF(q,(j+.5)/n*L),t=Math.atan2(sy*Math.sin(f),sx*Math.cos(f)),p=buPt(K,t,0),e=buPt(Z,t,0);ln(p[0],p[1],e[0],e[1])}});g.stroke();return}\n if(SPC.bane){const A=(a[0]+a[1]")
# --- tilskuerne ---
i=h.index("// hvilken side og hvor langt henne på den");e=h.index("function strimmel(n,k,r){",i)
h=h[:i]+"""// hvilken side og hvor langt henne på den: målt langs forkanten
const buM=q=>(q.al+q.be)/2;
function buKQ(th){const q=FOR0()[0];if(!F9){const m=buM(q);F9=[m,buL(q,m),buL(q,Math.PI/2)]}const C=Math.cos(th),Q=Math.sin(th),f=Math.atan2(Math.abs(Q),Math.abs(C)),l=buL(q,f),[m,M9,T9]=F9;if(f<m){const u=.5*l/M9;return[C<0?0:1,.5+(Q<0?-u:u)]}const u=.5*(T9-l)/(T9-M9);return[Q<0?2:3,.5+(C<0?-u:u)]}
function skaalTh(k,p){if(SPC.bane)return k<2?(k?0:Math.PI):(k==2?-1:1)*Math.PI*(1-p);const q=FOR0()[0],M9=buL(q,buM(q)),T9=buL(q,Math.PI/2),v=p-.5,s=v<0?-1:1;if(k<2){const f=buF(q,Math.abs(v)*2*M9);return Math.atan2(s*Math.sin(f),(k?1:-1)*Math.cos(f))}const f=buF(q,T9-Math.abs(v)*2*(T9-M9));return Math.atan2((k==3?1:-1)*Math.sin(f),s*Math.cos(f))}
const skaalQ=(x,y,nx,ny)=>{if(SPC.ru)return buKQ(Math.atan2(ny,nx));const cy9=(BY0+BY1)/2;if(Math.abs(y-cy9)<=OVS)return[x<W/2?0:1,(y-cy9+OVS)/(2*OVS)];const s=y<cy9?-1:1,a=(BX1-BX0)/2,b=(BY1-BY0)/2-OVS,t=Math.atan2(Math.abs(y-cy9-s*OVS)/b,(x-W/2)/a);return[s<0?2:3,1-t/Math.PI]};
const skaalZ=(z,k,q,c)=>!!z&&AK[z[0]]==k&&q>=z[1]&&q<=z[2]&&(c==null||!z[3]||(z[3]=='n')==(c<skaalE(k)[0]));
// ringkanterne ligger ens på sider med lige mange ringe, så de mødes i hjørnerne
const skaalE=k=>{let n=0,s=0;for(let i=0;i<4;i++)if(SPC.tr[i]==SPC.tr[k]){s+=DP[i];n++}return etager(k).map(v=>v/DP[k]*s/n)};
let SAEDER=null; // pladserne regnes ud én gang pr. kamp og bruges af alle felter
function* skaal(r,s,f,H,st){const sp=SPC,ru=sp.ru,gns=(DP[0]+DP[1]+DP[2]+DP[3])/4,dp=ru?Math.max(...DP):gns,FR=[0,1,2,3].map(skaalE),ens=new Set(sp.tr).size==1,cy9=(BY0+BY1)/2,a0=(BX1-BX0)/2,b0=(BY1-BY0)/2-OVS,top=gns*(1-sp.rc[2])+9,rd=8.3,K0=ru?FOR0():null,KT=ru?bueAf(DP):null,gl=sp.tt=='glas'||sp.tt=='glasalt',hel=sp.rc.every(v=>v),KI=ru?bueAf(DP.map((v,k)=>sp.rc[k]?v*(1-sp.rc[k])+(gl?(v*sp.rc[k]+UD[k]-v)*.4:0)+7:hel?v:v)):null;let av=st.away||[];if(!Array.isArray(av[0]))av=[av];
 const ring=(c0,c1,col)=>{g.beginPath();oval9(c1);oval9(c0);g.fillStyle=col;g.fill('evenodd')},
  // en ring på kun én side, fra hjørnemidte til hjørnemidte
  del=(k,c0,c1,col)=>{const N=26;g.beginPath();for(let i=0;i<=N;i++){const p=skaalP(skaalTh(k,Math.min(.9999,Math.max(.0001,i/N))),c1);i?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1])}for(let i=N;i>=0;i--){const p=skaalP(skaalTh(k,Math.min(.9999,Math.max(.0001,i/N))),c0);g.lineTo(p[0],p[1])}g.closePath();g.fillStyle=col;g.fill()},
  RG=(fn)=>{if(ens&&!(sp.gl))fn(0,FR[0],ring);else for(let k=0;k<4;k++)fn(k,FR[k],(a,b,c)=>del(k,a,b,c))};
 g.fillStyle=sp.st&&!sp.st.every(v=>!v)?'#5d626a':'#474b54';g.beginPath();olV(DP);oval9(0);g.fill('evenodd');const rows=[];for(let c=13;c<dp-2;c+=rd)rows.push(c);
 const synl=rows.filter(c=>c<gns*(ru?1:1-sp.rc[2])+12);for(const[o,w,col]of[[rd*.28,rd*.45,'rgba(0,0,0,.3)'],[-rd*.35,rd*.3,'rgba(255,255,255,.07)']]){g.beginPath();for(const c of synl)oval9(c+o);g.strokeStyle=col;g.lineWidth=w;g.stroke()}yield;
 const GB=k=>sp.gl&&sp.gl[k]?[gns*sp.gl[k],gns*sp.gl[k]+15]:null,bg=ru&&sp.bog?BOG(sp.bog[1]):null,bk=bg?AK[sp.bog[0]]:-1,nr1=bg?rows.filter(c=>c<(FR[bk][0]||dp)).length:0,br=bg?Math.max(1,Math.floor((Math.min(nr1,Math.max(9,nr1))-7)/2)):0,
  bogst=(k,ri,j)=>{if(k!=bk)return 0;const i=(k==0?-j:j)+Math.floor(bg.length/2),y=br+6-ri;if(i<-2||i>bg.length+1||y<-1||y>7)return 0;return y>=0&&y<7&&i>=0&&i<bg.length&&(bg[i]>>y&1)?2:1};
 let O;if(SAEDER&&SAEDER.key===KEY)O=SAEDER.O;else{O=[];const NG9=13;let ri=-1;
 for(const c of rows){ri++;if(!ru&&c>top)break;const put=(x,y,lod,gn,nx,ny,j)=>{const[k,q]=skaalQ(x-nx*c,y-ny*c,nx,ny),fr=FR[k];for(const e of fr)if(c>e-3&&c<e+10)return;const G9=GB(k);if(G9&&c>G9[0]-4&&c<G9[1]+4)return;if(sp.tom&&c>gns*sp.tom)return;if(ru&&(buAfst(KI,x,y)>0||buAfst(KT,x,y)>-4))return;const bo=j==null||!bg?0:bogst(k,ri,j);
   if(gn&&!bo){O.push([y,0,x,y,nx,ny]);return}const u=av.some(z=>skaalZ(z,k,q,c)),e=.009;if(u!=av.some(z=>skaalZ(z,k,q-e,c))||u!=av.some(z=>skaalZ(z,k,q+e,c))){O.push([y,2,x,y,(ri+lod)%2,nx,ny]);return}const R=rs((Math.abs(lod)*7919+ri*104729+(x>W/2?31337:0)+(y>cy9?77777:0))%2147483000+11);R();O.push([y,1,x,y,R(),R(),R(),u?1-H:H,u||skaalZ(sp.fan,k,q)?1:0,nx,ny,u?0:bo,k])};
  if(ru){const q=K0[0],P=Math.PI,gen=(R,f0,f1,mk,lange,base)=>{const n=Math.floor(R*(f1-f0)/7.9);if(lange){const m=Math.floor(R*f1/7.9);for(let j=-m;j<=m;j++){const f=(j+(ri%2?.5:0))*7.9/R,l=((f*base+47+9400)%94+94)%94;if(Math.abs(f)<f1)mk(f,j,l<9,j)}}else{const na=Math.max(1,Math.round((base+110)*(f1-f0)/94)),w=(f1-f0)/na;for(let i=0;i<n;i++){const f=f0+(i+.5+(ri%2?.25:-.25))*(f1-f0)/n,d=Math.abs((f-f0)/w-Math.round((f-f0)/w))*w*R;mk(f,i,d<5)}}};
   for(const s9 of[-1,1]){gen(q.Rs+c,0,q.al,(f,j,gn,b)=>put(W/2+s9*(q.c1+(q.Rs+c)*Math.cos(f)),cy9+(q.Rs+c)*Math.sin(f),j+500,gn,s9*Math.cos(f),Math.sin(f),b),1,q.Rs);gen(q.Rt+c,0,P/2-q.be,(f,j,gn)=>put(W/2+(q.Rt+c)*Math.sin(f),cy9+s9*(q.c2+(q.Rt+c)*Math.cos(f)),j+900,gn,Math.sin(f),s9*Math.cos(f)),1,q.Rt);for(const s8 of[-1,1])gen(q.r+c,q.al,q.be,(f,j,gn)=>put(W/2+s8*(q.px+(q.r+c)*Math.cos(f)),cy9+s9*(q.py+(q.r+c)*Math.sin(f)),j+1500,gn,s8*Math.cos(f),s9*Math.sin(f)),0,q.r)}}
  else{const a=a0+c,b=b0+c;for(let i=0;i<Math.floor(2*OVS/7.9);i++){const y=cy9-OVS+(i+(ri%2?.5:0))*7.9+3,g9=((y-cy9+5000)%98)<10;put(W/2-a,y,i,g9,-1,0);put(W/2+a,y,i,g9,1,0)}
   for(const s9 of[-1,1]){let t=.004,i=0;while(t<Math.PI){const nx=Math.cos(t),ny=s9*Math.sin(t),arc=Math.hypot(a*Math.sin(t),b*Math.cos(t)),w=t/Math.PI*(NG9*2),d=Math.abs(w-Math.round(w))*Math.PI/(NG9*2)*arc;put(W/2+a*nx,cy9+s9*(OVS+b*Math.sin(t)),i++,d<5,nx,ny);t+=7.9/arc}}}
  if(!(ri%4))yield}
 yield;O.sort((p,q)=>p[0]-q[0]);SAEDER={key:KEY,O}}
 let nr=0;for(const e of O){const x=e[2],y=e[3];if(x<r.x-14||x>r.x+r.w+14||y<r.y-6||y>r.y+r.h+26)continue;if(!(++nr%14))yield;if(!e[1]){g.save();g.translate(x,y);g.rotate(Math.atan2(e[5],e[4]));g.fillStyle='#a3a7ae';g.fillRect(-4.6,-4.7,9.2,9.4);g.fillStyle='rgba(0,0,0,.26)';g.fillRect(-4.6,-4.7,1.5,9.4);g.fillStyle='rgba(255,214,60,.7)';g.fillRect(3.4,-4.7,.8,9.4);g.restore();continue}
  const nx=e[1]==2?e[5]:e[9],ny=e[1]==2?e[6]:e[10],dir=Math.abs(nx)>.72?(nx<0?'r':'l'):ny<0?'f':'b';if(e[1]==2){if(e[4])g.drawImage(tilsk(H,90,0,dir,'#d6f21f'),x-TW/2,y-THH+3.4,TW,THH);g.strokeStyle='rgba(225,232,240,.85)';g.lineWidth=1;g.beginPath();g.moveTo(x-nx*4.5,y-ny*4.5);g.lineTo(x+nx*4.5,y+ny*4.5);g.stroke();continue}
  const u=e[4],u2=e[5],u3=e[6],tm=e[7],Z=e[8],bo=e[11],k=e[12],seat=sp.sd?sp.sd[k]||sp.sd[0]:TM[H][1];
  if(bo){const bc=sp.bog[bo+1];g.save();g.translate(x,y-.8);g.rotate(Math.atan2(ny,nx));g.fillStyle=dk(bc,.8);g.fillRect(-4.3,-4.1,8.7,8.2);g.fillStyle=bc;g.fillRect(-4.3,-4.1,bo==2?7.4:5.8,8.2);g.restore();if(bo==2||u3<.25)continue}
  else if(!(sp.st&&sp.st[k])){const sf=Array.isArray(seat)?seat[Math.floor(u3*seat.length)]:seat;g.fillStyle=dk(sf,.5);g.fillRect(x-3.3,y-3.4,6.6,5.6);g.fillStyle=dk(sf,.92);g.fillRect(x-3.1,y-3.8,6.2,3)}if(!bo&&u<(Z?.012:.06))continue;
  const glad=s&&s-1==tm,trist=s&&!glad;let pose=glad?(u2<.52?1:u2<.68?2:u2<.86?4:3):trist?0:Z?(u2<.14?1:u2<.3?2:u2<.42?4:u2<.7?3:0):(u2<.02?1:u2<.045?2:u2<.14?3:0),ju=0;if(glad)ju=f?u3*3:(1-u3)*3;else if(!trist&&f){if(Z)ju=(u3>.4)*1.3;else{if(pose==3)pose=0;else if(u3<.06)pose=3;ju=u3>.86?.6:0}}
  g.drawImage(bo?tilsk(tm,Math.floor(u*997)%9,pose==2||pose==3?0:pose,dir,sp.bog[2]):tilsk(tm,Math.floor(u*997)%28,pose,dir),x-TW/2,y-THH+3.4-ju,TW,THH)}yield;
 // ringkanter med lysbånd, mundinger, forkant og bannere
 const drej=(p,q)=>Math.atan2(q,p)+Math.PI/2,skilt=(th,c,fn)=>{const p=skaalP(th,c),nx=Math.cos(th),ny=Math.sin(th);if(p[0]<r.x-190||p[0]>r.x+r.w+190||p[1]<r.y-190||p[1]>r.y+r.h+190)return;g.save();g.translate(p[0],p[1]);g.rotate(drej(nx,ny)+(ny>(ru?.5:.05)?Math.PI:0));fn();g.restore()};
 // glasfront med loger
 if(sp.gl)for(let k=0;k<4;k++){const G9=GB(k);if(!G9)continue;del(k,G9[0]-2,G9[1]+2,'#c4cad3');del(k,G9[0],G9[1],'#16202f');const n=k<2?88:68;for(let i=0;i<n;i++){const t0=skaalTh(k,clamp((i+.08)/n,.0001,.9999)),t1=skaalTh(k,clamp((i+.92)/n,.0001,.9999)),a=skaalP(t0,G9[0]+1.4),b=skaalP(t1,G9[0]+1.4),c=skaalP(t1,G9[1]-1.4),d=skaalP(t0,G9[1]-1.4);if(a[0]<r.x-30||a[0]>r.x+r.w+30||a[1]<r.y-30||a[1]>r.y+r.h+30)continue;g.fillStyle=(i&3)?'rgba(255,226,160,.72)':'rgba(140,185,225,.65)';g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.lineTo(c[0],c[1]);g.lineTo(d[0],d[1]);g.fill()}yield}
 RG((k0,fr,rg)=>{for(const q of fr){for(let i=0;i<6;i++)rg(q-3-i*2.2,q-3,'rgba(0,0,8,.1)');rg(q-3,q+7,'#d4d8df');rg(q-1,q+4.6,sp.bc||'#0c1230');rg(q+7,q+8.2,'#f4f6f9')}});yield;
 for(let i=0;i<56;i++){const th=skaalT((i+.5)/56),k=skaalQ(...skaalP(th,0),Math.cos(th),Math.sin(th))[0],nv=String(st.team&&sp.tx[k]||TM[H][0]).toUpperCase();for(const q of FR[k])skilt(th,q+1.9,()=>{g.font='bold 4.6px Arial,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillStyle=i%2?'#ffe27a':'#ffffff';g.fillText(i%2?nv:'KOM SÅ!',0,.2)})}
 for(let i=0;i<30;i++){const th=skaalT((i+.5)/30),k=skaalQ(...skaalP(th,0),Math.cos(th),Math.sin(th))[0],q=FR[k][0];if(!q||GB(k)&&Math.abs(GB(k)[0]-q-18)<24)continue;skilt(th,q+18,()=>{g.fillStyle='#b9bdc5';g.fillRect(-10.8,-9.8,21.6,19.6);g.fillStyle='#14171e';g.fillRect(-9,-8,18,16);g.fillStyle='rgba(120,130,150,.35)';g.fillRect(-9,-8,18,5)})}
 yield;ring(0,5,'#c9cdd5');ring(0,1.4,'#8b919c');ring(4,5,'#f6f7f9');ring(5,8.4,'rgba(170,215,240,.35)');ring(8.4,9.4,'#f2f4f7');
 const mod=c=>lys(c)?'#10131c':'#ffffff',c2=t=>TM[t][2]!=TM[t][1]&&Math.abs(lumOf(TM[t][2])-lumOf(TM[t][1]))>.3?TM[t][2]:mod(TM[t][1]),ban=(z,t,A,B9)=>{const k=z&&AK[z[0]];if(!z||!ru&&k<2)return;const m=(z[1]+z[2])/2,th=skaalTh(k,m),w=t.length*10+26;skilt(th,z[3]=='o'&&FR[k][0]?FR[k][0]+2:5,()=>{g.fillStyle='rgba(0,0,0,.35)';g.fillRect(-w/2+1,-4.4,w,12);g.fillStyle=A;g.fillRect(-w/2,-5.6,w,12);g.fillStyle=B9;g.fillRect(-w/2,-5.6,w,1.2);g.fillRect(-w/2,5.2,w,1.2);g.font='900 9px Arial,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(t,0,.7,w-6)})};
 if(sp.fan)ban(sp.fan,sp.fan[3],TM[H][1],c2(H));ban(av[0],String(TM[1-H][0]).toUpperCase(),TM[1-H][1],c2(1-H));yield}
"""+h[e:]
one("if(sp.bane)yield* skaal(r,s,f,H,st);for(let k=sp.bane?4:0;","if(SK)yield* skaal(r,s,f,H,st);for(let k=SK?4:0;")
# kanten mellem græs og tribune
one("if(sp.bane)yield* loebebane(r);","if(sp.bane)yield* loebebane(r);else if(sp.ru){g.fillStyle='#24602a';g.beginPath();oval9(0);g.fill();g.fillStyle='#6d727b';g.beginPath();oval9(0);oval9(-15);g.fill('evenodd');g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=1;g.beginPath();oval9(-15);g.stroke()}")
# øvrige steder der før kun kendte løbebaneovalen
one("const sp0=SPC.bane,","const sp0=SK,KU=SPC.ru?bueAf(UD):null,");one("sp0?skaalP(q()*2*Math.PI,UD[0]+10+q()*24)","sp0?(KU?buPt(KU,skaalT(q()),10+q()*24):skaalP(q()*2*Math.PI,UD[0]+10+q()*24))")
one("ba=SPC.bane,th=(k*13+i+.5)/52*Math.PI*2,","ba=SK,th=skaalT((k*13+i+.5)/52),")
one("const e=skaalP(th,0),[kk,qq]=skaalQ(e[0],e[1]);","const e=skaalP(th,0),[kk,qq]=skaalQ(e[0],e[1],Math.cos(th),Math.sin(th));")
one("if(SPC.bane){let av=(STAD[SI]","if(SK){let av=(STAD[SI]");one("const t=(i+.5)/240*Math.PI*2,e=skaalP(t,0),p=skaalP(t,DP[2]*.35),[k,u]=skaalQ(e[0],e[1]);","const t=skaalT((i+.5)/240),e=skaalP(t,0),p=skaalP(t,DP[2]*.35),[k,u]=skaalQ(e[0],e[1],Math.cos(t),Math.sin(t));")
one("const ind=SPC.bane?84:0;","const ind=SK?84:0;")
one("if((setSpec(st),SPC).bane){","if((setSpec(st),SK)){");one("x.roundRect(-MX,-MT,w,h2,84)","x.roundRect(-MX,-MT,w,h2,SPC.bane?84:58)")
one("L=(sp.bane?(z.v?860:470):","L=(SK?(z.v?(sp.bane?860:760):470):")
one("if(sp.bane){const t=x<0?-Math.PI*.75:Math.PI*.25,p=skaalP(t,ci[0]+4);","if(SK){const t=x<0?-Math.PI*.75:Math.PI*.25,p=sp.ru?buPt(bueAf(ci),t,6):skaalP(t,ci[0]+4);")
one("fc=sp.fc||'#eef1f5';","fc=sp.fc||'#eef1f5';if(sp.ru){const K=bueAf(ud),lim=(l0,d)=>{let l=l0;for(let i=0;i<200;i++){const p=z.XY(l+d*8,(c0+c1)/2);if(buAfst(K,p[0],p[1])>-10)break;l+=d*8}return l},m=z.v?(BY0+BY1)/2:W/2;ab=[lim(m,-1),lim(m,1)]}else ab=[a,b];")
one("a=(z.v?BY0:BX0)+o,b=(z.v?BY1:BX1)-o,c0=ci[k]+3,c1=ci[k]+17,fc","a=(z.v?BY0:BX0)+o,b=(z.v?BY1:BX1)-o,c0=ci[k]+(sp.ru?16:3),c1=ci[k]+(sp.ru?34:17),fc")
one("for(const s of[0,1]){g.save();if(!s)g.translate(5,7);","{const[a,b]=ab;for(const s of[0,1]){g.save();if(!s)g.translate(5,7);")
one("P(b,c1+1.6);g.stroke()}g.restore()}yield}","P(b,c1+1.6);g.stroke()}g.restore()}}yield}")
one("function* tagpynt(st,ci,ud){const sp=SPC;","function* tagpynt(st,ci,ud){let ab;const sp=SPC;")
one("else if(SPC.bane){const m=(ci[0]+ci[2])/2","else if(SPC.ru){const K=bueAf(ci),n=c.k=='u'?52:Math.round((c.L+c.R+c.T+c.B)*1.05);for(let i=0;i<n;i++){const t=skaalT((i+.5)/n),p=buPt(K,t,0);G.push({x:p[0],y:p[1],dx:-Math.cos(t),dy:-Math.sin(t)})}}\n else if(SPC.bane){const m=(ci[0]+ci[2])/2")
# enkelttag på en rund skål klippes til skålens kant
one("for(const fo of mk){g.save();","for(const fo of mk){g.save();if(!hel&&SPC.ru){g.beginPath();olV(UD);g.clip()}")
# master og kabler følger buen
one("  for(let i=0;i<8;i++){const y=BY0+(BY1-BY0)*(i+.5)/8;m(","  if(sp.ru){const K=bueAf(o.map((v,k)=>v+(UD[k]-v)*.6)),I=bueAf(ci);for(let i=0;i<28;i++){const t=skaalT((i+.5)/28),p=buPt(K,t,0);for(const s of[1,0]){g.strokeStyle=s?'rgba(0,0,0,.3)':sp.kab;g.lineWidth=s?1.6:1.4;g.beginPath();for(const w of[-.03,0,.03]){const e=buPt(I,skaalT((i+.5)/28+w*.35),2);g.moveTo(p[0]+s*3,p[1]+s*4);g.lineTo(e[0]+s*3,e[1]+s*4)}g.stroke()}g.fillStyle='rgba(0,0,0,.4)';g.beginPath();g.arc(p[0]+3,p[1]+4,6.5,0,7);g.fill();g.fillStyle=sp.kab;g.beginPath();g.arc(p[0],p[1],6,0,7);g.fill();g.fillStyle='rgba(0,0,0,.25)';g.beginPath();g.arc(p[0]+1,p[1]+1,2.6,0,7);g.fill()}yield;return}\n  for(let i=0;i<8;i++){const y=BY0+(BY1-BY0)*(i+.5)/8;m(")
# --- jubelbilleder: kun de synlige pladser tegnes, resten ligger allerede i det rolige billede ---
i=h.index("function* mal(r,s,f){");i=h.index(" yield* omgiv(r,sp.om||'by');",i);e=h.index(" g.save();g.beginPath();olV(DP);kant();g.clip('evenodd');",i)
h=h[:i]+" const IND=DP.map((v,k)=>ro[k]?v*(1-ro[k])+1:v);if(!s){\n"+h[i:e]+" }\n"+h[e:]
one(" g.save();g.beginPath();olV(DP);kant();g.clip('evenodd');"," g.save();g.beginPath();olV(s?IND:DP);kant();g.clip('evenodd');")
one(" // endevægge, hvor tribunen stopper"," if(s){g.save();g.beginPath();olV(IND);kant();g.clip('evenodd');if(sp.gitter)yield* pynt([],[]);if(ro.some(v=>v))yield* tagpynt(st,DP.map((v,k)=>ro[k]?v*(1-ro[k]):v),UD.map((v,k)=>ro[k]?v+4:v));yield* bygn(st,r);g.restore();return}\n // endevægge, hvor tribunen stopper")
one("S.intro>186?24:11","S.intro>186?32:11")
open(sys.argv[2],'w').write(h)

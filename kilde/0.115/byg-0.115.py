# Bygger Sensible 0.115 ud fra 0.114: python3 byg-0.115.py ind.html ud.html
import sys,data
h=open(sys.argv[1]).read()
def one(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:110]);h=h.replace(a,b)
one('Sensible 0.114','Sensible 0.115',2)
# --- data ---
i=h.index("const SPEC={\n'Arsenal'")+len("const SPEC={\n");e=h.index("\n// d er her tribunens",i)
h=h[:i]+',\n'.join(data.SPJ)+','+h[e:]
i=h.index("'Arsenal':{k:'r'");e=h.index('};\nfunction lysKilder',i);h=h[:i]+',\n'.join(data.LYJ)+h[e:]
i=h.index("const STN=[")+len("const STN=[");e=h.index('];\nfor(const[team,n,tn,cap,away]of STN)',i);h=h[:i]+',\n'.join(data.SLJ)+h[e:]
# --- plads til løbebane mellem bane og tribune ---
one("const MX=40,MT=72,MB=46,BX0=-MX,BX1=W+MX,BY0=T-MT,BY1=B+MB;","const MX=40,MT=72,MB=46,PX0=-MX,PX1=W+MX,PY0=T-MT,PY1=B+MB,BANX=112,BANY=176;let BX0=PX0,BX1=PX1,BY0=PY0,BY1=PY1;")
one("SPC=q[0];DP=q[1]}","SPC=q[0];DP=q[1];const b=SPC.bane?1:0;BX0=PX0-b*BANX;BX1=PX1+b*BANX;BY0=PY0-b*BANY;BY1=PY1+b*BANY}")
one("del(x0,x1,230,(x,w)=>{FL.push({x,y:y0,w,h:BY0-y0});FL.push({x,y:BY1,w,h:y1-BY1})});del(BY0,BY1,230,(y,h)=>{FL.push({x:x0,y,w:BX0-x0,h});FL.push({x:BX1,y,w:x1-BX1,h})})",
    "del(x0,x1,230,(x,w)=>{FL.push({x,y:y0,w,h:PY0-y0});FL.push({x,y:PY1,w,h:y1-PY1})});del(PY0,PY1,230,(y,h)=>{FL.push({x:x0,y,w:PX0-x0,h});FL.push({x:PX1,y,w:x1-PX1,h})})")
# --- ovale skåle ---
i=h.index("function olV(dv){");e=h.index("\n g.closePath()}",i)
h=h[:i]+"""function olV(dv){const[dL,dR,dT,dB]=dv,cn=SPC.cn,q=SPC.ov||0,x0=BX0-dL,x1=BX1+dR,y0=BY0-dT,y1=BY1+dB,rr=(a,b,t)=>Math.min(a,b)+(t==3?q:0);g.moveTo(W/2,y0);
 {const t=cn[1],r=rr(dT,dR,t);if(t==1||r<3)g.lineTo(x1,y0);else if(t>=2){g.lineTo(x1-r,y0);g.arcTo(x1,y0,x1,y0+r,r)}else{g.lineTo(BX1,y0);g.lineTo(BX1,BY0);g.lineTo(x1,BY0)}}
 {const t=cn[2],r=rr(dR,dB,t);if(t==1||r<3)g.lineTo(x1,y1);else if(t>=2){g.lineTo(x1,y1-r);g.arcTo(x1,y1,x1-r,y1,r)}else{g.lineTo(x1,BY1);g.lineTo(BX1,BY1);g.lineTo(BX1,y1)}}
 {const t=cn[3],r=rr(dB,dL,t);if(t==1||r<3)g.lineTo(x0,y1);else if(t>=2){g.lineTo(x0+r,y1);g.arcTo(x0,y1,x0,y1-r,r)}else{g.lineTo(BX0,y1);g.lineTo(BX0,BY1);g.lineTo(x0,BY1)}}
 {const t=cn[0],r=rr(dL,dT,t);if(t==1||r<3)g.lineTo(x0,y0);else if(t>=2){g.lineTo(x0,y0+r);g.arcTo(x0,y0,x0+r,y0,r)}else{g.lineTo(x0,BY0);g.lineTo(BX0,BY0);g.lineTo(BX0,y0)}}"""+h[e:]
i=h.index("function sideRibs(");e=h.index("g.stroke()}",h.index("cs.forEach(",i))+len("g.stroke()}")
h=h[:i]+"""function sideRibs(f0,f1,sp,dv0,dv1){const a=dv0||DP.map(v=>v*f0),b=dv1||DP.map(v=>v*f1),cn=SPC.cn,q=SPC.ov||0,o=k=>cn[k]==3?q:0;g.beginPath();const ln=(p,q,r,t)=>{g.moveTo(p,q);g.lineTo(r,t)};
 for(let x=BX0+sp/2;x<BX1;x+=sp){if(x>BX0+o(0)&&x<BX1-o(1))ln(x,BY0-a[2],x,BY0-b[2]);if(x>BX0+o(3)&&x<BX1-o(2))ln(x,BY1+a[3],x,BY1+b[3])}
 for(let y=BY0+sp/2;y<BY1;y+=sp){if(y>BY0+o(0)&&y<BY1-o(3))ln(BX0-a[0],y,BX0-b[0],y);if(y>BY0+o(1)&&y<BY1-o(2))ln(BX1+a[1],y,BX1+b[1],y)}
 const cs=[[BX0,BY0,-1,-1,0,2],[BX1,BY0,1,-1,1,2],[BX1,BY1,1,1,1,3],[BX0,BY1,-1,1,0,3]];
 cs.forEach(([cx,cy,sx,sy,ix,iy],k)=>{if(!cn[k])return;if(cn[k]==1){ln(cx+sx*a[ix],cy+sy*a[iy],cx+sx*b[ix],cy+sy*b[iy]);return}
  // rundt hjørne: ribber som stråler ud fra buens centrum
  const pt=(d,th)=>{const r=Math.min(d[ix],d[iy])+o(k),x=cx+sx*(d[ix]-r),y=cy+sy*(d[iy]-r);return[x+sx*r*Math.cos(th),y+sy*r*Math.sin(th)]},n=Math.max(2,Math.round((Math.min(b[ix],b[iy])+o(k))*1.5/sp));
  for(let i=0;i<=n;i++){const th=Math.PI/2*i/n,p=pt(a,th),e=pt(b,th);ln(p[0],p[1],e[0],e[1])}});g.stroke()}"""+h[e:]
# --- udeafsnit, bogstaver, og intet arbejde under taget ---
one("function* mal(r,s,f){","""// bogstaver i tribunen: 5x7 prikker, hver prik er en tilskuer i farvet trøje
const BOG=(()=>{const F={A:'7e1111117e',B:'7f49494936',C:'3e41414122',D:'7f4141221c',E:'7f49494941',F:'7f09090901',G:'3e4149497a',H:'7f0808087f',I:'00417f4100',K:'7f08142241',L:'7f40404040',M:'7f020c027f',N:'7f0408107f',O:'3e4141413e',P:'7f09090906',Q:'3e4151215e',R:'7f09192946',S:'4649494931',T:'01017f0101',U:'3f4040403f',V:'1f2040201f',W:'3f4038403f',X:'6314081463',Y:'0708700807',Z:'6151494543',' ':'000000'};
 return t=>{const o=[];for(const c of t.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'')){const q=F[c]||F[' '];for(let i=0;i<q.length;i+=2)o.push(parseInt(q.substr(i,2),16));o.push(0)}o.pop();return o}})();
function* mal(r,s,f){""")
one("const l0=Math.max(L0,(vert?r.y:r.x)-14)","""const bg=sp.bog&&AK[sp.bog[0]]==k?BOG(sp.bog[1]):null,bl=vert?(BY0+BY1)/2:(BX0+BX1)/2,bi=bg?Math.round((bl-L0)/SX)-Math.floor(bg.length/2):0,nr1=rows.filter(c=>c<(fr[0]||dp)).length,br=bg?Math.max(1,Math.floor((Math.min(nr1,Math.max(9,nr1))-7)/2)):0,
   bogst=(ri,i)=>{if(!bg)return 0;const x=k==0?bg.length-1-(i-bi):i-bi,y=k==3?ri-br:br+6-ri;if(x<-2||x>bg.length+1||y<-1||y>7)return 0;return y>=0&&y<7&&x>=0&&x<bg.length&&(bg[x]>>y&1)?2:1},
   ta=ro[k]>0?dp*(1-ro[k])+(sp.tt=='glas'||sp.tt=='glasalt'?dp*ro[k]*.4:0)+7:1e9,hv=[[0,3],[1,2],[0,1],[3,2]][k],ns=vert?[2,3]:[0,1];
  const skjul=(l,c)=>{if(c>ta)return true;const u=l<(vert?BY0:BX0)?0:l>(vert?BY1:BX1)?1:-1;if(u<0)return false;if(!cn[hv[u]])return true;const w=l<0||u==0?(vert?BY0:BX0)-l:l-(vert?BY1:BX1),n=ns[u];return ro[n]>0&&w>DP[n]*(1-ro[n])+(sp.tt=='glas'||sp.tt=='glasalt'?DP[n]*ro[n]*.4:0)+7};
  const l0=Math.max(L0,(vert?r.y:r.x)-14)""")
one("if(vom(l,c))continue;","if(vom(l,c)&&!bogst(ri,i))continue;")
one("u||iZone(sp.fan,k,l)?1:0])}}","u||iZone(sp.fan,k,l)?1:0,u?0:bogst(ri,i)])}}")
one("if(gang(l)){O.push","if(skjul(l,c))continue;if(gang(l)&&!bogst(ri,i)){O.push")
one("if(u<(Z?.012:sta?.16:.06))continue;","const bo=e[9];if(!bo&&u<(Z?.012:sta?.16:.06))continue;")
one("const glad=s&&s-1==tm,trist","if(bo){const bc=sp.bog[bo+1];g.fillStyle=dk(bc,.8);g.fillRect(x-4.2,y-5,8.4,8.6);g.fillStyle=bc;g.fillRect(x-4.2,y-5,8.4,bo==2?7.4:5.6);if(bo==2){g.fillStyle='rgba(0,0,0,.13)';g.fillRect(x-4.2,y-5,.7,8.6);continue}if(u3<.25)continue}const glad=s&&s-1==tm,trist")
one("g.drawImage(tilsk(tm,Math.floor(u*997)%28,pose,dir),x-TW/2,y-THH+3.4-ju,TW,THH)}\n  yield;","g.drawImage(bo?tilsk(tm,Math.floor(u*997)%9,pose==2||pose==3?0:pose,dir,sp.bog[bo+1]):tilsk(tm,Math.floor(u*997)%28,pose,dir),x-TW/2,y-THH+3.4-ju,TW,THH)}\n  yield;")
# --- forplads, løbebane ---
one("for(const n of['vand','rail'])if(sp[n])strimmel(n,AK[sp[n]]);","yield* forplads(r);for(const n of['vand','rail'])if(sp[n])strimmel(n,AK[sp[n]]);if(sp.bane)yield* loebebane(r);")
one("bar(0,dp,lin(dp*.3,dp,'rgba(0,4,20,0)','rgba(0,4,20,.34)'))}\n g.restore();","bar(0,dp,lin(dp*.3,dp,'rgba(0,4,20,0)','rgba(0,4,20,.34)'))}\n g.restore();if(sp.bane)yield* rundeHj(r,s,f,H);")
one("function strimmel(n,k){","""// belagt forplads med folk på vej ind
function* forplads(r){g.save();g.lineJoin='round';g.strokeStyle='#8d9199';g.lineWidth=84;g.beginPath();olV(DP);g.stroke();g.strokeStyle='#a9adb4';g.lineWidth=72;g.beginPath();olV(DP);g.stroke();g.strokeStyle='rgba(60,66,78,.28)';g.lineWidth=.8;sideRibs(0,0,12,DP,DP.map(v=>v+36));for(const w of[12,24]){g.beginPath();olV(DP.map(v=>v+w));g.stroke()}g.restore();yield;
 const q=rs(991),H=hj(),C=[TM[H][1],TM[H][2],'#2a2f3a','#4a4f58',TM[H][1],TM[1-H][1]];for(let i=0;i<620;i++){const k=Math.floor(q()*4),z=side(k),l=z.L0+q()*(z.L1-z.L0),p=z.XY(l,z.dp+10+q()*24),c=C[Math.floor(q()*6)],v=q();if(p[0]<r.x-6||p[0]>r.x+r.w+6||p[1]<r.y-6||p[1]>r.y+r.h+6)continue;g.fillStyle='rgba(0,0,0,.3)';g.beginPath();g.ellipse(p[0]+1.6,p[1]+1.8,2.8,2,0,0,7);g.fill();g.fillStyle=c;g.beginPath();g.ellipse(p[0],p[1],2.9,1.9,v*3,0,7);g.fill();g.fillStyle=HUD[i%6];g.beginPath();g.arc(p[0],p[1],1.25,0,7);g.fill()}yield}
// løbebane: otte baner med hvide linjer og grønt indenfor
function* loebebane(r){const X0=BX0+10,Y0=BY0+10,w=BX1-BX0-20,h2=BY1-BY0-20,RR=(i,rr)=>{g.beginPath();g.roundRect(X0+i,Y0+i,w-2*i,h2-2*i,Math.max(20,rr-i))};
 g.fillStyle='#5d636c';g.fillRect(BX0,BY0,BX1-BX0,BY1-BY0);g.fillStyle=SPC.bane;RR(0,320);g.fill();yield;const q=rs(5);for(let i=0;i<260;i++){g.fillStyle=q()<.5?'rgba(0,0,0,.05)':'rgba(255,255,255,.05)';g.fillRect(BX0+q()*(BX1-BX0),BY0+q()*(BY1-BY0),30+q()*50,3+q()*5)}
 g.strokeStyle='rgba(255,255,255,.88)';g.lineWidth=1.3;for(let i=0;i<=8;i++){RR(2+i*8.6,320);g.stroke()}g.fillStyle='#2f7d35';RR(73,320);g.fill();g.strokeStyle='#ffffff';g.lineWidth=2;g.stroke();yield;
 for(let i=0;i<14;i++){g.fillStyle=i%2?'rgba(0,20,0,.07)':'rgba(220,255,190,.05)';g.fillRect(BX0+90,BY0+90+i*(BY1-BY0-180)/14,BX1-BX0-180,(BY1-BY0-180)/14)}
 // startnumre, målstreg og længdespringsgrav
 g.fillStyle='#fff';g.font='900 7px Arial,sans-serif';g.textAlign='center';g.textBaseline='middle';for(let i=0;i<8;i++){const x=X0+w-6.4-i*8.6;g.save();g.translate(x,LEN*.72);g.rotate(Math.PI);g.fillText(String(i+1),0,0);g.restore()}g.fillRect(X0+w-71,LEN*.72+9,69,2.4);
 for(const y of[BY0+100,BY1-128]){g.fillStyle=SPC.bane;g.fillRect(W/2-250,y+8,330,12);g.fillStyle='#fff';g.fillRect(W/2+62,y+8,3,12);g.fillStyle='#e2cf9c';g.fillRect(W/2+92,y,120,28);g.strokeStyle='#fff';g.lineWidth=1.4;g.strokeRect(W/2+92,y,120,28)}yield}
// oval forkant: tilskuere fylder de fire hjørner ud mod løbebanen
function* rundeHj(r,s,f,H){const R=170;for(const[x,y,sx,sy]of[[BX0,BY0,1,1],[BX1,BY0,-1,1],[BX1,BY1,-1,-1],[BX0,BY1,1,-1]]){if(x+sx*R/2<r.x-R||x+sx*R/2>r.x+r.w+R||y+sy*R/2<r.y-R||y+sy*R/2>r.y+r.h+R)continue;const cx1=x+sx*R,cy1=y+sy*R,O=[];
  g.save();g.beginPath();g.moveTo(x-sx*11,y-sy*11);g.lineTo(x+sx*(R+2),y-sy*11);g.lineTo(x+sx*(R+2),y);g.arc(cx1,cy1,R,-sy*Math.PI/2,sx>0?Math.PI:0,sx*sy>0);g.lineTo(x-sx*11,y+sy*(R+2));g.closePath();g.fillStyle='#4a4e57';g.fill();g.clip();
  for(let q=R+12;q<R*1.5+14;q+=8.4){g.strokeStyle='rgba(0,0,0,.3)';g.lineWidth=2;g.beginPath();g.arc(cx1,cy1,q+3,0,7);g.stroke();const n=Math.floor(q*1.571/7.9);for(let i=0;i<=n;i++){const a=i/n*Math.PI/2,px=cx1-sx*q*Math.cos(a),py=cy1-sy*q*Math.sin(a);if(sx*(px-x)<-11||sy*(py-y)<-11||i%12==0)continue;const u=rs(i*7919+Math.round(q)*131+17);u();O.push([py,px,u(),u()])}}
  O.sort((a,b)=>a[0]-b[0]);const G=s&&s-1==H;for(const[py,px,u,v]of O)if(u>.06)g.drawImage(tilsk(H,Math.floor(u*997)%28,G?(v<.6?1:4):v<.06?3:0,sy>0?'f':'b'),px-TW/2,py-THH+3.4-(G?(f?v:1-v)*3:0),TW,THH);
  for(const[w,c]of[[6,'#c9cdd5'],[2,'#f4f6f9']]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.arc(cx1,cy1,R+4,0,7);g.stroke()}g.restore();yield}}
function strimmel(n,k){""")
# --- tage ---
one("if(SPC.pude){","""const mel=t=>ci.map((v,k)=>v+(ud[k]-v)*t),TT=SPC.tt,ring=(a,b)=>{g.beginPath();olV(mel(b));olV(mel(a))};
 if(TT=='glas'||TT=='glasalt'){ring(0,TT=='glas'?.4:.93);g.fillStyle='rgba(120,168,205,.62)';g.fill('evenodd');g.fillStyle='rgba(255,255,255,.12)';g.fill('evenodd');g.strokeStyle='rgba(255,255,255,.75)';g.lineWidth=1.1;sideRibs(0,0,15,mel(0),mel(TT=='glas'?.4:.93));for(const t of TT=='glas'?[.13,.27,.4]:[.2,.4,.6,.8,.93]){g.beginPath();olV(mel(t));g.stroke()}yield}
 else if(TT=='metal'){for(let i=0;i<12;i++){ring(i/12,(i+1)/12);g.fillStyle=['rgba(255,255,255,.42)','rgba(120,132,150,.35)','rgba(215,222,232,.3)','rgba(80,92,112,.3)'][i%4];g.fill('evenodd')}yield}
 else if(TT=='beton'){ring(0,1);g.fillStyle='rgba(150,142,126,.35)';g.fill('evenodd');g.strokeStyle='rgba(70,64,54,.5)';g.lineWidth=4;sideRibs(0,0,30,ci,ud);ring(.0,.16);g.fillStyle='rgba(40,50,70,.35)';g.fill('evenodd');yield}
 else if(TT=='sejl'){const Q=(SPC.sp||40)*1.7;g.strokeStyle='rgba(95,106,128,.13)';for(const w of[.62,.46,.3,.16]){g.lineWidth=Q*w;sideRibs(0,0,Q,ci,ud)}g.strokeStyle='#ffffff';g.lineWidth=2;sideRibs(0,0,Q,ci,ud);for(const t of[.06,.16]){for(const[w,c]of[[4,'rgba(40,50,70,.45)'],[2,'#f7f9fb']]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();olV(mel(t));g.stroke()}}g.strokeStyle='rgba(60,70,90,.7)';g.lineWidth=1.2;sideRibs(0,0,Q/4,mel(.06),mel(.16));yield}
 else if(TT=='skyde'){for(const t of[.3,.62]){for(const[w,c]of[[9,'rgba(40,48,64,.5)'],[5,'#f2f4f7']]){g.strokeStyle=c;g.lineWidth=w;g.beginPath();olV(mel(t));g.stroke()}}for(const y of[BY0-ud[2],BY1+ci[3]*1]){const hh=(ud[2]-ci[2])*.86;g.fillStyle='rgba(120,168,205,.4)';g.fillRect(BX0+40,y+4,BX1-BX0-80,hh);g.strokeStyle='rgba(255,255,255,.8)';g.lineWidth=1.4;for(let x=BX0+40;x<BX1-40;x+=26)g.strokeRect(x,y+4,26,hh)}yield}
 if(SPC.pude){""")
one("const sp=SPC.sp||64;g.strokeStyle='rgba(25,32,48,.35)'","const sp=TT=='sejl'||TT=='metal'?400:SPC.sp||64;g.strokeStyle='rgba(25,32,48,.35)'")
one(" if(K9){const S9=SPC;"," yield* tagpynt(st,ci,ud);\n if(K9){const S9=SPC;")
one("// oppustede tage, kabler","""// store dragere langs tagkanten, stadionnavn på taget og storskærme
function* tagpynt(st,ci,ud){const sp=SPC;if(!sp.om)return;const A=TM[hj()];
 for(let k=0;k<4;k++){if(!(sp.fagv&&sp.fagv[k])||!sp.rc[k])continue;const z=side(k),o=sp.cn[0]==3?sp.ov*.55:sp.cn[0]?-ci[k]*.4:0,a=(z.v?BY0:BX0)+o,b=(z.v?BY1:BX1)-o,c0=ci[k]+3,c1=ci[k]+17,fc=sp.fc||'#eef1f5';for(const s of[0,1]){g.save();if(!s)g.translate(5,7);g.strokeStyle=s?fc:'rgba(0,0,10,.32)';g.lineWidth=s?3:4;g.beginPath();const P=(l,c,m)=>{const p=z.XY(l,c);m?g.moveTo(p[0],p[1]):g.lineTo(p[0],p[1])};P(a,c0,1);P(b,c0);P(a,c1,1);P(b,c1);g.stroke();g.lineWidth=1.5;g.beginPath();for(let l=a,i=0;l<b-10;l+=14,i++){P(l,i%2?c0:c1,1);P(Math.min(b,l+14),i%2?c1:c0)}g.stroke();if(s){g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=.7;g.beginPath();P(a,c1+1.6,1);P(b,c1+1.6);g.stroke()}g.restore()}yield}
 // navnet på taget
 const mo=lumOf(sp.rf||'#b9c0ca')<.42,nv=String(st.n||'').toUpperCase();for(const k of[0,1,2]){if(!sp.rc[k])continue;const z=side(k),b=ud[k]-ci[k],fs=Math.min(34,b*.5);if(fs<9)continue;const m=(z.v?(BY0+BY1)/2:W/2),p=z.XY(m,ci[k]+b*(sp.tt=='glas'?.68:.56)),L=(z.v?BY1-BY0:BX1-BX0)*(sp.cn[0]==3?.62:.8);g.save();g.translate(p[0],p[1]);if(z.v)g.rotate(k?Math.PI/2:-Math.PI/2);g.font='900 '+fs+'px Arial,sans-serif';g.textAlign='center';g.textBaseline='middle';try{g.letterSpacing=(fs*.12)+'px'}catch(e){}g.fillStyle=mo?'rgba(0,0,0,.45)':'rgba(255,255,255,.75)';g.fillText(nv,1.4,1.8,L);g.fillStyle=mo?'rgba(255,255,255,.88)':'rgba(28,38,60,.82)';g.fillText(nv,0,0,L);g.restore()}yield;
 // storskærme i to hjørner
 if((st.cap||0)>18000&&sp.cn.every(v=>v))for(const[x,y,a,ix,iy]of[[-1,-1,-Math.PI/4,0,2],[1,1,-Math.PI/4,1,3]]){const o=sp.cn[0]==3?sp.ov*.29:sp.cn[0]==2?0:-14,X=x<0?BX0-ci[ix]*(sp.cn[0]==1?1:.71)+o:BX1+ci[ix]*(sp.cn[0]==1?1:.71)-o,Y=y<0?BY0-ci[iy]*(sp.cn[0]==1?1:.71)+o:BY1+ci[iy]*(sp.cn[0]==1?1:.71)-o;g.save();g.translate(X,Y);g.rotate(a);g.fillStyle='rgba(0,0,0,.4)';g.fillRect(-47,-10,100,32);g.fillStyle='#14171e';g.fillRect(-50,-16,100,32);const G=g.createLinearGradient(-47,0,47,0);G.addColorStop(0,A[1]);G.addColorStop(1,dk(A[1],.55));g.fillStyle=G;g.fillRect(-47,-13,94,26);g.fillStyle=lys(A[1])?'#111318':'#ffffff';g.font='900 11px Arial,sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(String(A[0]).toUpperCase(),0,-4,88);g.font='700 7px Arial,sans-serif';g.fillText('VELKOMMEN',0,7,88);g.fillStyle='rgba(255,255,255,.14)';for(let i=-12;i<13;i+=2.4)g.fillRect(-47,i,94,.7);g.strokeStyle='#c9ced6';g.lineWidth=1.6;g.strokeRect(-50,-16,100,32);g.restore()}yield}
// oppustede tage, kabler""")
one(" else{const[,,w,h2]=p;for(let i=0;i<5;i++)",""" else if(b.t=='baad'){g.save();g.translate(x,y);g.rotate(b.v||.15);g.fillStyle='rgba(255,255,255,.35)';g.beginPath();g.ellipse(0,13,8,20,0,0,7);g.fill();g.fillStyle='#f6f7f9';g.beginPath();g.moveTo(0,-22);g.quadraticCurveTo(9,-6,7,17);g.lineTo(-7,17);g.quadraticCurveTo(-9,-6,0,-22);g.fill();g.fillStyle='#9c6a3c';g.fillRect(-4.5,-4,9,18);g.fillStyle='#22354d';g.fillRect(-5,-7,10,5);g.restore()}
 else if(b.t=='fly'){g.save();g.translate(x+4,y+6);const F=c=>{g.fillStyle=c;g.beginPath();g.ellipse(0,0,4,20,0,0,7);g.fill();g.fillRect(-24,-9,48,9);g.fillRect(-9,15,18,5)};F('rgba(0,10,25,.35)');g.translate(-4,-6);g.fillStyle='#dfe4ea';for(const u of[-8,8]){g.beginPath();g.ellipse(u,-2,2.6,16,0,0,7);g.fill()}F('#fbfcfd');g.fillStyle='#c8102e';g.fillRect(-24,-9,6,9);g.fillRect(18,-9,6,9);g.fillRect(-9,15,18,2);g.fillStyle='#22354d';g.fillRect(-3,-12,6,5);g.restore()}
 else{const[,,w,h2]=p;for(let i=0;i<5;i++)""")
# --- jubelbilleder dækker kun selve tribunen; det rolige billede ligger altid under ---
one("const[q,s,f]=KOE.shift(),k=s?skala()*.8:skala(),c=document.createElement('canvas');","const[q0,s,f]=KOE.shift(),k=s?skala()*.72:skala(),c=document.createElement('canvas'),q=s?indre(q0):q0;if(!q)continue;")
one("JOB={key:q.i+'|'+s+f,c,x,it:mal(q,s,f)}","JOB={key:q0.i+'|'+s+f,c,x,q,it:mal(q,s,f)}")
one("TIL.set(JOB.key,JOB.c)","JOB.c.q=JOB.q;TIL.set(JOB.key,JOB.c)")
one("function byg(ms){","function indre(q){const c=DP.map((v,k)=>SPC.rc[k]?v*(1-SPC.rc[k]*(SPC.tt=='glas'||SPC.tt=='glasalt'?.6:1))+4:v),x=Math.max(q.x,BX0-c[0]),y=Math.max(q.y,BY0-c[2]),X=Math.min(q.x+q.w,BX1+c[1]),Y=Math.min(q.y+q.h,BY1+c[3]);return X-x>2&&Y-y>2?{x,y,w:X-x,h:Y-y,i:q.i}:null}\nfunction byg(ms){")
one("const c=s&&(TIL.get(q.i+'|'+s+ph)||TIL.get(q.i+'|'+s+(1-ph)))||TIL.get(q.i+'|00');if(c)g.drawImage(c,q.x,q.y,q.w+.4,q.h+.4);else","const c=TIL.get(q.i+'|00'),j=s&&(TIL.get(q.i+'|'+s+ph)||TIL.get(q.i+'|'+s+(1-ph)));if(c){g.drawImage(c,q.x,q.y,q.w+.4,q.h+.4);if(j)g.drawImage(j,j.q.x,j.q.y,j.q.w,j.q.h)}else")
# --- kamera: zoomer blødt ud ved de store tribuner og viser dem helt ud ---
one("else ZM=ZM0;\n","else ZM=S.intro===0&&S.mode!='title'?zoomTil():ZM0;\n")
one("function draw(){FIG.nyRamme()","""// tæt på en side- eller mållinje zoomes der lidt ud, og kun så meget tribunen kræver
let ZT=0;function zoomTil(){setSpec(STAD[SI]||STAD[0]);if(FX==null)return ZM0;const s=v=>{v=clamp(v,0,1);return v*v*(3-2*v)},e=(a,n,L,u)=>{const z=s((330-a)/280);return z>0?1-z*(1-clamp(L*u/n/ZM0,.8,1)):1},d=(k,m)=>DP[k]+UDS(k,26)+m,
 z=ZM0*Math.min(e(FX,d(0,-BX0),VW,.56),e(W-FX,d(1,BX1-W),VW,.56),e(FY-T,d(2,T-BY0),VH,.5),e(B-FY,d(3,BY1-B),VH,.5));if(!ZT||(S.cf||0)<4)ZT=ZM0;ZT+=clamp((z-ZT)*.06,-.0035,.0035);if(Math.abs(ZT-ZM0)<.0006)ZT=ZM0;return ZT}
const SKUB=()=>{const s=v=>{v=clamp(v,0,1);return v*v*(3-2*v)};return(s((330-(W-FX))/280)*(DP[1]>150?1:0)-s((330-FX)/280)*(DP[0]>150?1:0))*.06};
function draw(){FIG.nyRamme()""")
one("clamp(FY-vh/2+FVY*22,T-MT-Math.min(236,DP[2]+UDS(2,34)),B+MB+Math.min(215,DP[3]+30)-vh),tx=clamp(FX-vw/2+FVX*22,-MX-Math.min(212,DP[0]+UDS(0,26)),W+MX+Math.min(212,DP[1]+UDS(1,26))-vw)",
    "clamp(FY-vh/2+FVY*22,BY0-DP[2]-UDS(2,34),BY1+DP[3]+UDS(3,34)-vh),tx=clamp(FX-vw/2+FVX*22+SKUB()*vw,BX0-DP[0]-UDS(0,26),BX1+DP[1]+UDS(1,26)-vw)")
# --- intro: først holdene, så hele stadion fra luften, så ned på banen ---
one("const INTRO0=260;","const INTRO0=340;")
one("if(S.intro<34&&!ARENA.klar()","if(S.intro<190&&!ARENA.klar()")
one("const e=clamp((INTRO0-S.intro-40)/(INTRO0-70),0,1);intro=1-e;setSpec(STAD[SI]||STAD[0]);const Dm=Math.max(...DP)+16,zs=Math.min(VW/(W+2*(MX+Dm)+10),VH/(LEN+MT+MB+2*Dm+10))","const e=clamp((90-S.intro)/84,0,1);intro=1-e;setSpec(STAD[SI]||STAD[0]);ZT=ZM0;const vd9=k=>SPC.vand==k?260:0,zs=Math.min(VW/(BX1-BX0+DP[0]+DP[1]+70+vd9('left')+vd9('right')),VH/(BY1-BY0+DP[2]+DP[3]+70))")
one("cc=W/2-vw/2,cv=(T+B)/2-vh/2;","cc=(BX0-DP[0]+BX1+DP[1]+(SPC.vand=='right'?230:SPC.vand=='left'?-230:0))/2-vw/2,cv=(BY0-DP[2]+BY1+DP[3])/2-vh/2;")
one("const el=INTRO0-S.intro,al=Math.min(1,el/25,S.intro/30);if(al>0){","""const el=INTRO0-S.intro,al=clamp(Math.min(el/25,(S.intro-188)/22),0,1),st9=STAD[SI]||STAD[0],a9=clamp(Math.min((190-S.intro)/16,(S.intro-52)/22),0,1);
  if(a9>0){g.save();g.globalAlpha=a9;const y9=VH*.87;g.fillStyle='rgba(6,10,20,.72)';g.fillRect(VW*.17,y9-34,VW*.66,68);g.fillStyle=TM[0][1];g.fillRect(VW*.17,y9-34,VW*.66,4);const n9=String(st9.n||'').toUpperCase();txt(n9,VW/2,y9+3,Math.min(24,VW*.6/n9.length*1.55),'#ffffff');if(st9.team)txt(String(st9.cap||'').replace(/(\\d)(?=(\\d{3})+$)/g,'$1.')+' PLADSER',VW/2,y9+23,12,'#ffe27a');g.restore()}
  if(al>0){""")
# bolden skal ikke regnes om for hvert lille zoomtrin
one("const S2=RS*ZM*1.25,","const S2=RS*(ZM>ZM0*.7?ZM0:ZM)*1.25,")
one("A=-500,B9=1900,z=n=='vand'?170:44;","A=-1500,B9=3000,z=n=='vand'?760:44;")
one("for(let i=0;i<900;i++){const l=A+s()","for(let i=0;i<5200;i++){const l=A+s()")
one("c=a+3+s()*z;R(l,l+8+s()*20,c,c+1.1,","c=a+3+s()*(z-6);const w0=q.XY(l,c);if(w0[0]<r.x-40||w0[0]>r.x+r.w+40||w0[1]<r.y-40||w0[1]>r.y+r.h+40){s();s();continue}R(l,l+8+s()*20,c,c+1.1,")
one("function strimmel(n,k){","function strimmel(n,k,r){")
one("strimmel(n,AK[sp[n]]);if(sp.bane)","strimmel(n,AK[sp[n]],r);if(sp.bane)")
one("let KOE=[],LILLE=null;function koe(){","""let KOE=[],LILLE=null,BAG=null;const fylde=()=>{let n=BAG?BAG.width*BAG.height:0;for(const c of TIL.values())n+=c.width*c.height;return Math.round(n*4/1048576)};function* bagtaeppe(r){setSpec(STAD[SI]||STAD[0]);yield* omgiv(r,SPC.om||'by');for(const n of['vand','rail'])if(SPC[n])strimmel(n,AK[SPC[n]],r)}
const bagRect=()=>{const x=BX0-DP[0]-420,y=(BY0-DP[2]+BY1+DP[3])/2-2150;return{x,y,w:BX1+DP[1]+420-x,h:4300}};
function koe(){""")
one("KOE=[];const my=","BAG=null;KOE=[];const my=")
one("for(const q of my)KOE.push([q,0,0]);","for(const q of my)KOE.push([q,0,0]);KOE.push([0,0,0]);")
one("const[q0,s,f]=KOE.shift(),k=s?","const[q0,s,f]=KOE.shift();if(!q0){const c=document.createElement('canvas'),q=bagRect(),k=.36;c.width=Math.ceil(q.w*k);c.height=Math.ceil(q.h*k);const x=c.getContext('2d');x.setTransform(k,0,0,k,-q.x*k,-q.y*k);c.q=q;JOB={key:'bag',c,x,q,it:bagtaeppe(q)};continue}const k=s?")
one("JOB.c.q=JOB.q;TIL.set(JOB.key,JOB.c)","JOB.c.q=JOB.q;if(JOB.key=='bag')BAG=JOB.c;else TIL.set(JOB.key,JOB.c)")
one("byg(FRISK?160:11);FRISK=0;","byg(FRISK?160:S.intro>186?24:11);FRISK=0;if(BAG&&ZM<ZM0*.75){const q=BAG.q;g.drawImage(BAG,q.x,q.y,q.w,q.h)}")
one("if(S.cf<260&&(S.mode=='play'||S.mode=='goal')&&STAD[SI]","if(!(S.intro>0)&&S.cf<460&&(S.mode=='play'||S.mode=='goal')&&STAD[SI]")
# aftenmørket dækker også området uden om stadion i billedet fra luften
one("g.drawImage(LB.a,X,Y,w*ZM,h*ZM);","if(ZM<ZM0*.75){if(!LB.m){const d=LB.a.getContext('2d').getImageData(3,3,1,1).data;LB.m='rgba('+d[0]+','+d[1]+','+d[2]+','+(d[3]/255).toFixed(3)+')'}g.fillStyle=LB.m;const x2=X+w*ZM,y2=Y+h*ZM;g.fillRect(0,0,VW,Math.max(0,Y));g.fillRect(0,y2,VW,Math.max(0,VH-y2));g.fillRect(0,Math.max(0,Y),Math.max(0,X),Math.min(VH,y2)-Math.max(0,Y));g.fillRect(x2,Math.max(0,Y),Math.max(0,VW-x2),Math.min(VH,y2)-Math.max(0,Y))}g.drawImage(LB.a,X,Y,w*ZM,h*ZM);")
# lamperne følger den lige del af tagkanten på ovale stadions
one("y0=BY0,y1=BY1;add(c.L","o9=SPC.cn[0]==3?SPC.ov*.6:0,y0=BY0+o9,y1=BY1-o9,xa=BX0+o9,xb=BX1-o9;add(c.L")
one("add(c.T,q=>({x:BX0+(BX1-BX0)*q","add(c.T,q=>({x:xa+(xb-xa)*q")
one("add(c.B,q=>({x:BX0+(BX1-BX0)*q","add(c.B,q=>({x:xa+(xb-xa)*q")
import re
i=h.index("klar=()=>KEY!==''");r=h.index("return{",i);h=h[:r+7]+"fylde,"+h[r+7:]
open(sys.argv[2],'w').write(h)

import re
src=lambda f:open('/home/claude/work/fe/'+f,encoding='utf-8').read()
s=open('/home/claude/work/pre-108.html',encoding='utf-8').read()
def one(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:90]);return t.replace(a,b)
# --- hoveder: ren pixelberegning, kan køre i en worker ---
h=src('hoved.js')
i=h.index('var FOLK=[');j=h.index('];',i)+2;h=h[:i]+'const FOLK=[];'+h[j:]
h=one(h,"var HCACHE={};\nfunction hoved(pi,yaw,N){const key=pi+'|'+yaw+'|'+N;if(HCACHE[key])return HCACHE[key];const F=FOLK[pi],c=document.createElement('canvas');c.width=c.height=N;const x2=c.getContext('2d'),im=x2.createImageData(N,N),D=im.data;",
 "function hovedPix(F,yaw,N){const D=new Uint8ClampedArray(N*N*4);")
h=one(h,"x2.putImageData(im,0,0);return HCACHE[key]=c}","return D}")
h=re.sub(r'^//.*\n','',h)
# --- udseende ---
u=src('spillere.js');u=re.sub(r'^//.*\n','',u).replace('var UDS','const UDS').replace('var SKT','const SKT').replace('var FIDX','const FIDX')
# --- krop ---
k=src('krop.js')
k=one(k,"w=d(f+e,FA)","w=((an,l,ab)=>[Math.sin(an)*Math.cos(ab)*l,s*Math.sin(ab)*l,-Math.cos(an)*Math.cos(ab)*l])(f+e,FA,q.a2!=null?q.a2*D2R:ab)")
k=one(k,"w.aR={s:62,e:128,ab:42}","w.aR={s:150,e:70,ab:35,a2:-62}")
k=one(k,"b=runPose(t*1.35,.9)","b=runPose(t,.9)");k=one(k,"u=(t*1.15)%1","u=t%1");k=one(k,"runPose(t*.9,.35)","runPose(t,.35)");k=one(k,"runPose(t*.8,.25)","runPose(t,.25)");k=one(k,"Math.sin(t*3*Math.PI)","Math.sin(t*4*Math.PI)")
# lange ærmer og handsker til målmanden
k=one(k,"tap(a[0],a[1],1.75,1.4,sh(C.sk,f));tap(a[1],a[2],1.4,1.02,sh(C.sk,f));","tap(a[0],a[1],1.75,1.4,sh(C.ls||C.sk,f));tap(a[1],a[2],C.ls?1.6:1.4,C.ls?1.3:1.02,sh(C.ls||C.sk,f));")
k=one(k,"tap(a[2],u,1.05,1.15,sh(C.sk,f));g.save();g.translate(w[0],w[1]);g.rotate(an);","tap(a[2],u,1.05,1.15,sh(C.gl||C.sk,f));g.save();g.translate(w[0],w[1]);g.rotate(an);if(C.gl)g.scale(1.5,1.5);")
k=one(k,"hg.addColorStop(fl?1:0,sh(C.sk,f*1.06));hg.addColorStop(fl?0:1,sh(C.sk,f*.72))","hg.addColorStop(fl?1:0,sh(C.gl||C.sk,f*1.06));hg.addColorStop(fl?0:1,sh(C.gl||C.sk,f*.72))")
# trøjemønstre
k=one(k," if(k>6){g.save();g.clip('nonzero');const hp=S1[6]",""" if(C.pt&&C.c3){g.save();g.clip('nonzero');const A0=S1[1],B0=S1[6],xs=q=>[Math.min(...q.map(p=>p[0])),Math.max(...q.map(p=>p[0]))],ys=q=>q.reduce((a,p)=>a+p[1],0)/q.length,[a0,a1]=xs(S1[2]),[b0,b1]=xs(B0),ya=ys(A0)-1.2*k,yb=ys(B0)+1.2*k,X=(u,v)=>(a0+(a1-a0)*u)*(1-v)+(b0+(b1-b0)*u)*v,Y=v=>ya+(yb-ya)*v,qd=(u0,u1,v0,v1)=>{g.beginPath();g.moveTo(X(u0,v0),Y(v0));g.lineTo(X(u1,v0),Y(v0));g.lineTo(X(u1,v1),Y(v1));g.lineTo(X(u0,v1),Y(v1));g.fill()};g.fillStyle=C.c3;const pt=C.pt;
  if(pt=='v')for(let i=1;i<5;i+=2)qd(i/5,(i+1)/5,0,1);else if(pt=='p')for(let i=1;i<9;i++)qd(i/9-.018,i/9+.018,0,1);else if(pt=='h')for(let i=1;i<6;i+=2)qd(0,1,i/6,(i+1)/6);else if(pt=='l')qd(0,.5,0,1);else if(pt=='x')qd(0,1,.3,.52);else if(pt=='b')qd(.37,.63,0,1);
  else if(pt=='a'){g.beginPath();g.moveTo(X(0,.05),Y(.05));g.lineTo(X(.3,0),Y(0));g.lineTo(X(1,.8),Y(.8));g.lineTo(X(1,1),Y(1));g.lineTo(X(.8,1),Y(1));g.lineTo(X(0,.28),Y(.28));g.fill()}else if(pt=='c')for(let i=0;i<4;i++)for(let j=0;j<5;j++)if((i+j)&1)qd(i/4,(i+1)/4,j/5,(j+1)/5);
  const sg=g.createLinearGradient(b0,0,b1,0);sg.addColorStop(0,'rgba(255,255,255,.08)');sg.addColorStop(.35,'rgba(0,0,0,0)');sg.addColorStop(1,'rgba(0,0,0,.34)');g.fillStyle=sg;g.fillRect(Math.min(a0,b0)-k,ya-2*k,Math.max(a1,b1)-Math.min(a0,b0)+2*k,yb-ya+4*k);g.restore()}
 if(k>6){g.save();g.clip('nonzero');const hp=S1[6]""")
# efter mønsteret skal stien laves igen til næste clip: skal() sætter stien, så den gemmes
k=one(k,"skal(S1,C.t,sh(C.t,1.1),sh(C.t,.66));","skal(S1,C.t,sh(C.t,1.1),sh(C.t,.66));")
# hoved i figuren
i=k.index(" {const h=pr(C.hc)");j=k.index("\n",i)
k=k[:i]+""" {const h=pr(C.hc),w=1.62*2*2.25*k,rot=sd*.35*Math.abs(st)*(st<0?1:-1)+(ct>0?1:-1)*ln*.35*Math.abs(ct);g.save();g.translate(h[0],h[1]);g.rotate(rot);const im=hovedS(C.fo,o.yw!=null?o.yw:th/D2R);if(im){if(im.fl)g.scale(-1,1);g.imageSmoothingQuality='high';g.drawImage(im.c,-w/2,-w/2,w,w)}else{MISS=1;const F=FOLK[C.fo];g.fillStyle='rgb('+F.hr+')';g.beginPath();g.ellipse(0,-.3*k,1.6*k,1.85*k,0,0,7);g.fill();if(st>-.5){g.fillStyle='rgb('+F.sk+')';g.beginPath();g.ellipse(ct*.5*k,.35*k,1.25*k,1.45*k,0,0,7);g.fill()}}g.restore()}"""+k[j:]
i=k.index("var COL=p=>");j=k.index("\n",i);k=k[:i]+k[j+1:]
k=re.sub(r'^\s*//.*\n','',k,flags=re.M);k=re.sub(r'\bvar (?=[A-Z])','const ',k)
k=one(k,"function root(","function root(") if "function root(" in k else k
# --- stadionlys ---
l=src('stadionlys.js');l=re.sub(r'^\s*//.*\n','',l,flags=re.M).replace('var LYS','const LYS').replace('var LSP','const LSP')
l=l.replace("NC.width!=cv.width||NC.height!=cv.height","NC.width!=Math.ceil(cv.width*.34)||NC.height!=Math.ceil(cv.height*.34)").replace("NC.width=cv.width;NC.height=cv.height;","NC.width=Math.ceil(cv.width*.34);NC.height=Math.ceil(cv.height*.34);").replace("NG.setTransform(RS,0,0,RS,0,0)","NG.setTransform(NC.width/VW,0,0,NC.height/VH,0,0)")
fig=src('figur.js')
mod="// --- Figurer, ansigter og stadionlys (0.108) ---\nconst FIG=(()=>{\n"+h+u+k+l+fig+"\nreturn{tegn,stadionlys,varm,nyRamme,ST}})();\n"
# --- fjern gamle tegnefunktioner ---
L=s.split('\n');out=[];skip=False
dead=('function drawP3(','function drawPold(','function drawPold2(','function drawDive(','function gkGloves(','function drawNight(','function drawP(','function mkTurf(')
for ln in L:
    if ln.startswith(dead):skip=True;continue
    if skip and ln.startswith(' '):continue
    skip=False;out.append(ln)
s='\n'.join(out)
s=one(s,"function draw(){","function drawP(p){FIG.tegn(p)}\nfunction draw(){FIG.nyRamme();")
s=one(s,"if(NIGHT)drawNight();","if(NIGHT)FIG.stadionlys();")
s=one(s,"const TWR=[[",mod+"const TWR=[[")
i=s.index("const TWR=[[");j=s.index("\n",i);s=s[:i]+s[j+1:]
s=one(s," if(NIGHT){const lp="," if(0){const lp=")
s=one(s,"by=b.y-4.6-b.z*1.1,R=5.3","by=b.y-4.6-b.z*1.1-(b.owner&&b.owner.gk?7:b.owner&&b.owner.th?9:0),R=5.3")
gr=re.sub(r'^\s*//.*\n','',src('graes.js'),flags=re.M)
s=one(s,"let TURF=null;","let TURF=null;\n"+gr.rstrip())
s=one(s,"g.drawImage(TURF||(TURF=mkTurf()),0,T,W,LEN)","g.drawImage(TURF||(TURF=mkTurf()),-GKANT,T-GKANT,W+2*GKANT,LEN+2*GKANT)")
i=s.index(" g.strokeStyle='#fff';g.lineWidth=3;g.strokeRect(3,T,W-6,LEN)");j=s.index(" benches();net(T,-1)",i);s=s[:i]+s[j:]
s=one(s,"g.beginPath();g.arc(x,y,14,a*Math.PI,(a+.5)*Math.PI);g.stroke();g.fillStyle='#ffe600'","g.fillStyle='#ffe600'")
s=s.replace("Sensible 0.107","Sensible 0.109")
open('/home/claude/sensible/index.html','w',encoding='utf-8').write(s)
print(len(s), 'TWR' in s)

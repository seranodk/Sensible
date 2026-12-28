import re
P='/home/claude/work/';s=open(P+'pre-110.html',encoding='utf-8').read();ar=open(P+'fe/arena.js',encoding='utf-8').read()
def one(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]);s=s.replace(a,b)
def linje(start,ny):
    global s
    i=s.index('\n'+start)+1;j=s.index('\n',i);s=s[:i]+ny+s[j:]
def funk(start,ny):   # funktion inkl. indrykkede linjer
    global s
    i=s.index('\n'+start)+1;j=s.index('\n',i)
    while s[j+1]==' ':j=s.index('\n',j+1)
    s=s[:i]+ny+s[j:]
one("const cv=document.getElementById('c'),g=cv.getContext('2d'),VW=480","let g;const cv=document.getElementById('c'),VW=480")
i=s.index("let g;const cv=");j=s.index('\n',i);s=s[:j]+"\ng=cv.getContext('2d');"+s[j:]
# --- stadion ---
linje("function setSpec(st)","const SPK=new Map();function setSpec(st){let q=SPK.get(st);if(!q){const i=STAD.indexOf(st),a=SPEC[st.team]||{d:[1,1,.9,.9],cn:i%3==1?[2,2,2,2]:[1,1,1,1],tr:i%2?[2,2,1,1]:[2,2,2,2],rc:[.6,.6,.5,.5],tx:[0,0,0,0]};q=[Object.assign({},a,{rc:a.rc.map(v=>v*.5)}),a.d.map(v=>Math.round((st.D||100)*v))];SPK.set(st,q)}SPC=q[0];DP=q[1]}")
for f in("function bowlTiers(","function bowlRoof(","function tiers(","function stands2(","function stands(","function roofDraw(","function nq(","function net(","function netTop(","function adBoards(","function benches(","function pitchShade(","function mkCrowd(","function olF("):funk(f,'')
one("const BX0=-26,BX1=W+26,BY0=T-26,BY1=B+26;let SPC=null,DP=[100,100,100,100];",ar.rstrip()+"\nlet SPC=null,DP=[100,100,100,100];")
one("CRP=[mkCrowd(A[1],A[2],0),mkCrowd(B[1],B[2],1)];","")
one("const ADL=[[","const ADL_=0;/*[[") if 0 else None
i=s.index("\nconst ADL=[[")+1;j=s.index("\n",s.index("CSP={",i));s=s[:i]+s[j+1:]
one("g.fillRect(-26,T-26,W+52,LEN+52);stands();","g.fillRect(BX0,BY0,BX1-BX0,BY1-BY0);ARENA.stands();")
one("g.drawImage(TURF||(TURF=mkTurf()),-GKANT,T-GKANT,W+2*GKANT,LEN+2*GKANT);pitchShade();","{const sk=(NIGHT?1:0)+(SOL()?2:0);if(!TURF||TURF.sk!==sk){TURF=mkTurf();TURF.sk=sk}g.drawImage(TURF,-MX,T-MT,W+2*MX,LEN+MT+MB)}")
i=s.index("const bc=st.team?[TM[0][1]");j=s.index("\n",i);s=s[:i]+"ARENA.led();"+s[j:]
one(" benches();net(T,-1);net(B,1);"," ARENA.baenke();ARENA.maal(T,-1,0);ARENA.maal(B,1,0);")
i=s.index("\nfunction frames(){")+1;j=s.index("\n",i);s=s[:i]+"function frames(){ARENA.maal(T,-1,1);ARENA.maal(B,1,1);"+s[j:]
# --- græs: kortklippet, bagt med skygge/sol og større kant ---
one("const GKANT=26;let GFL=null;","let GFL=null;")
one("M=GKANT,w=W+2*M,h2=LEN+2*M,","w=W+2*MX,h2=LEN+MT+MB,")
one("x.scale(K,K);x.translate(M,M);","x.scale(K,K);x.translate(MX,MT);")
one("x.fillRect(-M,-M,w,h2);","x.fillRect(-MX,-MT,w,h2);")
one("x.drawImage(d,1,1,nn-2,m-2,-M,-M,w,h2)","x.drawImage(d,1,1,nn-2,m-2,-MX,-MT,w,h2)")
one("tue=lag(74,62),tu2=lag(150,118),str=lag(330,120)","tue=lag(120,104),tu2=lag(230,190),str=lag(420,240)")
one("H[y*N+i]=tue(i,y)*.75+tu2(i,y)*.8+str(i,y)*1.05+fin(i,y)*.75","H[y*N+i]=tue(i,y)*.3+tu2(i,y)*.5+str(i,y)*.85+fin(i,y)*.8")
one("n<5200;n++","n<4200;n++");one("l=3+rn()*5,v=rn()<.55?.42:-.4","l=1.4+rn()*2.2,v=rn()<.55?.34:-.32")
one("x.globalAlpha=.8;x.fillRect(0,0,c.width,c.height)","x.globalAlpha=.6;x.fillRect(0,0,c.width,c.height)")
one("x.globalAlpha=.55;x.setTransform(1.37,.21,-.21,1.37,137,59)","x.globalAlpha=.32;x.setTransform(1.37,.21,-.21,1.37,137,59)")
i=s.index("\nfunction mkTurf(){");j=s.index("\n return c}",i);s=s[:j]+""" {const k=NIGHT?.55:SOL()?.42:.9,sh=(x0,y0,x1,y1,a,rx,ry,rw,rh)=>{const gr=x.createLinearGradient(x0,y0,x1,y1);gr.addColorStop(0,'rgba(0,25,0,'+(a*k).toFixed(3)+')');gr.addColorStop(.55,'rgba(0,25,0,'+(a*k*.4).toFixed(3)+')');gr.addColorStop(1,'rgba(0,25,0,0)');x.fillStyle=gr;x.fillRect(rx,ry,rw,rh)};
  sh(0,-MT,0,130,.34,-MX,-MT,w,MT+130);sh(-MX,0,100,0,.28,-MX,-MT,MX+100,h2);sh(0,LEN+MB,0,LEN-80,.15,-MX,LEN-80,w,80+MB);sh(W+MX,0,W-60,0,.13,W-60,-MT,60+MX,h2);if(SOL())ARENA.solBag(x)}"""[0:0]+s[j:]
s=s[:j]+"""
 {const k=NIGHT?.55:SOL()?.42:.9,sh=(x0,y0,x1,y1,a,rx,ry,rw,rh)=>{const gr=x.createLinearGradient(x0,y0,x1,y1);gr.addColorStop(0,'rgba(0,25,0,'+(a*k).toFixed(3)+')');gr.addColorStop(.55,'rgba(0,25,0,'+(a*k*.4).toFixed(3)+')');gr.addColorStop(1,'rgba(0,25,0,0)');x.fillStyle=gr;x.fillRect(rx,ry,rw,rh)};
  sh(0,-MT,0,130,.34,-MX,-MT,w,MT+130);sh(-MX,0,100,0,.28,-MX,-MT,MX+100,h2);sh(0,LEN+MB,0,LEN-80,.15,-MX,LEN-80,w,80+MB);sh(W+MX,0,W-60,0,.13,W-60,-MT,60+MX,h2);if(SOL())ARENA.solBag(x)}"""+s[j:]
# --- kamera og bander i fysikken ---
one("clamp(FY-vh/2+FVY*22,T-136,B+136-vh),tx=clamp(FX-vw/2+FVX*22,-136,W+136-vw)","clamp(FY-vh/2+FVY*22,T-176,B+142-vh),tx=clamp(FX-vw/2+FVX*22,-142,W+142-vw)")
one("VW/(W+2*(26+Dm)+10),VH/(LEN+2*(26+Dm)+10)","VW/(W+2*(MX+Dm)+10),VH/(LEN+MT+MB+2*Dm+10)")
one("b.x<-10&&b.x>-26&&lo&&b.vx<0){b.x=-10;","b.x<-21&&b.x>-MX&&lo&&b.vx<0){b.x=-21;")
one("b.x>W+10&&b.x<W+26&&lo&&b.vx>0){b.x=W+10;","b.x>W+21&&b.x<W+MX&&lo&&b.vx>0){b.x=W+21;")
one("b.y<T-12&&b.y>T-26&&lo&&b.vy<0){b.y=T-12;","b.y<T-54&&b.y>T-MT&&lo&&b.vy<0){b.y=T-54;")
one("b.y>B+12&&b.y<B+26&&lo&&b.vy>0){b.y=B+12;","b.y>B+28&&b.y<B+MB&&lo&&b.vy>0){b.y=B+28;")
one("if(b.x<-26&&b.vx<0){b.x=-26;","if(b.x<-MX&&b.vx<0){b.x=-MX;");one("if(b.x>W+26&&b.vx>0){b.x=W+26;","if(b.x>W+MX&&b.vx>0){b.x=W+MX;")
one("if(b.y<T-26&&b.vy<0){b.y=T-26;","if(b.y<T-MT&&b.vy<0){b.y=T-MT;");one("if(b.y>B+26&&b.vy>0){b.y=B+26;","if(b.y>B+MB&&b.vy>0){b.y=B+MB;")
# --- bold ---
funk("function ballShadow(","function ballShadow(){ARENA.boldskygge()}")
i=s.index("b.rot=(b.rot||0)+Math.hypot(b.vx,b.vy)*.12;");j=s.index("\n",i);s=s[:i]+"ARENA.rul(b);ARENA.kugle(bx,by,R)}"+s[j:]
one("const bx=b.x,by=b.y-4.6-b.z*1.1","const bx=b.x,by=b.y-5-b.z*1.1");one("R=5.3*(1+Math.min(b.z,72)/190)","R=5.4*(1+Math.min(b.z,72)/190)")
# --- folk langs banen, bander foran lyset, tv-tavle ---
one("if(REF)it.push(REF);const ky","if(REF)it.push(REF);it.push(...ARENA.folk());const ky")
one("o===ball?drawB():o.hide||drawP(o);frames();","o===ball?drawB():o.tg?o.tg():o.hide||drawP(o);frames();")
one("if(NIGHT)FIG.stadionlys();if(WX)drawWx();","if(NIGHT){FIG.stadionlys();g.save();g.scale(ZM,ZM);g.translate(-cx,-cam);ARENA.led(1);g.restore()}if(WX)drawWx();")
i=s.index(" const th=TH();g.fillStyle=th.bar;");j=s.index(" if(TOUCH){const r=cv",i);s=s[:i]+" ARENA.tavle();\n"+s[j:]
# --- figurer: smallere skuldre, lange bukser, skygger i solen ---
one("const b0=s*2.9,S=","const b0=s*2.5,S=")
one("up(Math.sin(tw)*3,-Math.cos(tw)*3,TO),sR=up(-Math.sin(tw)*3,Math.cos(tw)*3,TO)","up(Math.sin(tw)*2.6,-Math.cos(tw)*2.6,TO),sR=up(-Math.sin(tw)*2.6,Math.cos(tw)*2.6,TO)")
one("ring(1.05,2.65,TO+.1,tw),ring(1.5,3.15,TO-1.1,tw),ring(1.52,2.95,TO-2.6,tw*.8),ring(1.42,2.55,2.2,tw*.4)","ring(1.02,2.2,TO+.1,tw),ring(1.42,2.66,TO-1.1,tw),ring(1.47,2.62,TO-2.6,tw*.8),ring(1.42,2.45,2.2,tw*.4)")
one("klud(a[0],mid(a[0],a[1],.74),2.35,2.55,","klud(a[0],mid(a[0],a[1],.74),2.0,2.3,")
one("tap(l.hp,l.K,2.35,1.75,sh(C.sk,f));tap(l.K,mid(l.K,l.A,.4),1.72,1.78,sh(C.sk,f));","tap(l.hp,l.K,2.35,1.75,sh(C.bu||C.sk,f));tap(l.K,mid(l.K,l.A,.4),1.72,1.78,sh(C.bu||C.sk,f));")
one("SPR.set(id,{c,t:MISS?HV+1:0});","if(SOL()){const z=c.sil||(c.sil=document.createElement('canvas')),a=Math.ceil(n/2),b=Math.ceil(m/2);if(z.width!=a||z.height!=b){z.width=a;z.height=b}const X=z.getContext('2d');X.globalCompositeOperation='source-over';X.clearRect(0,0,a,b);X.drawImage(c,0,0,a,b);X.globalCompositeOperation='source-in';X.fillStyle='#04140a';X.fillRect(0,0,a,b)}else if(c.sil)c.sil=null;SPR.set(id,{c,t:MISS?HV+1:0});")
one("let SKY=null;function nskygge","""function solsk(c,x,y,up){if(!c.sil||ARENA.iSkygge(x,y))return false;g.save();g.globalAlpha=.24;g.transform(1,0,-1.15,-.42,x+up*1.1,y+up*.4);g.drawImage(c.sil,-SX,-SY,SW,SH);g.restore();return true}
function billede(C,key,dir,mk,x,y){const c=sprite(C,key,dir,mk);if(SOL())solsk(c,x,y,0);g.drawImage(c,x-SX,y-SY,SW,SH)}
let SKY=null;function nskygge""")
one("const X=x+ox,Y=y+oy;g.fillStyle='rgba(0,0,0,.3)';","const X=x+ox,Y=y+oy,sp=sprite(C,Q[0],dir,Q[1],p),so=SOL()&&!(p.slide>0)&&solsk(sp,X,Y,up);g.fillStyle=so?'rgba(0,0,0,.17)':'rgba(0,0,0,.3)';")
one("g.drawImage(sprite(C,Q[0],dir,Q[1],p),X-SX,Y-SY-up,SW,SH)","g.drawImage(sp,X-SX,Y-SY-up,SW,SH)")
one("return{tegn,stadionlys,varm,nyRamme,ST}","return{tegn,stadionlys,varm,nyRamme,ST,billede,runPose,jubel,folkFor,BOOT,FOLK}")
one("if(st.bowl)setSpec(st);const ci=st.bowl?DP.map((v,k)=>Math.max(16,v*(1-SPC.rc[k]))):[44,44,44,44]","setSpec(st);const ci=DP.map((v,k)=>Math.max(16,v*(1-SPC.rc[k])))")
s=s.replace("Sensible 0.109","Sensible 0.110")
open('/home/claude/sensible/index.html','w',encoding='utf-8').write(s)
for w in('CRP','adBoards','mkCrowd','pitchShade','stands2','GKANT','ADL','CSP','netTop(','benches(','roofDraw','RF0'):print(w,s.count(w),end='; ')
s=open('/home/claude/sensible/index.html',encoding='utf-8').read();assert s.count("top:calc(44px + env(")==1
s=s.replace("top:calc(44px + env(","top:calc(58px + env(");open('/home/claude/sensible/index.html','w',encoding='utf-8').write(s)

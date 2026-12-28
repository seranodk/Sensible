import sys,re
SRC,DST=sys.argv[1:3];s=open(SRC,encoding='utf-8').read()
def one(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def cut(a,b,ny):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+ny+s[j:]
# ---- opløsning: RB er fast for alle gemte billeder, RS kan sænkes, hvis telefonen ikke kan følge med ----
one("RS=s*(devicePixelRatio||1);","RB=s*(devicePixelRatio||1);RS=RB*QS;")
i=s.index("function resize(){");s=s[:i]+"let RB=1,QS=1;try{QS=Math.min(1,+(localStorage.getItem('sensible-qs')||1)+.14);if(!(QS>=.6))QS=1}catch(e){}\n"+s[i:]
s=s.replace("RS*ZM0","RB*ZM0")
one("const skala=()=>Math.min(1.75,RB*ZM0);","let FSK=0;const skala=()=>FSK||Math.min(1.6,RB*ZM0);")
one("TM[1][1],skala().toFixed(2)].join('|');if(key===KEY)return;KEY=key;","TM[1][1]].join('|');if(key===KEY)return;KEY=key;FSK=0;FSK=skala();")
# måler billedraten under spil og sænker opløsningen trinvist
one("function loop(n){FDT=","""const FPS={n:0,t:0,v:0,lang:0,vent:90};function maalFart(d){if(!inMatch()||PAUSED||S.intro>0||d>400){FPS.n=FPS.t=0;return}if(FPS.vent>0){FPS.vent--;return}FPS.n++;FPS.t+=d;if(d>40)FPS.lang++;if(FPS.n>=75){const m=FPS.t/FPS.n;FPS.v=1000/m;FPS.n=FPS.t=0;if(m>21&&QS>.62){QS=Math.max(.6,QS-.14);FPS.vent=60;resize();try{localStorage.setItem('sensible-qs',QS.toFixed(2))}catch(e){}}}}
const VISFPS=typeof location!='undefined'&&/[?&#]fps/.test(location.href||'');
function loop(n){if(lastD)maalFart(n-lastD);FDT=""")
one("lerpIn(acc/16.67);draw();lerpOut();","lerpIn(acc/16.67);draw();lerpOut();if(VISFPS){g.setTransform(RS,0,0,RS,0,0);g.fillStyle='rgba(0,0,0,.7)';g.fillRect(VW-190,48,182,18);g.font='bold 11px monospace';g.textAlign='left';g.fillStyle='#7CFC00';g.fillText(Math.round(FPS.v)+' fps  hak '+FPS.lang+'  opl '+Math.round(QS*100)+'%',VW-184,61)}")
# ---- tribuner: alt tegnes før kampstart ----
cut("// Højst nogle få millisekunder","/* mål */","""// Alle felter tegnes, mens holdene præsenteres. Under selve kampen tegnes der ikke nye tribuner
let KOE=[],LILLE=null;function koe(){const H=hj(),ude=q=>{for(let k=0;k<4;k++){const z=side(k);for(let l=z.L0;l<z.L1;l+=24)if(iUde(k,l)){const p=z.XY(l,z.dp*.4);if(p[0]>q.x-20&&p[0]<q.x+q.w+20&&p[1]>q.y-20&&p[1]<q.y+q.h+20)return true}}return false};KOE=[];const my=FL.slice().sort((a,b)=>Math.abs(b.y+b.h/2-LEN/2)-Math.abs(a.y+a.h/2-LEN/2));
 for(const q of my)KOE.push([q,0,0]);for(const f of[0,1])for(const q of my){KOE.push([q,1+H,f]);if(ude(q))KOE.push([q,2-H,f])}
 LILLE=document.createElement('canvas');LILLE.width=LILLE.height=8}
function byg(ms){const t0=performance.now();while(JOB||KOE.length){if(!JOB){const[q,s,f]=KOE.shift(),k=s?skala()*.8:skala(),c=document.createElement('canvas');c.width=Math.ceil(q.w*k);c.height=Math.ceil(q.h*k);const x=c.getContext('2d');x.setTransform(k,0,0,k,-q.x*k,-q.y*k);JOB={key:q.i+'|'+s+f,c,x,it:mal(q,s,f)}}
  const G0=g;g=JOB.x;let r;try{r=JOB.it.next()}finally{g=G0}if(!r||r.done){TIL.set(JOB.key,JOB.c);LILLE.getContext('2d').drawImage(JOB.c,0,0,8,8);JOB=null}if(performance.now()-t0>ms)return}}
const klar=()=>KEY!==''&&!JOB&&!KOE.length,rolig=()=>KEY!==''&&(!KOE.length||KOE[0][1]>0);
function stands(){ny();if(FRISK)koe();const f=S.cheer||[0,0],cf=S.cf||0,s=f[0]>0?1:f[1]>0?2:0,ph=(cf>>3)&1,vw=VW/ZM,vh=VH/ZM;
 if(!klar()&&(S.intro>0||S.mode=='half'||!rolig()))byg(FRISK?160:11);FRISK=0;
 for(const q of FL){if(q.x>cx+vw||q.x+q.w<cx||q.y>cam+vh||q.y+q.h<cam)continue;const c=s&&(TIL.get(q.i+'|'+s+ph)||TIL.get(q.i+'|'+s+(1-ph)))||TIL.get(q.i+'|00');if(c)g.drawImage(c,q.x,q.y,q.w+.4,q.h+.4);else{g.fillStyle=dk(TM[hj()][1],.4);g.fillRect(q.x,q.y,q.w+.4,q.h+.4)}}
 // enkelte flag bølger hele tiden i stemningsafsnit og udeafsnit, mange ved mål
 for(const q of FG)if((s?q[2]==s-1:q[5])&&q[0]>cx-40&&q[0]<cx+vw+10&&q[1]>cam-4&&q[1]<cam+vh+40)flag(q[0],q[1],TM[q[2]][1],TM[q[2]][2]==TM[q[2]][1]?'#ffffff':TM[q[2]][2],q[3],q[4],cf*(s?.13:.06))}
""")
one("FG.push([p[0],p[1],iUde(k,l)?1-hj():hj(),.7+R()*.4,i])","FG.push([p[0],p[1],iUde(k,l)?1-hj():hj(),.7+R()*.4,i,(iUde(k,l)||iZone(SPC.fan,k,l))&&i%2==0])")
one("return{stands,maal,","return{klar,rolig,stands,maal,")
# introen venter, til tribunerne er færdige (højst ca. 5 sekunder)
one("if(S.intro>0){S.intro-=S.fast?4:1;","if(S.intro>0){if(S.intro>INTRO0-1)S.vent=0;if(S.intro<34&&!ARENA.klar()&&(S.vent=(S.vent||0)+1)<(ARENA.rolig()?300:900))return;S.intro-=S.fast?4:1;")
# ---- bold: kun på ny, når den har flyttet sig ----
one("BX=BC.getContext('2d');BI=","BX=BC.getContext('2d',{willReadFrequently:true})||BC.getContext('2d');KG='';BI=")
one("let BC=null,BX=null,","let KG='',BC=null,BX=null,")
one("if(!BI||!BI.data)return;const D=BI.data;D.fill(0);\n","if(!BI||!BI.data)return;const ny2=V[0][0].toFixed(2)+V[0][1].toFixed(2)+V[5][0].toFixed(2)+V[5][2].toFixed(2)+n+R.toFixed(1);if(ny2!==KG){KG=ny2;const D=BI.data;D.fill(0);\n")
one(" BX.putImageData(BI,0,0);g.drawImage(BC,"," BX.putImageData(BI,0,0)}g.drawImage(BC,")
# ---- figurer: mindre nytegning ----
one("return NYT>=4||SPT>6;return NYT>=2||SPT>2.5||","return NYT>=3||SPT>5;return NYT>=1||SPT>2||")
one("HV+1||NYT>=2)","HV+1||NYT>=1)")
one("Math.min(2.3,RB*ZM0);if(Math.abs(s-SS)>.01)","SS&&S.intro<=0?SS:Math.min(1.9,RB*ZM0);if(Math.abs(s-SS)>.01)")
one("const f=Math.floor(n(p.ph/6.2832)*10);return['r'+(am>.9?1:0)+f,()=>runPose(f/10,am)]","const f=Math.floor(n(p.ph/6.2832)*8);return['r'+(am>.9?1:0)+f,()=>runPose(f/8,am)]")
one("SPR.size>=900","SPR.size>=1200")
exec(open(__file__.rsplit('/',1)[0]+'/spejl.py',encoding='utf-8').read())
# ---- resultattavle: gemmes og tegnes kun om, når noget ændrer sig ----
one("let GT=0,GN=0;function tavle(){","""let GT=0,GN=0,TC=null,TK='';function tavle(){if(ball.owner)S.hld=ball.owner;const p=S.hld,c=S.clock,mi=Math.floor(c),k=[mi,Math.floor((c-mi)*60),S.score,p?p.t+'|'+p.i+p.nm:'',mi>=(S.half==1?45:90)-3?S.cf>>4&1:0,RS,TM[0][0],TM[1][0],TM[0][1],TM[1][1],S.mode=='title',COMP].join();
 if(!TC||TC.width!=cv.width){TC=document.createElement('canvas');TC.width=cv.width;TC.height=Math.ceil(46*RS);TK=''}if(k!==TK){TK=k;const x=TC.getContext('2d');x.setTransform(RS,0,0,RS,0,0);x.clearRect(0,0,VW,46);const G0=g;g=x;try{tavleB()}finally{g=G0}}g.drawImage(TC,0,0,VW,TC.height/RS);
 const F=(s,x,y,z,col,al,mw)=>{g.font='900 '+z+'px Arial,sans-serif';g.textAlign=al;g.fillStyle=col;g.fillText(s,x,y,mw)},X=8,Y=8;@@}
function tavleB(){""")
i=s.index(" // målscorere vises en stund");j=s.index(" if(ball.owner)S.hld=ball.owner;const p=S.hld;if(p&&S.mode",i);sc=s[i:j];s=s[:i]+s[j:]
sc=sc.replace("g.shadowColor='rgba(0,0,0,.8)';g.shadowBlur=3;F(","F(l,t?X+241:X+3,Y+45,9.5,'rgba(0,0,0,.75)',t?'right':'left',116);F(")
one("X=8,Y=8;@@}","X=8,Y=8;\n"+sc.rstrip()+"}")
# ---- aftenlys: mørke og lysskær bages én gang pr. kamp ----
i=s.index("function stadionlys(){");j=s.index("\n// hoveder beregnes",i);f=s[i:j]
def fo(a,b,n=1):
    global f
    assert f.count(a)==n,(f.count(a),a[:90]);f=f.replace(a,b)
fo("function stadionlys(){","function lysdel(LM,VW,VH){")
fo("if(!NC||NC.width!=Math.ceil(cv.width*.34)||NC.height!=Math.ceil(cv.height*.34)){NC=document.createElement('canvas');NC.width=Math.ceil(cv.width*.34);NC.height=Math.ceil(cv.height*.34);NG=NC.getContext('2d')}","")
a=f.index(" const my0=(T+B)/2;");b=f.index(" let ix=0;");dark=f[a:b];f=f[:a]+" if(LM==1){@D}\n g.save();g.globalCompositeOperation='lighter';\n"+f[b:]
dark=dark.replace(" g.drawImage(NC,0,0,VW,VH);g.save();g.globalCompositeOperation='lighter';","g.globalCompositeOperation='lighter';").replace("NG.setTransform(NC.width/VW,0,0,NC.height/VH,0,0);","")
f=f.replace("@D",dark.rstrip()+"g.globalCompositeOperation='source-over'")
fo("K=kegle(430,14,150,.5);for(const o of[-.34,0,.34])","K=kegle(430,14,150,.5);if(LM==1)for(const o of[-.34,0,.34])")
fo("   g.globalCompositeOperation='source-over';g.fillStyle='rgba(0,0,0,.5)'","   if(LM==2){g.globalCompositeOperation='source-over';g.fillStyle='rgba(0,0,0,.5)'")
fo("lampe(0,ly-c.rk*3.6,c.sj,c.rk,8.2,q.dx);const G2=glod(150,.62,'255,252,236');g.drawImage(G2,-150,ly-160,300,300)}","lampe(0,ly-c.rk*3.6,c.sj,c.rk,8.2,q.dx)}if(LM==1){const G2=glod(150,.62,'255,252,236');g.drawImage(G2,-150,ly-160,300,300)}}")
fo("if(c.k=='s'||ix&1){g.save()","if(LM==1&&(c.k=='s'||ix&1)){g.save()")
fo("lampe(-q.dx*9,-q.dy*9-6,co,ro,7.4,q.dx);const G2=glod(84,.5,'255,252,238');g.drawImage(","if(LM==2)lampe(-q.dx*9,-q.dy*9-6,co,ro,7.4,q.dx);const G2=glod(84,.5,'255,252,238');if(LM==1)g.drawImage(")
fo("for(let i=0;i<3;i++)for(let j=0;j<2;j++){","if(LM==2)for(let i=0;i<3;i++)for(let j=0;j<2;j++){")
fo("const G2=glod(56,.42,'245,250,255');g.drawImage","const G2=glod(56,.42,'245,250,255');if(LM==1)g.drawImage")
fo("for(let i=0;i<4;i++){const a=(i-1.5)*9.5","if(LM==2)for(let i=0;i<4;i++){const a=(i-1.5)*9.5")
fo("const G2=glod(60,.42,'255,252,238');g.drawImage","const G2=glod(60,.42,'255,252,238');if(LM==1)g.drawImage")
f+="""
let LB=null;function stadionlys(){const LK=lysKilder(),q=.3,x0=BX0-DP[0]-90,y0=BY0-DP[2]-90,w=BX1+DP[1]+90-x0,h=BY1+DP[3]+90-y0;
 if(!LB||LB.G!==LK.G){const a=document.createElement('canvas'),b=document.createElement('canvas');a.width=b.width=Math.ceil(w*q);a.height=b.height=Math.ceil(h*q);NC=a;NG=a.getContext('2d');const x=b.getContext('2d'),G0=g,o=[cx,cam,ZM];g=x;cx=x0;cam=y0;ZM=ZM0;NG.setTransform(q/ZM0,0,0,q/ZM0,0,0);x.setTransform(q/ZM0,0,0,q/ZM0,0,0);try{lysdel(1,w*ZM0,h*ZM0)}finally{g=G0;[cx,cam,ZM]=o}LB={G:LK.G,a,b}}
 const X=(x0-cx)*ZM,Y=(y0-cam)*ZM;g.save();g.beginPath();g.rect(0,0,VW,VH);g.clip();g.drawImage(LB.a,X,Y,w*ZM,h*ZM);g.globalCompositeOperation='lighter';g.drawImage(LB.b,X,Y,w*ZM,h*ZM);g.restore();lysdel(2,VW,VH)}"""
s=s[:i]+f+s[j:]
# ---- Parken dybere, og kameraet viser mere af de store stadions ----
one("'FC København':{d:[1.95,1.95,1.25,1.85]","'FC København':{d:[2.45,2.45,1.7,2.35]")
s=s.replace("Math.min(205,DP[2]+34)","Math.min(236,DP[2]+34)").replace("Math.min(190,DP[3]+30)","Math.min(215,DP[3]+30)").replace("Math.min(190,DP[0]+26)","Math.min(212,DP[0]+26)").replace("Math.min(190,DP[1]+26)","Math.min(212,DP[1]+26)")
s=s.replace("Sensible 0.112","Sensible 0.113")
open(DST,'w',encoding='utf-8').write(s)

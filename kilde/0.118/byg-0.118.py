import sys,re
h=open(sys.argv[1]).read()
def one(a,b,n=1):
    global h
    c=h.count(a)
    assert c==n,(c,a[:110])
    h=h.replace(a,b)
one("Sensible 0.118 test 3","Sensible 0.118",2)
# ---- 1. knappen NY/GAMMEL væk, det nye er altid slået til
i=h.index("const nyb=document.createElement('button');");j=h.index("const pbn=document.createElement('button');",i);h=h[:i]+h[j:]
one("pbn.style.display=nyb.style.display=","pbn.style.display=")
i=h.index("#nyb{");j=h.index("}",i)+1;h=h[:i]+h[j:]
h=h.replace(",#nyb'","'")
# ---- 2. afleveringer: løft aldrig over hoftehøjde, og målmandens PASS går langs jorden
one("tt=clamp(d/6,27,38);NYB=1;kick(p,dx,dy,d/tt+.013*tt,.06*tt)","tt=clamp(d/6,25,29);NYB=1;kick(p,dx,dy,d/tt+.013*tt,.06*tt)")
one("h9[0]<LG9&&d>LD8&&","h9[0]<LG9&&d>LD8&&d<290&&")
one("const ny9=NYT&&!p.gk&&(NYB||p===ctl||p===ctl2);","const ny9=NYT&&(NYB||!p.gk&&(p===ctl||p===ctl2));")
one("function gkKick(c,ps){if(ps&&gkThrow(c,true,true))return;","""// PASS med målmanden: til en fri medspiller langs jorden, helst i den retning der peges
function gkFri(c){const dir=c.t?1:-1,I=c.t?inp2:inp,m=Math.hypot(I.ax||0,I.ay||0),ax=m>.3?I.ax/m:0,ay=m>.3?I.ay/m:0;let best=null,bs=1e9;for(const q of P){if(q.t!=c.t||q.gk||q===c)continue;const rx=q.x-c.x,ry=q.y-c.y,d=Math.hypot(rx,ry);if(d<60||d>720||ry*dir<-30)continue;let nd=1e9;for(const o of P)if(o.t!=c.t)nd=Math.min(nd,Math.hypot(o.x-q.x,o.y-q.y));const cs=m>.3?(rx*ax+ry*ay)/d:1,sc=d*.4+(1-cs)*200+Math.max(0,75-nd)*4+Math.max(0,24-fri9(c,q.x,q.y)[0])*9;if(sc<bs){bs=sc;best=q}}return best}
function gkKick(c,ps){if(grebN(c)){c.grK=ps?2:1;return}if(ps){const q=gkFri(c);if(q){const f=()=>nyPass(c,gkFri(c)||q);if(gkRun(c,f))return;f();return}}""")
# ---- 3. målmanden griber
one("function gkSave(p,hi){p.lbl=S.cf;","""// Greb: 0 lav bold samles op, 1 mod brystet, 2 høj bold, 3 grebet i luften under et kast
function gkSave(p,hi){const b=ball,q={f:S.cf,dx:b.x-p.x,dy:b.y-p.y,z:b.z,x:b.x,y:b.y,vx:b.vx,vy:b.vy};gkSave0(p,hi);if(b.owner!==p)return;p.svT=-99;const v=Math.hypot(q.vx,q.vy),l=Math.hypot(q.dx,q.dy)||1;q.ty=p.dvT>0?3:q.z>=22?2:q.z>=9?1:0;q.n=[21,13,19,Math.max(0,p.dvT||0)+11][q.ty];const r=q.ty==2?5:10;q.gx=q.ty<3&&l>r?q.dx*(1-r/l)/5:0;q.gy=q.ty<3&&l>r?q.dy*(1-r/l)/5:0;q.a=v>.6?Math.atan2(-q.vy,-q.vx):Math.atan2(q.dy,q.dx);if(q.ty==3)q.a=Math.atan2(p.t?1:-1,0);p.gr=q;p.grK=0}
const grebN=p=>{const q=p.gr;return q&&ball.owner===p&&S.cf-q.f<q.n?q:null};
const gled=u=>{u=clamp(u,0,1);return u*u*(3-2*u)};
// hvor bolden ses, mens den gribes og tages ind til kroppen
function grebPos(p){const q=grebN(p);if(!q)return null;const a=Math.max(0,S.cf-q.f-1+LA),c=Math.cos(q.a),s=Math.sin(q.a),br=[p.x+c*5,p.y+s*4-19];let m;
 if(q.ty==3){if(p.dvT>0){const D=dykMaal(p),R=D.op>.5?0:D.r;m=D.op>.5?[p.x+D.u*3,p.y-13]:[p.x+Math.sin(D.an)*R,p.y-7-D.hg-Math.cos(D.an)*R]}else{const u=gled(1-(q.n-a)/11);m=[p.x+c*5*u,p.y-13-6*u]}}
 else if(q.ty==0){const u=gled((a-6)/13);m=[p.x+c*(10-5*u),p.y+s*(8-4*u)-4-15*u]}
 else if(q.ty==1){const u=gled((a-3)/9),h=clamp(q.z*1.1+5,15,28);m=[p.x+c*(10-5*u),p.y+s*(8-4*u)-h+(h-19)*u]}
 else{const u=gled((a-5)/13),h=clamp(q.z*1.1+5,38,50);m=[p.x+c*(4+u),p.y+s*4-h+(h-19)*u]}
 const k=gled((a+.6)/4);return[q.x+(m[0]-q.x)*k,q.y-5-q.z*1.1+(m[1]-(q.y-5-q.z*1.1))*k]}
// kastets bue: lavt langs jorden ved lave skud, højere ved høje
function dykMaal(p){const dT=p.dvT+1-LA,nf=p.dvN||14,ph=nf+28-dT,fl=ph<nf,pr=fl?Math.max(0,ph/nf):1,u=p.dvx||1,op=dT<10?1-dT/10:0,vh=p.dvh==null?.6:p.dvh,hg=fl?Math.sin(pr*Math.PI)*16*vh:0,ho=grebN(p),ind=ho?gled((ph-nf-3)/7):0;return{nf,ph,fl,pr,u,op,hg,an:u*(fl?.35+1.13*Math.min(1,pr*1.5):1.48)*(1-op),r:29-(p.t?22:17)*ind,ind}}
function gkSave0(p,hi){p.lbl=S.cf;""")
one("p.dvx=dx>0?1:-1;return}","p.dvx=dx>0?1:-1;p.dvh=clamp((zc-3)/24,.12,1);return}")
one("p.x=clamp(p.x+p.vx,4,W-4);p.y=clamp(p.y+p.vy,T-12,B+12);","if(p.gr){const q=p.gr;if(ball.owner!==p)p.gr=null;else if(S.cf-q.f<q.n){if(q.ty<3){p.vx=p.vy=0;if(S.cf-q.f<=5){p.x+=q.gx;p.y+=q.gy}}p.dx=Math.cos(q.a);p.dy=Math.sin(q.a)}else{p.gr=null;if(p.grK){const k=p.grK;p.grK=0;gkKick(p,k==2)}}}p.x=clamp(p.x+p.vx,4,W-4);p.y=clamp(p.y+p.vy,T-12,B+12);")
one("function drawB(){const b=ball;","function drawB(){const b=ball,g9=b.owner&&b.owner.gk?grebPos(b.owner):null;if(g9){ARENA.rul(b);ARENA.kugle(g9[0],g9[1],5.4);return}")
one("function ballShadow(){ARENA.boldskygge()}","function ballShadow(){if(!(ball.owner&&ball.owner.gk&&grebN(ball.owner)))ARENA.boldskygge()}")
one('go(p,cx2,cy2,.8);p.aiT=Math.min(p.aiT-1,0);return','go(p,cx2,cy2,.8);p.dx=0;p.dy=iw;p.aiT=Math.min(p.aiT-1,0);return')
# stillinger
one("const naer=(a,b,q)=>mixP(a,a,b,b,q);","""const SAML={L:{h:78,k:96,a:26,ab:16},R:{h:40,k:112,a:-40,ab:12},aL:{s:74,e:4,ab:3,a2:-8},aR:{s:74,e:4,ab:3,a2:-8},ln:48,tw:0,sd:0},BRYST={L:{h:26,k:34,a:10,ab:9},R:{h:10,k:26,a:4,ab:9},aL:{s:66,e:22,ab:8,a2:-16},aR:{s:66,e:22,ab:8,a2:-16},ln:10,tw:0,sd:0},
 HOJT={L:{h:22,k:42,a:-18,ab:5},R:{h:-6,k:20,a:-24,ab:5},aL:{s:160,e:12,ab:4},aR:{s:160,e:12,ab:4},ln:-4,tw:0,sd:0},KNAEH={L:{h:62,k:88,a:20,ab:8},R:{h:4,k:92,a:-60,ab:6},aL:{s:46,e:78,ab:12,a2:-24},aR:{s:46,e:78,ab:12,a2:-24},ln:18,tw:0,sd:0},
 DYKH={L:{h:34,k:52,a:-20,ab:4},R:{h:8,k:58,a:-30,ab:6},aL:{s:70,e:78,ab:10,a2:-24},aR:{s:70,e:78,ab:10,a2:-24},ln:10,tw:0,sd:0,H:10.4};
const naer=(a,b,q)=>mixP(a,a,b,b,q);""")
one(" if(p.gk&&b.owner===p){if(am<.5)return['f',()=>FANG];"," if(p.gk&&b.owner===p){const G=grebN(p);if(G){const a=cf-G.f,q=G.ty==0?gled((a-6)/13):G.ty==1?gled((a-3)/9):G.ty==2?gled((a-5)/13):gled(1-(G.n-a)/11),f=Math.round(q*8),X=[SAML,BRYST,HOJT,KNAEH][G.ty];return['G'+G.ty+f,()=>naer(X,FANG,f/8),G.a,G.ty==2?3*Math.sin(Math.PI*clamp((a+2)/9,0,1)):0]}if(am<.5)return['f',()=>FANG];")
one(" if(p.gk&&am<.5&&Math.abs(b.y-p.y)<430)return['K',()=>KLAR];","""
 // bolden er på vej lige mod ham: hænderne er klar, før den når frem
 if(p.gk&&!b.owner&&S.mode=='play'){const ex=p.x-b.x,ey=p.y-b.y,d=Math.hypot(ex,ey),v=Math.hypot(b.vx,b.vy);if(d<100&&v>1){const t=(ex*b.vx+ey*b.vy)/v/v,sk=Math.abs(ex*b.vy-ey*b.vx)/v;if(t>0&&t<11&&sk<26){const z=Math.max(0,b.z+b.vz*t-.06*t*t),T9=z>=22?2:z>=9?1:0,f=t>7?1:t>3.5?2:3;return['H'+T9+f,()=>naer(KLAR,[SAML,BRYST,HOJT][T9],f/3),Math.atan2(-ey,-ex)]}}}
 if(p.gk&&am<.5&&Math.abs(b.y-p.y)<430)return['K',()=>KLAR];""")
i=h.index(" if(air){const nf=p.dvN||14,");j=h.index("\n else{const Q=stilling(p)",i)
h=h[:i]+""" if(air){const{pr,u,op,hg,an,ind}=dykMaal(p),hd=ball.owner===p;g.fillStyle='rgba(0,0,0,'+(.3*Math.max(.3,1-hg/44)).toFixed(2)+')';g.beginPath();g.ellipse(x,y+1,(8+6*pr)*k,3*k,0,0,7);g.fill();
  if(op>.5){const c=sprite(C,hd?'knh':'kn',p.t?4:12,()=>hd?KNAEH:KNAE);g.drawImage(c,x-SX,y-SY,SW,SH)}else{const f=hd?Math.round(ind*3):0,c=sprite(C,'D'+(f||''),p.t?4:12,()=>f?naer(DYK,DYKH,f/3):DYK);g.save();g.translate(x,y-7-hg);g.rotate(an);g.drawImage(c,-SX,-SY+20,SW,SH);g.restore()}}"""+h[j:]
# ---- 4. indlæsning og zoom
one("function lerpIn(a){","let LA=1;function lerpIn(a){LA=a;")
one("TURF=null;FX=null;","TURF=null;FX=null;FORB=FLY=null;")
one("if(S.intro<190&&!ARENA.klar()&&(S.vent=(S.vent||0)+1)<(ARENA.rolig()?300:900))return;","if(S.intro<=232&&!(FORB&&FORB.kl)&&(S.vent=(S.vent||0)+1)<900)return;")
# græs i bidder
one("function graesFlise(){","function* graesFlise(){")
one("*.85+fin(i,y)*.8;","*.85+fin(i,y)*.8,i==N-1&&y%48==47&&(yield);")
one(" for(let y=0;y<N;y++)for(let i=0;i<N;i++){const h=H[y*N+i],lys="," yield;for(let y=0;y<N;y++)for(let i=0;i<N;i++){if(!i&&y%96==95)yield;const h=H[y*N+i],lys=")
one("function mkTurf(){","const tom9=it=>{let r;do r=it.next();while(!r.done);return r.value};\nfunction* mkTurfG(){")
one(" blok(11,14,.3,'soft-light');blok(30,40,.3,'soft-light');blok(90,118,.24,'soft-light');"," yield 1;blok(11,14,.3,'soft-light');yield 1;blok(30,40,.3,'soft-light');yield 1;blok(90,118,.24,'soft-light');yield 1;")
one("GFL=GFL||graesFlise();if(GFL){","GFL=GFL||(yield* graesFlise());yield 1;if(GFL){")
one("x.globalCompositeOperation='soft-light';x.globalAlpha=.32;","yield 1;x.globalCompositeOperation='soft-light';x.globalAlpha=.32;")
one("  if(!st.chk){x.save();x.globalCompositeOperation='soft-light';for(let i=1;i<n;i+=2)","  yield 1;if(!st.chk){x.save();x.globalCompositeOperation='soft-light';for(let i=1;i<n;i+=2)")
one(" if((setSpec(st),SK)){x.save();"," yield 1;if((setSpec(st),SK)){x.save();")
i=h.index("{const sk=(NIGHT?1:0)+(SOL()?2:0);if(!TURF||");j=h.index("g.drawImage(ZM<ZM0*.55?TURF.lille",i)
h=h[:i]+"{if(!TURF||TURF.sk!==grSk())tom9(sikrTurf());"+h[j:]
one("function pitch(){","""const grSk=()=>(NIGHT?1:0)+(SOL()?2:0);
function* sikrTurf(){const sk=grSk(),tk=SI+'|'+sk+'|'+(RB*ZM0).toFixed(2);if(!TGEM||TGEM.tk!==tk){const t=yield* mkTurfG();t.tk=tk;t.sk=sk;yield 1;const q=t.lille=document.createElement('canvas');q.width=Math.ceil(t.width*.45);q.height=Math.ceil(t.height*.45);const x=q.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(t,0,0,q.width,q.height);TGEM=t}TURF=TGEM}
/* Alt tungt laves færdigt bag holdopstillingen. Først derefter vises banen, så luftbillede og zoom ikke forstyrres */
let FORB=null,FLY=null;
const flyMaal=()=>{setSpec(STAD[SI]||STAD[0]);const v=k=>SPC.vand==k?260:0,z=Math.min(VW/(BX1-BX0+UD[0]+UD[1]+70+v('left')+v('right')),VH/(BY1-BY0+UD[2]+UD[3]+70));return{z,mx:(BX0-UD[0]+BX1+UD[1]+(SPC.vand=='right'?230:SPC.vand=='left'?-230:0))/2,my:(BY0-UD[2]+BY1+UD[3])/2}};
function paa(ctx,z,x,y,f){const o=[g,ZM,cx,cam];g=ctx;ZM=z;cx=x;cam=y;try{return f()}finally{[g,ZM,cx,cam]=o}}
function* forbered(F){const st=STAD[SI]||STAD[0];setSpec(st);if(TM)FIG.varm();yield 1;F.p=.02;yield* ARENA.start();yield 1;F.p=.05;
 for(const it=sikrTurf();;){const r=it.next();if(r.done)break;F.p=Math.min(.18,F.p+.006);yield r.value}
 const n0=ARENA.rest()||1;while(!ARENA.klar()){ARENA.byg(5);F.p=.18+.7*(1-ARENA.rest()/n0);yield}
 const M=flyMaal(),q=1.35,c=document.createElement('canvas');c.width=Math.ceil(VW*RS*q);c.height=Math.ceil(VH*RS*q);const x=c.getContext('2d'),k=M.z*RS*q,x0=M.mx-VW/M.z/2,y0=M.my-VH/M.z/2,til=f=>paa(x,M.z,x0,y0,f);x.setTransform(k,0,0,k,-x0*k,-y0*k);x.imageSmoothingQuality='high';
 til(()=>bund(st));for(let i=0;;i++){let m;til(()=>{m=ARENA.felt(i)});if(!m)break;if(i%3==2){F.p=Math.min(.95,F.p+.004);yield 1}}yield 1;
 til(()=>pitch(1));yield 1;
 const d=document.createElement('canvas');d.width=Math.ceil(VW*RS);d.height=Math.ceil(VH*RS);const y=d.getContext('2d');y.setTransform(RS,0,0,RS,0,0);if(NIGHT){paa(y,M.z,x0,y0,()=>FIG.stadionlys());yield 1}
 for(const p of P.concat(REF||[])){FIG.nyRamme();paa(y,ZM0,p.x-200,p.y-300,()=>FIG.tegn(p));yield}
 F.p=.98;const tx=clamp(ball.x-VW/ZM0/2,0,W),ty=ball.y-VH/ZM0/2;paa(y,ZM0,tx,ty,()=>{y.scale(ZM0,ZM0);y.translate(-tx,-ty);for(const o of ARENA.folk())o.tg();frames();y.setTransform(RS,0,0,RS,0,0)});yield 1;
 FLY={c,x:x0,y:y0,w:c.width/k,h:c.height/k,z:M.z};F.p=1;yield 1}
function forbTrin(ms){const F=FORB||(FORB={p:0,kl:0,t0:performance.now()});F.it=F.it||forbered(F);const t0=performance.now();for(;;){const r=F.it.next();if(r.done){F.kl=1;F.kf=performance.now();break}if(r.value||performance.now()-t0>ms)break}}
const LADB=document.createElement('div');LADB.id='lad';LADB.innerHTML='<i></i>';(document.body||{appendChild(){}}).appendChild(LADB);let LADP=-1;
function ladVis(){const p=S.intro>0&&FORB&&!FORB.kl?FORB.p:-1;if(p===LADP||!LADB.firstChild)return;if((p<0)!=(LADP<0)||LADP<0)LADB.style.display=p<0?'none':'block';LADP=p;if(p>=0)LADB.firstChild.style.transform='scaleX('+p.toFixed(3)+')'}
function bund(st){g.fillStyle=SPC.om&&SPC.om!='by'?'#3c5432':'#3f434a';g.fillRect(-1600,T-1600,W+3200,LEN+3200);g.fillStyle=st.gap||'#1a5220';g.fillRect(BX0,BY0,BX1-BX0,BY1-BY0)}
function pitch(uden){""")
one("setSpec(st);g.fillStyle=SPC.om&&SPC.om!='by'?'#3c5432':'#3f434a';g.fillRect(-1600,T-1600,W+3200,LEN+3200);g.fillStyle=st.gap||'#1a5220';g.fillRect(BX0,BY0,BX1-BX0,BY1-BY0);ARENA.stands();","setSpec(st);if(!uden){bund(st);ARENA.stands()}")
one("function koe(){","function* koeG(){")
one("for(const q of my){KOE.push([q,1+H,f]);if(ude(q))KOE.push([q,2-H,f])}","for(const q of my){if(!f){q.ud=ude(q);yield}KOE.push([q,1+H,f]);if(q.ud)KOE.push([q,2-H,f])}")
one(" LILLE=document.createElement('canvas');LILLE.width=LILLE.height=8}","}\nconst koe=()=>{for(const _ of koeG());};function* start(){ny();yield 1;if(FRISK){yield* koeG();FRISK=0}}\nconst rest=()=>KOE.length+(JOB?1:0);function felt(i){if(!i&&BAG){const q=BAG.q;g.drawImage(BAG,q.x,q.y,q.w,q.h)}const q=FL[i];if(!q)return 0;const c=TIL.get(q.i+'|00');if(c)g.drawImage(c,q.x,q.y,q.w+.4,q.h+.4);return 1}")
one("LILLE.getContext('2d').drawImage(JOB.c,0,0,8,8)","g.drawImage(JOB.c,0,0,8,8)")
one("let KOE=[],LILLE=null,BAG=null;","let KOE=[],BAG=null;")
one("return{fylde,klar,","return{start,rest,byg,felt,fylde,klar,")
one("return{tegn,stadionlys,varm,","return{tegn,stadionlys,varm,")
# billedet
one("function draw(){FIG.nyRamme();g.setTransform(RS,0,0,RS,0,0);","""// holdopstillingen vises alene, til alt er klar
function forside(){const G=g.createLinearGradient(0,0,0,VH);G.addColorStop(0,'#10182c');G.addColorStop(1,'#060a14');g.fillStyle=G;g.fillRect(0,0,VW,VH);for(const t of[0,1]){const c=TM[t][1],r=g.createRadialGradient(t?VW:0,VH*.42,0,t?VW:0,VH*.42,VW*.8);g.globalAlpha=.45;r.addColorStop(0,c);r.addColorStop(1,'rgba(6,10,20,0)');g.fillStyle=r;g.fillRect(0,0,VW,VH)}g.globalAlpha=1}
function draw(){FIG.nyRamme();g.setTransform(RS,0,0,RS,0,0);const IT=S.intro>0?Math.min(INTRO0,S.intro+(S.fast?4:1)*(1-LA)):0;if(S.intro>0){if(!FORB||!FORB.kl)forbTrin(22);ladVis();g.setTransform(RS,0,0,RS,0,0);if(!FORB.kl&&S.intro>=230){forside();opstilling(IT,0);return}}else{if(FLY)FLY=null;if(LADP>=0)ladVis()}""")
i=h.index(" let intro=0;if(S.intro>0){const e=clamp((90-S.intro)/84,0,1);");j=h.index("\n let fzz;",i)
h=h[:i]+""" let intro=0,FM=null,iw=0;if(S.intro>0){const u=clamp((184-IT)/178,0,1),s=u*u*u*(u*(u*6-15)+10),e=Math.pow(s,1.25);intro=1-e;FM=flyMaal();ZT=ZM0;ZM=FM.z*Math.pow(ZM0/FM.z,e);iw=(1/FM.z-1/ZM)/(1/FM.z-1/ZM0)}else ZM=S.intro===0&&S.mode!='title'?zoomTil():ZM0;"""+h[j:]
one("let fzz;const vw=VW/ZM,vh=VH/ZM;","let fzz;const vw=VW/(FM?ZM0:ZM),vh=VH/(FM?ZM0:ZM);")
i=h.index("if(intro>0){const k=1-intro,cc=");j=h.index("else{const fd=RESP?FDT:1,kc=",i)
h=h[:i]+"if(FM){cx=FM.mx+(tx+vw/2-FM.mx)*iw-VW/ZM/2;cam=FM.my+(tg+vh/2-FM.my)*iw-VH/ZM/2}"+h[j:]
one("g.scale(ZM,ZM);g.translate(-cx,-cam);pitch();","g.scale(ZM,ZM);g.translate(-cx,-cam);{const r=FLY&&FM?ZM/FLY.z:9;if(r>1.5)pitch();if(r<2.1){g.globalAlpha=clamp((2.1-r)/.6,0,1);g.drawImage(FLY.c,FLY.x,FLY.y,FLY.w,FLY.h);g.globalAlpha=1}}")
i=h.index(" if(S.intro>0){const el=INTRO0-S.intro,al=");j=h.index("\n ARENA.tavle();",i);blk=h[i:j]
h=h[:i]+" if(S.intro>0){const m=FORB&&FORB.kl?1-gled((performance.now()-FORB.kf)/450):0;if(m>0){g.save();g.globalAlpha=m;forside9(m);g.restore()}opstilling(IT,1)}"+h[j:]
blk=blk.replace(" if(S.intro>0){const el=INTRO0-S.intro,","function opstilling(IT,fuld){{const el=INTRO0-IT,",1).replace("(S.intro-188)/22","(IT-188)/22").replace("(190-S.intro)/16","(190-IT)/16").replace("(S.intro-52)/22","(IT-52)/22")
assert "S.intro" not in blk
one("// holdopstillingen vises alene, til alt er klar\n",blk+"}\nfunction forside9(m){g.fillStyle='#0a1020';g.fillRect(0,0,VW,VH)}\n// holdopstillingen vises alene, til alt er klar\n")
one("#pb{position:fixed;","#lad{position:fixed;left:22%;right:22%;top:76%;height:6px;background:rgba(255,255,255,.18);border-radius:3px;overflow:hidden;display:none;z-index:5;pointer-events:none}#lad i{display:block;height:100%;background:#ffe600;transform-origin:0 50%;transform:scaleX(0);transition:transform .25s linear}#pb{position:fixed;")
open(sys.argv[2],'w').write(h)

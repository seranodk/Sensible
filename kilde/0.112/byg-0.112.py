import sys
SRC,DST=sys.argv[1:3];s=open(SRC,encoding='utf-8').read()
def one(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def cut(a,b,ny):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+ny+s[j:]
# ---------- hakken: tribuner bygges i små bidder ----------
TR=open(__file__.rsplit("/",1)[0]+"/trib.js",encoding="utf-8").read()
cut("function iUde(k,l){","let FL=[],TIL=new Map()",TR)
one("let FL=[],TIL=new Map(),FG=[];","let FL=[],TIL=new Map(),FG=[],JOB=null,FRISK=0;")
one("const skala=()=>Math.min(2,RS*ZM0);","const skala=()=>Math.min(1.75,RS*ZM0);")
one("TCA={};TIL=new Map();ANN=null;","TCA={};TIL=new Map();JOB=null;FRISK=1;ANN=null;")
cut("function stands(){ny();","/* mål */","""// Højst nogle få millisekunder pr. billede; et felt vises først, når det er helt færdigt
function byg(ms,naeste){const t0=performance.now();do{if(!JOB){const n=naeste();if(!n)return;const k=skala(),q=n[0],c=document.createElement('canvas');c.width=Math.ceil(q.w*k);c.height=Math.ceil(q.h*k);const x=c.getContext('2d');x.setTransform(k,0,0,k,-q.x*k,-q.y*k);JOB={key:n[1],c,x,it:mal(q,n[2],n[3])}}
  const G0=g;g=JOB.x;let r;try{r=JOB.it.next()}finally{g=G0}if(!r||r.done){if(TIL.size>=80)TIL.delete(TIL.keys().next().value);TIL.set(JOB.key,JOB.c);JOB=null}}while(performance.now()-t0<ms)}
function stands(){ny();const f=S.cheer||[0,0],cf=S.cf||0,s=f[0]>0?1:f[1]>0?2:0,ph=s?(cf>>3)&1:(cf>>6)&1,vw=VW/ZM,vh=VH/ZM;
 const inde=(q,m)=>q.x<cx+vw+m&&q.x+q.w>cx-m&&q.y<cam+vh+m&&q.y+q.h>cam-m,hent=(q,s,ph)=>{const key=q.i+'|'+s+ph,c=TIL.get(key);if(c){TIL.delete(key);TIL.set(key,c)}return c};
 // jubel forberedes, mens et hold angriber, så den er klar, når målet falder
 const by=(ball.y-T)/LEN,an=s||(by<.3?1:by>.7?2:0),mgl=(s,ph,m)=>{for(const q of FL)if((m==null||inde(q,m))&&!TIL.has(q.i+'|'+s+ph))return[q,q.i+'|'+s+ph,s,ph]},naeste=()=>mgl(0,0,0)||(s&&(mgl(s,ph,0)||mgl(s,1-ph,0)))||mgl(0,0)||(an&&(mgl(an,0,90)||mgl(an,1,90)))||mgl(0,1,60);
 byg(FRISK?220:S.intro>0?6:s?3:2,naeste);FRISK=0;
 for(const q of FL){if(!inde(q,0))continue;const c=hent(q,s,ph)||hent(q,s,1-ph)||hent(q,0,ph)||hent(q,0,0);if(c)g.drawImage(c,q.x,q.y,q.w+.4,q.h+.4);else{g.fillStyle=dk(TM[hj()][1],.4);g.fillRect(q.x,q.y,q.w+.4,q.h+.4)}}
 if(s)for(const q of FG)if(q[2]==s-1&&q[0]>cx-40&&q[0]<cx+vw+10&&q[1]>cam-4&&q[1]<cam+vh+40)flag(q[0],q[1],TM[s-1][1],TM[s-1][2]==TM[s-1][1]?'#ffffff':TM[s-1][2],q[3],q[4],cf*.13)}
""")
# ---------- hakken: figurer ----------
one("function drawP(p){FIG.tegn(p)}","function drawP(p){if(p.x<cx-70||p.x>cx+VW/ZM+70||p.y<cam-20||p.y>cam+VH/ZM+75)return;FIG.tegn(p)}")
one("function nyRamme(){NYT=0}","let SPT=0,RNR=0;function nyRamme(){NYT=0;SPT=0;RNR++}\n// højst 2 nye figurer pr. billede; boldholderen, målscoreren og den valgte spiller går forrest\nfunction vent(p){if(!p||!p.sidst)return false;if(p===ctl||p===ctl2||p===ball.owner||p===S.scr||p.kk>0||p.dvT>0)return NYT>=4||SPT>6;return NYT>=2||SPT>2.5||((p.i+p.t+RNR)&1)==1}")
one("if(!q.t||q.t===HV+1||NYT>=3)","if(!q.t||q.t===HV+1||NYT>=2)")
one("else if(NYT>=4&&p&&p.sidst&&p.sidstC===C.id)return p.sidst;NYT++;ST.ny++;","else if(p&&p.sidstC===C.id&&vent(p))return p.sidst;const t0=performance.now();NYT++;ST.ny++;")
one("if(p){p.sidst=c;p.sidstC=C.id}return c}","if(p){p.sidst=c;p.sidstC=C.id}SPT+=performance.now()-t0;return c}")
# en genbrugt tegneflade må ikke stadig være en anden spillers "sidste" billede
one("SPR.delete(a);c=o.c}","SPR.delete(a);c=o.c;for(const q of P)if(q.sidst===c)q.sidst=null}")
# ---------- trøjer ----------
cut("const kitEff=","\nfunction pickKit(","""// Trøjer sammenlignes som mønster: hver trøje er en blanding af farver, og afstanden er, hvor meget farve der skal "flyttes" for at gøre dem ens
const LABC={};function lab(c){if(LABC[c])return LABC[c];const f=v=>v>.008856?Math.cbrt(v):7.787*v+16/116,[r,q,b]=rgbOf(c).map(v=>{v/=255;return v>.04045?Math.pow((v+.055)/1.055,2.4):v/12.92}),X=f((r*.4124+q*.3576+b*.1805)/.9505),Y=f(r*.2126+q*.7152+b*.0722),Z=f((r*.0193+q*.1192+b*.9505)/1.089);return LABC[c]=[116*Y-16,500*(X-Y),200*(Y-Z)]}
const farveD=(a,b)=>{const x=lab(a),y=lab(b);return Math.min(75,Math.hypot(x[0]-y[0],x[1]-y[1],x[2]-y[2]))},
 kitMix=t=>{const w=!t[3]||t[3]==t[1]?0:/^[vhlc]$/.test(t[5])?.5:/^[xab]$/.test(t[5])?.25:t[5]=='p'?.12:t[5]=='s'?.35:0;return w?[[t[1],1-w],[t[3],w]]:[[t[1],1]]},
 kitD=(a,b)=>{const A=kitMix(a),B=kitMix(b),D=(i,j)=>farveD(A[i][0],B[j][0]);if(A.length==1)return B.reduce((q,e,j)=>q+e[1]*D(0,j),0);if(B.length==1)return A.reduce((q,e,i)=>q+e[1]*D(i,0),0);
  const p=A[0][1],q=B[0][1],f=x=>x*D(0,0)+(p-x)*D(0,1)+(q-x)*D(1,0)+(1-p-q+x)*D(1,1);return Math.min(f(Math.max(0,p+q-1)),f(Math.min(p,q)))},KITMIN=45;
const RESERVE=[['#ffffff','#ffffff'],['#ffd400','#111111'],['#111111','#111111'],['#ff6a00','#111111'],['#7fd4f0','#ffffff'],['#c8102e','#c8102e'],['#5b1a8a','#ffffff']];
""".rstrip())
cut("function pickKit(","\nfunction kitsOf(","function pickKit(A,B){return pickKits(A,B)[1]}")
cut("function pickKits(A,B){","\nfunction ","@@") if 0 else None
i=s.index("function pickKits(A,B){");j=s.index("return best}",i)+len("return best}")
s=s[:i]+"""function pickKits(A,B){let ka=kitsOf(A),kb=kitsOf(B);if(!ka.length)ka=[A];if(!kb.length)kb=[B];const ord=[];for(let i=0;i<ka.length;i++)for(let j=0;j<kb.length;j++)ord.push([i,j,(i?3:0)+(j?1:0)]);ord.sort((x,y)=>x[2]-y[2]);
 for(const[i,j,v]of ord)if(v<3&&kitD(ka[i],kb[j])>=KITMIN)return[ka[i],kb[j]];
 // ingen af udeholdets trøjer passer: hjemmeholdet skifter, og ellers får udeholdet en ensfarvet reservetrøje
 for(const[i,j]of ord)if(kitD(ka[i],kb[j])>=KITMIN)return[ka[i],kb[j]];
 let best=null,bd=-1;for(const[c,sh]of RESERVE){const k=[B[0],c,sh,null,c,''],d=kitD(ka[0],k);if(d>bd){bd=d;best=k}}return[ka[0],best]}"""+s[j:]
# målmænd: farver, der skiller sig ud fra begge hold og hinanden
one("const c=p.t?'#ff4fd8':'#00d5ee';","const c=gkFarver()[p.t];")
one("gl:p.t?'#7CFC00':'#ffd60a'","gl:c=='#7CFC00'||c=='#ffd60a'?'#ffffff':p.t?'#7CFC00':'#ffd60a'")
one("const LOOK=new Map();","""const LOOK=new Map();let GKF=null;
function gkFarver(){if(GKF&&GKF.a===TM[0]&&GKF.b===TM[1])return GKF.f;const L=['#00d5ee','#ff4fd8','#7CFC00','#ff7a00','#ffd60a','#8a4bff'],d=(c,t)=>kitD([0,c],TM[t]),v=(st,uden)=>{let b=null,bd=-1;for(const c of st.concat(L)){if(c==uden)continue;const m=Math.min(d(c,0),d(c,1));if(m>=40)return c;if(m>bd){bd=m;b=c}}return b},f0=v(['#00d5ee']),f1=v(['#ff4fd8'],f0);GKF={a:TM[0],b:TM[1],f:[f0,f1]};return GKF.f}""")
one("ref=[TM[0][1],TM[1][1],'#00d5ee','#ff4fd8'].map(hx)","ref=[TM[0][1],TM[1][1],...FIG.gkFarver()].map(hx)")
one("cands=['#ccff00','#00e5ff','#111111']","cands=['#ccff00','#00e5ff','#111111','#ff7a00']")
one("folkFor,BOOT,FOLK}","folkFor,BOOT,FOLK,gkFarver}")
# ---------- Superligaens stadions ----------
one("for(const[tm,n,cl,base,rf,tn,str]of PLS)STAD.push","""// Superligaen 2026/27: [hold, stadion, stribebredde, pladser, udeafsnit]. Venstre side er hovedtribunen med udskiftningsbænkene
const SLS=[['AGF','Ceres Park Vejlby',20,12000,['top',.6,1]],['Brøndby','Brøndby Stadion',18,28000,['top',.66,1]],['FC København','Parken',24,38009,['top',.64,1]],['AC Horsens','Hybel Arena Horsens',20,10400,['left',.8,1]],['Lyngby','Lyngby Stadion',18,10100,[['top',.12,.62],['left',0,.16]]],['FC Midtjylland','MCH Arena',22,11809,['top',.62,1]],['FC Nordsjælland','Right to Dream Park',26,9900,['top',0,.42]],['OB','Nature Energy Park',20,15633,['top',.6,1]],['Randers FC','Cepheus Park Randers',18,11801,['bottom',.5,1]],['Silkeborg IF','JYSK Park',24,10000,['top',.62,1]],['SønderjyskE','Sydbank Park',20,10100,['bottom',.2,.8]],['Viborg FF','Energi Viborg Arena',20,10000,['top',.3,.78]]];
for(const[team,n,tn,cap,away]of SLS)STAD.push({n,team,base:'#222',cm:'m',tn,r:.5,cap,away,bowl:1,D:100,rf:Object.assign({},RF0),sp:null});
for(const[tm,n,cl,base,rf,tn,str]of PLS)STAD.push""")
one("'Tottenham Hotspur':{d:[1,1,1.25,.9]","""// d er her tribunens dybde i enheder/100. st=ståtribune, sd=sædefarve, gl=glasfront med loger, fan=[side,fra,til,banner], om=omgivelser, by=bygninger, rf=tagfarve, sp=afstand mellem tagspær
'AGF':{d:[.98,.62,.58,.58],cn:[0,0,0,0],tr:[1,1,1,1],rc:[.62,0,0,0],tx:[0,0,0,0],st:[0,0,1,1],sd:['#e9edf2'],fan:['bottom',.2,.8,'AGF'],om:'skov',rf:'#8d95a1',sp:46},
'Brøndby':{d:[1.75,1.62,1.5,1.58],cn:[1,1,1,1],tr:[2,2,2,2],rc:[.62,.62,.62,.62],tx:['BRØNDBY IF','BRØNDBY IF','BRØNDBY IF','SYDSIDEN'],sd:['#ffd400','#ffd400','#0a2f8c','#ffd400'],fs:1,fan:['bottom',.06,.94,'SYDSIDEN'],bc:'#0a2f8c',om:'skov',rf:'#c9ced6',sp:58},
'FC København':{d:[1.95,1.95,1.25,1.85],cn:[1,1,1,1],tr:[2,2,1,2],rc:[.7,.7,.62,.7],tx:['FC KØBENHAVN','PARKEN',0,'SEKTION 12'],sd:['#c3c9d2'],gl:[.9,0,.6,0],fan:['bottom',.05,.95,'SEKTION 12'],bc:'#003d8f',om:'by',rf:'#e3e7ec',sp:92,by:[D=>[BX0-D[0]-24,BY0-D[2]-24,D[0]*.92,D[2]*1.02,'#3f5f7d'],D=>[BX1+D[1]+24-D[1]*.92,BY0-D[2]-24,D[1]*.92,D[2]*1.02,'#3f5f7d'],D=>[BX0-D[0]-24,BY1+D[3]+24-D[3]*.8,D[0]*.92,D[3]*.8,'#3f5f7d'],D=>[BX1+D[1]+24-D[1]*.92,BY1+D[3]+24-D[3]*.8,D[1]*.92,D[3]*.8,'#3f5f7d']]},
'AC Horsens':{d:[1.05,1.05,.72,.66],cn:[2,2,2,2],tr:[1,1,1,1],rc:[.8,.8,.4,.4],tx:[0,0,0,0],sd:['#f2c200','#f2c200','#22252c','#22252c'],fan:['right',0,.24,'DEN GULE FARE'],om:'skov',rf:'#f1f3f6',sp:38},
'Lyngby':{d:[.92,.84,.5,.5],cn:[0,0,0,0],tr:[1,1,1,1],rc:[.8,.62,0,0],tx:[0,0,0,0],st:[0,0,1,1],sd:['#1d4ea8'],fan:['bottom',.2,.8,'KOM SÅ LYNGBY'],om:'skov',rf:'#6f7885',sp:52},
'FC Midtjylland':{d:[1.05,1.05,.95,.95],cn:[0,0,0,0],tr:[1,1,1,1],rc:[.8,.8,.76,.76],tx:[0,0,0,0],sd:['#c8101e'],gl:[.86,0,0,0],fan:['bottom',.1,.9,'ULVENE'],om:'park',rf:'#24272e',sp:70},
'FC Nordsjælland':{d:[1.1,.8,.74,.92],cn:[0,0,0,0],tr:[1,1,1,1],rc:[.72,.6,.6,.66],tx:[0,0,0,0],sd:['#c8102e','#c8102e','#ffd100','#c8102e'],gl:[.66,.7,0,.68],fan:['bottom',.25,.75,'FC NORDSJÆLLAND'],om:'skov',rf:'#9aa2ad',sp:56,by:[D=>[BX0+120,BY1+D[3]+12,W-200,70,'#a9785c','HOTEL']]},
'OB':{d:[1.15,1.32,.95,.98],cn:[0,0,0,0],tr:[1,2,1,1],rc:[.7,.66,.5,.5],tx:['OB','OB',0,0],sd:['#1450a0','#1450a0','#e9edf2','#1450a0'],gl:[.8,0,0,0],fan:['bottom',.08,.92,'RICHARD MØLLER NIELSEN'],bc:'#1450a0',om:'park',rf:'#d5dae1',sp:60},
'Randers FC':{d:[.92,1.1,.84,.98],cn:[0,0,0,0],tr:[1,1,1,1],rc:[.72,.7,.66,.6],tx:[0,0,0,0],sd:['#1d3f94','#1d3f94','#1d3f94','#9fa6b0'],gl:[.8,0,.66,0],fan:['right',.55,.95,'KOM SÅ RANDERS'],om:'park',rf:'#7f8ea6',sp:48},
'Silkeborg IF':{d:[1.02,.95,.86,.86],cn:[1,1,1,1],tr:[1,1,1,1],rc:[.8,.8,.76,.76],tx:[0,0,0,0],sd:['#c8102e'],gl:[.72,0,0,0],fan:['bottom',.2,.8,'SØHØJLANDETS HELTE'],om:'skov',rf:'#2c3038',sp:44},
'SønderjyskE':{d:[1.02,.98,.66,.56],cn:[0,0,0,0],tr:[1,1,1,1],rc:[.74,.7,.5,0],tx:[0,0,0,0],st:[0,0,0,1],sd:['#6fb1e4','#6fb1e4','#e9edf2'],fan:['top',.2,.8,'SØNDERJYSKE'],om:'park',rf:'#c3ccd8',sp:50},
'Viborg FF':{d:[1.12,.98,.8,.8],cn:[0,0,0,0],tr:[1,1,1,1],rc:[.78,.74,.72,.72],tx:[0,0,0,0],sd:['#1a8f3c'],gl:[.76,0,0,0],fan:['bottom',.33,.67,'VIBORG FF'],om:'skov',rf:'#7b848f',sp:54},
'Tottenham Hotspur':{d:[1,1,1.25,.9]""")
one("rc:a.rc.map(v=>v*.5)}),a.d.map(v=>Math.round((st.D||100)*v))]","rc:a.rc.map(v=>v*.43)}),a.d.map(v=>Math.round((st.D||100)*v*(a.om?1:1.75)))]")
one("const x0=BX0-DP[0]-8,x1=BX1+DP[1]+8,y0=BY0-DP[2]-8,y1=BY1+DP[3]+8;FL=[];","const OM=56,x0=BX0-DP[0]-OM,x1=BX1+DP[1]+OM,y0=BY0-DP[2]-OM,y1=BY1+DP[3]+OM;FL=[];")
one("function pitch(){const st=STAD[SI]||STAD[0];g.fillStyle=st.team?'#0d1117':(st.gap||'#1a5220');","function pitch(){const st=STAD[SI]||STAD[0];setSpec(st);g.fillStyle=SPC.om&&SPC.om!='by'?'#3c5432':'#3f434a';")
one("if(sat(b)<30&&sat(h[1])<30)b='#c8102e';","if(sat(b)<30&&sat(h[1])<30)b=h[3]&&sat(h[3])>=30?h[3]:'#c8102e';")
# kamera: dobbelt så meget tribune
one("clamp(FY-vh/2+FVY*22,T-176,B+142-vh),tx=clamp(FX-vw/2+FVX*22,-142,W+142-vw)","clamp(FY-vh/2+FVY*22,T-MT-Math.min(205,DP[2]+34),B+MB+Math.min(190,DP[3]+30)-vh),tx=clamp(FX-vw/2+FVX*22,-MX-Math.min(190,DP[0]+26),W+MX+Math.min(190,DP[1]+26)-vw)")
one("const Dm=((STAD[SI]||STAD[0]).D||110)*1.2","setSpec(STAD[SI]||STAD[0]);const Dm=Math.max(...DP)+16")
one("G.push({m:1,x:x<0?BX0-46:BX1+46,y:y<0?BY0+158:BY1+4,","G.push({m:1,x:x<0?BX0-34:BX1+34,y:y<0?BY0-8:BY1+52,")
one("const LYS={'Arsenal'","const LYS={'AGF':{k:'m',h:88,rk:2,sj:3,tynd:1},'Brøndby':{k:'m',h:128,rk:4,sj:5},'FC København':{k:'r',L:13,R:13,T:7,B:7},'AC Horsens':{k:'r',L:9,R:9,T:3,B:3},'Lyngby':{k:'m',h:92,rk:3,sj:3,tynd:1},'FC Midtjylland':{k:'m',h:124,rk:4,sj:4},'FC Nordsjælland':{k:'m',h:96,rk:3,sj:3,tynd:1},'OB':{k:'m',h:120,rk:4,sj:4},'Randers FC':{k:'m',h:104,rk:3,sj:4},'Silkeborg IF':{k:'r',L:10,R:10,T:5,B:5},'SønderjyskE':{k:'m',h:98,rk:3,sj:3,tynd:1},'Viborg FF':{k:'m',h:104,rk:3,sj:4},\n'Arsenal'")
# ---------- hakken: kampstart ----------
one("if(!TURF||TURF.sk!==sk){TURF=mkTurf();TURF.sk=sk}g.drawImage(TURF,-MX","if(!TURF||TURF.sk!==sk){const tk=SI+'|'+sk+'|'+(RS*ZM0).toFixed(2);if(!TGEM||TGEM.tk!==tk){TGEM=mkTurf();TGEM.tk=tk;TGEM.sk=sk;const q=TGEM.lille=document.createElement('canvas');q.width=Math.ceil(TGEM.width*.45);q.height=Math.ceil(TGEM.height*.45);const x=q.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(TGEM,0,0,q.width,q.height)}TURF=TGEM}g.drawImage(ZM<ZM0*.55?TURF.lille:TURF,-MX")
one("let GFL=null;","let GFL=null,TGEM=null;")
s=s.replace("Sensible 0.111","Sensible 0.112")
open(DST,'w',encoding='utf-8').write(s)

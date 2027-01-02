# ---- 0.135: scoretavle som i tv. pl = Premier League, cl = Champions League, ellers neutral
i=h.index('function tavleB(){');j=h.index('return{start,rest,mangler,byg',i)
h=h[:i]+r"""const TVF="BC,'Arial Narrow',Arial,sans-serif",HX=c=>/^#[0-9a-f]{6}$/i.test(c)?c:'#1b2a4a',LY=n=>{n=HX(n);const c=[1,3,5].map(i=>parseInt(n.substr(i,2),16));return(c[0]*.3+c[1]*.59+c[2]*.11)/255};
function tvStil(){const a=TM[0][0],b=TM[1][0],i=c=>COMPS[c].teams.some(t=>t[0]==a)&&COMPS[c].teams.some(t=>t[0]==b);return TVT[COMP]?COMP:['pl','ll','bl','sl','nat','cl'].find(i)||'std'}
const TVT={pl:{bg:'#37003c',ur:'#5f1268',ui:'#ffffff',r:4},cl:{bg:'#0a1045',ur:'#050a2e',ui:'#ffffff',r:10},
 ll:{bg:'#15151d',ur:'#f2443c',ui:'#ffffff',r:3,no:'#ff7a70'},bl:{bg:'#ffffff',tx:'#14151a',ur:'#d20515',ui:'#ffffff',sb:'#14151a',sf:'#ffffff',r:2,no:'#d20515',da:'#6a6f7a'},
 sl:{bg:'#7d0f1e',ur:'#56070f',ui:'#ffffff',r:6,no:'#ffc9cf'},nat:{bg:'#0a3a2a',ur:'#06261b',ui:'#ffd54a',r:7,no:'#ffd54a'},std:{bg:'#0d1226',ur:'#1f2747',ui:'#ffe27a',r:7}};
function tvM(s){return(g.measureText?(g.measureText(s)||{}).width:0)||s.length*9}
function tavleB(){const st=tvStil(),C=TVT[st],tx=C.tx||'#ffffff',X=8,Y=8,H=30,BR=242,c=S.clock,mi=Math.floor(c),se=Math.floor((c-mi)*60),lim=S.half==1?45:90,late=mi>=lim-3&&(S.cf>>4&1),my=Y+H/2+1,F=(s,x,z,col,al,mw)=>{g.font='800 '+z+'px '+TVF;g.textAlign=al||'left';g.fillStyle=col;mw?g.fillText(s,x,my,mw):g.fillText(s,x,my)},
 bund=(x,w)=>{g.fillStyle='rgba(0,0,0,.3)';g.beginPath();g.roundRect(x+1,Y+3,w,H,C.r);g.fill();g.beginPath();g.roundRect(x,Y,w,H,C.r);g.clip();if(st=='cl'){const q=g.createLinearGradient(x,0,x+w,0);q.addColorStop(0,'#0a1045');q.addColorStop(.5,'#1b2a9c');q.addColorStop(1,'#0a1045');g.fillStyle=q}else g.fillStyle=C.bg;g.fillRect(x,Y,w,H)},
 ur=String(mi).padStart(2,'0')+':'+String(se).padStart(2,'0'),k=[HX(TM[0][1]),HX(TM[1][1])],ink=n=>LY(n)>.58?(st=='pl'?'#37003c':'#0a1045'):'#ffffff';
 g.save();g.textBaseline='middle';g.save();bund(X,BR);
 g.fillStyle=C.ur;g.fillRect(X,Y,56,H);F(ur,X+28,19,late?(st=='ll'||st=='bl'?'#ffd60a':'#ff5a78'):C.ui,'center');
 if(st=='pl'){ // holdnavn på lilla, målene på trøjens farve
  F(cd(TM[0]),X+87,22,'#ffffff','center',50);F(cd(TM[1]),X+211,22,'#ffffff','center',50);
  for(const t of[0,1]){const x=X+117+t*32;g.fillStyle=k[t];g.fillRect(x,Y,31,H);F(''+S.score[t],x+15.5,24,ink(k[t]),'center',28)}}
 else{ // kraftig kant i trøjens farve yderst, stillingen i midten
  const a=X+56,e=X+BR;g.fillStyle=k[0];g.fillRect(a,Y,6,H);g.fillStyle=k[1];g.fillRect(e-6,Y,6,H);g.fillStyle=HX(TM[0][3]||TM[0][2]);g.fillRect(a,Y+H-8,6,8);g.fillStyle=HX(TM[1][3]||TM[1][2]);g.fillRect(e-6,Y+H-8,6,8);
  F(cd(TM[0]),a+35,22,tx,'center',50);F(cd(TM[1]),e-35,22,tx,'center',50);const m=(a+e)/2;
  g.fillStyle=C.sb||(st=='cl'?'#ffffff':'#f3f5fa');if(st=='cl'){g.beginPath();g.moveTo(m-25,Y);g.lineTo(m+31,Y);g.lineTo(m+25,Y+H);g.lineTo(m-31,Y+H);g.fill()}else g.fillRect(m-30,Y,60,H);F(S.score[0]+' - '+S.score[1],m,23,C.sf||C.bg,'center',50)}
 if(st=='cl'){const q=g.createLinearGradient(0,Y,0,Y+H);q.addColorStop(0,'rgba(120,200,255,.28)');q.addColorStop(.4,'rgba(120,200,255,0)');g.fillStyle=q;g.fillRect(X,Y,BR,H)}
 g.restore();
 if(ball.owner)S.hld=ball.owner;const p=S.hld;if(p&&S.mode!='title'){const no=String(p.no||''),nm=String(p.nm||'').toUpperCase();g.font='800 19px '+TVF;const w=Math.min(170,tvM(nm))+48,x=VW-8-w,kt=HX(TM[p.t][1]);g.save();bund(x,w);g.fillStyle=kt;if(st=='pl'){g.fillRect(x,Y,31,H);F(no,x+15.5,19,ink(kt),'center',26)}else{g.fillRect(x,Y,6,H);F(no,x+21,19,C.no||(st=='cl'?'#7fd4ff':'#ffe27a'),'center',24)}F(nm,x+38,19,tx,'left',170);g.restore()}
 g.restore()}
// når der scores, fejer klubbens farver hen over tavlen
function tavleMaal(){if(S.mode!='goal')return;const a=S.cf-(S.cel0||S.cf),n=78;if(a<0||a>n)return;const st=tvStil(),X=8,Y=8,W9=242,H=30,t=1-S.kt,f=fanF(t),c=[HX(f[0]),HX(f[1]==f[0]?'#ffffff':f[1]),HX(f[0])],u=a/n;g.save();g.beginPath();g.roundRect(X,Y,W9,H,TVT[st].r);g.clip();
 const ind=gled(u*3.2),ud=gled((u-.62)/.38);for(let i=0;i<3;i++){const d=i*22,x0=X-70+(W9+110)*ud*1.05-d*(1-ud),x1=X-40+(W9+110)*ind-d;if(x1<=x0)continue;g.fillStyle=c[i];g.beginPath();g.moveTo(x0+16,Y);g.lineTo(x1+16,Y);g.lineTo(x1,Y+H);g.lineTo(x0,Y+H);g.fill()}
 if(ind>.9&&ud<.25){g.textBaseline='middle';g.textAlign='center';g.fillStyle=LY(c[2])>.58?'#101020':'#ffffff';let z=23;const nm=String(TM[t][0]).toUpperCase();do{g.font='800 '+z+'px '+TVF}while(tvM(nm)>W9-24&&--z>12);g.fillText(nm,X+W9/2,Y+H/2+1)}g.restore()}
"""+h[j:]
one("g.drawImage(TC,0,0,VW,TC.height/RS);\n const F=","g.drawImage(TC,0,0,VW,TC.height/RS);tavleMaal();\n const F=")
one("solBag,iSkygge,folk,tavle}})();","solBag,iSkygge,folk,tavle,tvStil,TVT}})();")
# målskiltet følger samme stil
one("F=\"system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif\",mt=","st=ARENA.tvStil(),F=\"BC,'Arial Narrow',Arial,sans-serif\",mt=")
one("g.beginPath();g.roundRect(x+2,y+4,w,h,12);g.fill();g.beginPath();g.roundRect(x,y,w,h,12);g.clip();","g.beginPath();g.roundRect(x+2,y+4,w,h,ARENA.TVT[st].r);g.fill();g.beginPath();g.roundRect(x,y,w,h,ARENA.TVT[st].r);g.clip();")
one("g.fillStyle='#0e1528';g.fillRect(x,y+46,w,h-46);","if(st=='cl'){const q=g.createLinearGradient(x,0,x+w,0);q.addColorStop(0,'#0a1045');q.addColorStop(.5,'#1b2a9c');q.addColorStop(1,'#0a1045');g.fillStyle=q}else g.fillStyle=ARENA.TVT[st].bg;g.fillRect(x,y+46,w,h-46);")
one("g.font='800 20px '+F","g.font='800 25px '+F")
one("let sz=27;","let sz=34;")
one("g.font='800 17px '+F;g.fillStyle='#ffe600'","g.font='800 21px '+F;g.fillStyle=st=='std'?'#ffe600':'#ffffff'")
one("let z=14;g.textAlign=i?","let z=18;g.textAlign=i?")
one("g.fillStyle=i==t?'#ffffff':'#aeb8cc'","g.fillStyle=i==t?(ARENA.TVT[st].tx||'#ffffff'):(ARENA.TVT[st].da||'#c3bfd2')")
one("g.fillStyle=st=='std'?'#ffe600':'#ffffff'","g.fillStyle=ARENA.TVT[st].tx||(st=='std'?'#ffe600':'#ffffff')")

# ---- 0.137: hver liga får sin egen opbygning, ikke kun farver
i=h.index('function tavleB(){');j=h.index('// når der scores, fejer klubbens farver',i)
h=h[:i]+r"""const TVG={pl:[262,30],cl:[242,30],ll:[150,56],bl:[142,58],sl:[242,30],nat:[242,30],std:[242,30]};
// savtakket lodret kant fra top til bund
function tvSav(x,y,h,n,d){for(let i=0;i<n;i++){g.lineTo(x+d,y+h*(i+.5)/n);g.lineTo(x,y+h*(i+1)/n)}}
function tavleB(){const st=tvStil(),C=TVT[st],tx=C.tx||'#ffffff',X=8,Y=8,[BR,H]=TVG[st],c=S.clock,mi=Math.floor(c),se=Math.floor((c-mi)*60),lim=S.half==1?45:90,late=mi>=lim-3&&(S.cf>>4&1),F=(s,x,y,z,col,al,mw)=>{g.font='800 '+z+'px '+TVF;g.textAlign=al||'left';g.fillStyle=col;mw?g.fillText(s,x,y,mw):g.fillText(s,x,y)},R=(x,y,w,h,f)=>{g.fillStyle=f;g.fillRect(x,y,w,h)},
 bund=(x,w,h)=>{g.fillStyle='rgba(0,0,0,.3)';g.beginPath();g.roundRect(x+1,Y+3,w,h,C.r);g.fill();g.beginPath();g.roundRect(x,Y,w,h,C.r);g.clip();if(st=='cl'){const q=g.createLinearGradient(x,0,x+w,0);q.addColorStop(0,'#0a1045');q.addColorStop(.5,'#1b2a9c');q.addColorStop(1,'#0a1045');g.fillStyle=q}else g.fillStyle=C.bg;g.fillRect(x,Y,w,h)},
 ur=String(mi).padStart(2,'0')+':'+String(se).padStart(2,'0'),k=[HX(TM[0][1]),HX(TM[1][1])],k2=[HX(TM[0][3]||TM[0][2]),HX(TM[1][3]||TM[1][2])],ink=n=>LY(n)>.58?'#15101c':'#ffffff',my=Y+16,uc=late?(st=='ll'||st=='bl'?'#ffd60a':'#ff5a78'):C.ui,sk=S.score,kd=[cd(TM[0]),cd(TM[1])];
 g.save();g.textBaseline='middle';g.save();bund(X,BR,H);
 if(st=='pl'){ // holdene på trøjens farve, savtakket kant ind mod den lilla midte, uret yderst
  const a=X,m0=X+66,m1=X+144,e=X+210;
  g.fillStyle=k[0];g.beginPath();g.moveTo(a,Y);g.lineTo(m0,Y);tvSav(m0,Y,H,4,7);g.lineTo(a,Y+H);g.fill();
  g.fillStyle=k[1];g.beginPath();g.moveTo(e,Y);g.lineTo(m1,Y);tvSav(m1,Y,H,4,-7);g.lineTo(e,Y+H);g.fill();
  F(kd[0],a+33,my,23,ink(k[0]),'center',56);F(kd[1],e-33,my,23,ink(k[1]),'center',56);
  F(''+sk[0],m0+22,my,28,'#ffffff','center',30);F(''+sk[1],m1-22,my,28,'#ffffff','center',30);R((m0+m1)/2-1,Y+8,2,H-16,'rgba(255,255,255,.35)');
  R(e,Y,BR-210,H,C.ur);F(ur,e+26,my,18,uc,'center',48)}
 else if(st=='ll'){ // stablet: to rækker med uret nederst
  for(const t of[0,1]){const y=Y+t*19.5;R(X,y,BR,19,t?'#1d1d27':'#15151d');R(X,y,8,19,k[t]);R(X+5.5,y,2.5,19,k2[t]);F(kd[t],X+18,y+10.5,18,'#ffffff','left',80);R(X+BR-38,y,38,19,'#ffffff');F(''+sk[t],X+BR-19,y+10.5,20,'#15151d','center',30)}
  R(X,Y+39,BR,17,C.ur);F(ur,X+BR/2,Y+48,15,uc,'center')}
 else if(st=='bl'){ // to felter i klubbens farve ved siden af hinanden, uret under
  const w=BR/2;for(const t of[0,1]){const x=X+t*w;R(x,Y,w,40,k[t]);const i=ink(k[t]);F(kd[t],x+w/2,Y+9,14,i,'center',60);F(''+sk[t],x+w/2,Y+26,24,i,'center',50);R(x,Y+38,w,2.5,k2[t])}
  R(X+w-.75,Y,1.5,40,'rgba(0,0,0,.35)');R(X,Y+40.5,BR,18,'#ffffff');R(X,Y+40.5,5,18,C.ur);F(ur,X+BR/2,Y+50.5,15,late?'#d20515':'#14151a','center')}
 else{ // vandret: uret først, kraftig kant i trøjens farve, stillingen i midten
  R(X,Y,56,H,C.ur);F(ur,X+28,my,19,uc,'center');const a=X+56,e=X+BR,m=(a+e)/2;R(a,Y,6,H,k[0]);R(e-6,Y,6,H,k[1]);R(a,Y+H-8,6,8,k2[0]);R(e-6,Y+H-8,6,8,k2[1]);
  F(kd[0],a+35,my,22,tx,'center',50);F(kd[1],e-35,my,22,tx,'center',50);
  if(st=='cl'){g.fillStyle='#ffffff';g.beginPath();g.moveTo(m-25,Y);g.lineTo(m+31,Y);g.lineTo(m+25,Y+H);g.lineTo(m-31,Y+H);g.fill()}else R(m-30,Y,60,H,C.sb||'#f3f5fa');F(sk[0]+' - '+sk[1],m,my,23,C.sf||C.bg,'center',50);
  if(st=='cl'){const q=g.createLinearGradient(0,Y,0,Y+H);q.addColorStop(0,'rgba(120,200,255,.28)');q.addColorStop(.4,'rgba(120,200,255,0)');g.fillStyle=q;g.fillRect(X,Y,BR,H)}}
 g.restore();
 if(ball.owner)S.hld=ball.owner;const p=S.hld;if(p&&S.mode!='title'){const no=String(p.no||''),nm=String(p.nm||'').toUpperCase(),h9=st=='ll'||st=='bl'?26:H,y9=Y+h9/2+1;g.font='800 19px '+TVF;const w=Math.min(150,tvM(nm))+46,x=VW-8-w,kt=k[p.t];g.save();bund(x,w,h9);if(st=='pl'){g.fillStyle=kt;g.beginPath();g.moveTo(x,Y);g.lineTo(x+29,Y);tvSav(x+29,Y,h9,4,5);g.lineTo(x,Y+h9);g.fill();F(no,x+15,y9,19,ink(kt),'center',25)}else if(st=='bl'){R(x,Y,31,h9,kt);F(no,x+15.5,y9,18,ink(kt),'center',26)}else{R(x,Y,6,h9,kt);F(no,x+21,y9,19,C.no||(st=='cl'?'#7fd4ff':'#ffe27a'),'center',24)}F(nm,x+38,y9,19,tx,'left',150);g.restore()}
 g.restore()}
"""+h[j:]
one("X=8,Y=8,W9=242,H=30,t=1-S.kt,f=fanF(t)","X=8,Y=8,[W9,H]=TVG[st],t=1-S.kt,f=fanF(t)")
one("let z=23;const nm=String(TM[t][0])","let z=H>40?28:23;const nm=String(TM[t][0])")
one("TC.height=Math.ceil(46*RS)","TC.height=Math.ceil(72*RS)")
one("x.clearRect(0,0,VW,46)","x.clearRect(0,0,VW,72)")
# målscorerne: under de vandrette tavler, til højre for de stablede
one("if(l){F(l,t?X+241:X+3,Y+45,9.5,'rgba(0,0,0,.75)',t?'right':'left',116);F(l,t?X+240:X+2,Y+44,9.5,'#fff',t?'right':'left',116)}","if(l){const[w8,h8]=TVG[tvStil()],hoj=h8>40,x8=hoj?X+w8+8:t?X+w8-2:X+2,y8=hoj?Y+38+t*13:Y+44,a8=!hoj&&t?'right':'left';F(l,x8+1,y8+1,9.5,'rgba(0,0,0,.75)',a8,hoj?180:118);F(l,x8,y8,9.5,'#fff',a8,hoj?180:118)}")

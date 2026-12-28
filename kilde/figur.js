// hoveder beregnes i en baggrundstråd; 9 vinkler pr. person, resten er spejlinger
let MISS=0,HV=0,WK=null,WQ=0;const HK={},HP={},HN=40;
function hovedFaerdig(key,D){const c=document.createElement('canvas');c.width=c.height=HN;const x=c.getContext('2d'),im=x.createImageData(HN,HN);im.data.set(D);x.putImageData(im,0,0);HK[key]=c;delete HP[key];HV++}
function hovedBed(fo,n){const key=fo+'|'+n;if(HK[key]||HP[key])return;HP[key]=1;const y=90-n*22.5;
 if(WK===null){try{const u=URL.createObjectURL(new Blob([hovedPix.toString()+';onmessage=e=>{const[k,F,y,N]=e.data,D=hovedPix(F,y,N);postMessage([k,D],[D.buffer])}'],{type:'text/javascript'}));WK=new Worker(u);WK.onmessage=e=>hovedFaerdig(e.data[0],e.data[1]);WK.onerror=()=>{WK=false;for(const q in HP)delete HP[q];HV++}}catch(e){WK=false}}
 if(WK){WK.postMessage([key,FOLK[fo],y,HN])}else if(S.cf!==WQ){WQ=S.cf;try{hovedFaerdig(key,hovedPix(FOLK[fo],y,HN))}catch(e){}}else delete HP[key]}
function hovedS(fo,a){let r=Math.round(((a%360)+360)%360/22.5)%16,fl=false;if(r>4&&r<12){r=8-r;fl=true}if(r>4)r-=16;const n=4-r,c=HK[fo+'|'+n];if(!c){hovedBed(fo,n);return null}return{c,fl}}
const LOOK=new Map();
function look(p){let q=LOOK.get(p);if(q&&q.tm===TM[p.t]&&q.nm===p.nm)return q.C;const T0=TM[p.t],fo=folkFor(p.t==2?'Dommer':T0[0],p.i,p.nm),pt=T0[5],C={id:0,fo,t:T0[1],sl:T0[3]&&pt=='s'?T0[3]:T0[1],sh:T0[2],so:T0[4]||T0[1],sk:'rgb('+FOLK[fo].sk.join(',')+')',bt:p.t==2?BOOT[1]:BOOT[(p.i*5+p.t*2)%6]};
 if(T0[3]&&pt&&pt!='s'){C.pt=pt;C.c3=T0[3]}if(p.gk){const c=p.t?'#ff4fd8':'#00d5ee';Object.assign(C,{t:c,sl:c,so:c,sh:'#26282f',ls:c,gl:p.t?'#7CFC00':'#ffd60a',pt:0})}
 if(LOOK.size>60)LOOK.clear();C.id=[C.fo,C.t,C.sh,C.so,C.sl,C.pt,C.c3,p.gk?1:0,BOOT.indexOf(C.bt)].join('/');LOOK.set(p,{tm:TM[p.t],nm:p.nm,C});return C}
function varm(){if(typeof P=='undefined')return;for(const p of P){const C=look(p);for(let n=0;n<9;n++)hovedBed(C.fo,n)}}
// stillinger
const GLID={L:{h:60,k:100,a:-20,ab:75},R:{h:84,k:4,a:-8,ab:4},aL:{s:-58,e:20,ab:30},aR:{s:30,e:40,ab:55},ln:-42,tw:-10,sd:0,H:1.8},SID={L:{h:112,k:92,a:0,ab:6},R:{h:80,k:8,a:0,ab:8},aL:{s:-48,e:6,ab:14},aR:{s:-48,e:6,ab:14},ln:-30,tw:0,sd:0,H:2.4},
 KNAE={L:{h:62,k:88,a:20,ab:8},R:{h:4,k:92,a:-60,ab:6},aL:{s:40,e:30,ab:12},aR:{s:20,e:20,ab:22},ln:22,tw:0,sd:0},KAST={L:{h:16,k:14,a:0,ab:4},R:{h:-12,k:8,a:-14,ab:4},aL:{s:168,e:38,ab:8},aR:{s:168,e:38,ab:8},ln:-6,tw:0,sd:0},
 KLAR={L:{h:30,k:46,a:14,ab:16},R:{h:30,k:46,a:14,ab:16},aL:{s:34,e:46,ab:38},aR:{s:34,e:46,ab:38},ln:16,tw:0,sd:0},FANG={L:{h:12,k:18,a:4,ab:6},R:{h:6,k:12,a:4,ab:6},aL:{s:38,e:74,ab:12,a2:-24},aR:{s:38,e:74,ab:12,a2:-24},ln:4,tw:0,sd:0},
 DYK={L:{h:18,k:26,a:-20,ab:4},R:{h:-14,k:40,a:-30,ab:6},aL:{s:164,e:8,ab:6},aR:{s:172,e:8,ab:6},ln:2,tw:0,sd:0,H:10.4},HOP={L:{h:-8,k:62,a:-30,ab:6},R:{h:14,k:48,a:-24,ab:6},aL:{s:18,e:70,ab:58},aR:{s:18,e:70,ab:58},ln:-8,tw:0,sd:0,H:10.6},NIK={L:{h:10,k:40,a:-24,ab:6},R:{h:2,k:56,a:-24,ab:6},aL:{s:-20,e:60,ab:50},aR:{s:-20,e:60,ab:50},ln:22,tw:0,sd:0,H:10.6};
const naer=(a,b,q)=>mixP(a,a,b,b,q);let KSq=null,PSq=null;
function stilling(p){const sp=Math.hypot(p.vx,p.vy),am=sp<.25?0:sp<1.3?.55:1,b=ball,cf=S.cf||0,n=v=>((v%1)+1)%1;if(!KSq){KSq=KS();PSq=PS2()}
 if(p.slide>0)return['g',()=>GLID,Math.atan2(p.sdy||0,p.sdx||0)];
 if(p.stun>0){if(p.stun>26)return['s',()=>SID];const q=Math.ceil(p.stun/26*6);return['k'+q+(p.gk?0:0),()=>q>3?naer(KNAE,SID,(q-3)/3*.6):naer(runPose(0,0),KNAE,q/3)]}
 if(p.th&&b.owner===p)return['t',()=>KAST];
 if(p.gk&&b.owner===p){if(am<.5)return['f',()=>FANG];const f=Math.floor(n(p.ph/6.2832)*14);return['F'+f,()=>{const r=runPose(f/14,1);r.aL=FANG.aL;r.aR=FANG.aR;return r}]}
 if(p.kk>0){if(p.kk>=9.5||p.kP==null)p.kP=b.isPass?1:0;const f=Math.min(9,Math.max(0,Math.round(10-p.kk))),P1=p.kP;return['x'+P1+f,()=>seqP(P1?PSq:KSq,KT+f/10*(P1?.34:.36))]}p.kP=null;
 if(p.hold>1&&b.owner===p){const f=Math.min(6,Math.round(p.hold*.8));return['h'+f,()=>seqP(KSq,.12+f*.042)]}
 if(p.hd>0){const f=Math.min(6,Math.floor((14-p.hd)/2)),u=Math.sin(Math.PI*(1-p.hd/14))*5.4;return['n'+f,()=>naer(HOP,NIK,clamp(f/3,0,1)),null,u]}
 if(S.mode=='goal'&&p.t==1-S.kt&&!p.gk){if(p.cjT!==S.cel0){p.cjT=S.cel0;p.cj=p===S.scr?(S.cel0*7+p.i)%5:[1,2,4,5,6,2,5][(p.i*3+S.cel0)%7]}const j=p.cj,f=Math.floor(n(cf/60*1.05+p.i*.17)*14),ct=S.celT;
  if(j==0&&p===S.scr&&ct&&Math.hypot(p.x-ct[0],p.y-ct[1])<74)return['j0'+f,()=>jubel(0,f/14)];
  if(am>.4){const r=Math.floor(n(p.ph/6.2832)*14);if(j==1)return['j1'+r,()=>jubel(1,r/14)];const v=j%3;return['J'+v+r,()=>{const w=runPose(r/14,.95);if(v!=1)w.aR={s:150,e:18,ab:18};if(v)w.aL={s:v==1?70:150,e:v==1?20:18,ab:v==1?60:18};if(v==1)w.aR={s:70,e:20,ab:60};return w}]}
  if(j==6)return['j6'+f,()=>{const w=jubel(2,f/14);w.aL={...w.aR};return w}];return['j'+j+f,()=>jubel(j,f/14)]}
 if(p.t==2&&p.whs>0)return['w',()=>{const w=runPose(0,0);w.aR={s:172,e:4,ab:8};w.aL={s:60,e:110,ab:18,a2:-50};return w}];
 if(p.gk&&am<.5&&Math.abs(b.y-p.y)<430)return['K',()=>KLAR];
 if(!am)return['i',()=>runPose(0,0)];const f=Math.floor(n(p.ph/6.2832)*10);return['r'+(am>.9?1:0)+f,()=>runPose(f/10,am)]}
// færdige figurer gemmes, så de kun tegnes én gang
const SPR=new Map(),SW=56,SX=28,SY=46,SH=58,KF=1.66;let SS=0,NYT=0;const ST={ny:0,kald:0};
function nyRamme(){NYT=0}
function sprite(C,key,dir,mk,p){ST.kald++;const s=Math.min(2.3,RS*ZM0);if(Math.abs(s-SS)>.01){SS=s;SPR.clear();for(const q of P)q.sidst=null}const id=C.id+'#'+key+'#'+dir;let q=SPR.get(id);if(q){SPR.delete(id);SPR.set(id,q);if(!q.t||q.t===HV+1||NYT>=3){if(p)p.sidst=q.c;return q.c}}
 else if(NYT>=4&&p&&p.sidst&&p.sidstC===C.id)return p.sidst;NYT++;ST.ny++;
 let c=q&&q.c;if(!c){if(SPR.size>=900){const[a,o]=SPR.entries().next().value;SPR.delete(a);c=o.c}else c=document.createElement('canvas')}const n=Math.ceil(SW*s),m=Math.ceil(SH*s);if(c.width!=n||c.height!=m){c.width=n;c.height=m}const x=c.getContext('2d');x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,n,m);MISS=0;krop(x,SX*s,SY*s,dir/16*Math.PI*2,mk(),C,KF*s,1);SPR.set(id,{c,t:MISS?HV+1:0});if(p){p.sidst=c;p.sidstC=C.id}return c}
let SKY=null;function nskygge(p){const LK=lysKilder(),G=LK.G;if(LK.c.k!='m'){g.fillStyle='rgba(0,8,14,.15)';for(const a of[.5,2.64,3.7,5.7]){g.beginPath();g.ellipse(p.x+Math.cos(a)*6,p.y+Math.sin(a)*3,9,2.6,Math.atan2(Math.sin(a)*.5,Math.cos(a)),0,7);g.fill()}return}
 if(!SKY){SKY=document.createElement('canvas');SKY.width=96;SKY.height=20;const x=SKY.getContext('2d'),gr=x.createLinearGradient(0,0,96,0);gr.addColorStop(0,'rgba(0,4,12,1)');gr.addColorStop(.6,'rgba(0,4,12,.45)');gr.addColorStop(1,'rgba(0,4,12,0)');x.fillStyle=gr;x.beginPath();x.moveTo(0,6);x.lineTo(60,3.5);x.bezierCurveTo(96,0,96,20,60,16.5);x.lineTo(0,14);x.fill()}
 for(const m of G){const ax=p.x-m.x,ay=p.y-m.y,d=Math.hypot(ax,ay)||1,l=17+d*.032;g.save();g.translate(p.x,p.y);g.rotate(Math.atan2(ay,ax));g.globalAlpha=.12+.3*Math.exp(-d/420);g.drawImage(SKY,0,-5.5,l,11);g.restore()}}
let WT=null;function tegn(p){if(TM!==WT){WT=TM;varm()}const me=p===ctl||p===ctl2,x=p.x,y=p.y,C=look(p),k=1.45,air=p.gk&&p.dvT>0;if(NIGHT)nskygge(p);
 if(me){g.strokeStyle='#ffe600';g.lineWidth=2;g.beginPath();g.ellipse(x,y,8*k,4*k,0,0,7);g.stroke()}
 if(air){const nf=p.dvN||14,ph=nf+28-p.dvT,fl=ph<nf,pr=fl?ph/nf:1,hg=fl?Math.sin(pr*Math.PI)*11*k:0,u=p.dvx||1,op=p.dvT<10?1-p.dvT/10:0;g.fillStyle='rgba(0,0,0,'+(.3*Math.max(.3,1-hg/44)).toFixed(2)+')';g.beginPath();g.ellipse(x,y+1,(8+6*pr)*k,3*k,0,0,7);g.fill();
  if(op>.5){const c=sprite(C,'kn',p.t?4:12,()=>KNAE);g.drawImage(c,x-SX,y-SY,SW,SH)}else{const c=sprite(C,'D',p.t?4:12,()=>DYK),an=u*(fl?.35+1.13*Math.min(1,pr*1.5):1.48)*(1-op);g.save();g.translate(x,y-7-hg);g.rotate(an);g.drawImage(c,-SX,-SY+20,SW,SH);g.restore()}}
 else{const Q=stilling(p),a=Q[2]!=null?Q[2]:Math.atan2(p.dy,p.dx),dir=((Math.round(a/(Math.PI*2)*16)%16)+16)%16,up=(Q[3]||0)*KF;let ox=0,oy=0;
  // foden føres hen til bolden ved skud og aflevering
  if(p.kk>0){if(!p.kO&&p.bL&&S.mode=='play'){const r=8.2;p.kO=[p.bL[0]-x-Math.cos(a)*r,p.bL[1]-y-Math.sin(a)*r]}if(p.kO&&Math.hypot(p.kO[0],p.kO[1])<24){const w=p.kk/10;ox=p.kO[0]*w;oy=p.kO[1]*w}}else{p.kO=null;if(p.hold>1&&ball.owner===p){const w=Math.min(1,p.hold/7)*.8;ox=(ball.x-x-Math.cos(a)*8.2)*w;oy=(ball.y-y-Math.sin(a)*8.2)*w}}if(ball.owner===p)p.bL=[ball.x,ball.y];else if(!(p.kk>0))p.bL=null;
  const X=x+ox,Y=y+oy;g.fillStyle='rgba(0,0,0,.3)';g.beginPath();g.ellipse(X+1,Y,(p.slide>0?14:7.6)*(1-up*.02),(p.slide>0?4.4:3.5)*(1-up*.02),0,0,7);g.fill();g.drawImage(sprite(C,Q[0],dir,Q[1],p),X-SX,Y-SY-up,SW,SH)}
 if(p.gk){const a=S.cf-(p.svT||-99);if(a>=0&&a<9){const bx=x+p.svx,by=y+p.svy-(p.svz||0)*1.1-5,r=6+a*2,f=1-a/9;g.strokeStyle='rgba(255,255,255,'+f.toFixed(2)+')';g.lineWidth=1.6;g.beginPath();for(let i=0;i<8;i++){const an=i*Math.PI/4+.4;g.moveTo(bx+Math.cos(an)*r*.55,by+Math.sin(an)*r*.55);g.lineTo(bx+Math.cos(an)*r,by+Math.sin(an)*r)}g.stroke()}}
 if(me){g.fillStyle='#ffe600';const by=y-27*k-Math.abs(Math.sin(S.clock*40))*3;g.beginPath();g.moveTo(x-4,by);g.lineTo(x+4,by);g.lineTo(x,by+6);g.fill();
  if(p.hold>12){const pw=Math.max(.6,Math.min(1,.6+(p.hold-10)/20*.4));g.fillStyle='rgba(0,0,0,.75)';g.fillRect(x-24,y+9,48,10);g.fillStyle=pw<.5?'#2ee66b':pw<.85?'#ffd60a':'#ff3b30';g.fillRect(x-22,y+11,44*pw,6);g.strokeStyle='#fff';g.lineWidth=1.5;g.strokeRect(x-24,y+9,48,10)}}
 if(p.gk&&ball.owner===p){g.fillStyle='#000';g.fillRect(x-11,y+6,22,4);g.fillStyle='#4cc9f0';g.fillRect(x-10,y+7,20*Math.min(1,p.aiT/300),2)}}

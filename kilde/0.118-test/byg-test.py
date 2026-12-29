# Prøveversion: ny bold- og skudfølelse oven på 0.117. python3 byg-test.py ind.html ud.html
import sys
h=open(sys.argv[1]).read()
def one(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:120]);h=h.replace(a,b)
one('Sensible 0.117','Sensible 0.118 test 3',2)
# --- fælles ---
one("function kick(p,dx,dy,sp,vz){","""// NYT=1: ny følelse, 0: som i 0.117
let NYT=1,NYB=0;
const gaus=()=>(Math.random()+Math.random()+Math.random()-1.5)*2;
// pres 0..1 fra nærmeste modstander, og ubalance 0..1 når man løber en anden vej end man sparker
function pres9(p){let d=1e9;for(const o of P)if(o.t!=p.t&&!o.gk)d=Math.min(d,Math.hypot(o.x-p.x,o.y-p.y));return clamp((44-d)/26,0,1)}
function bal9(p,dx,dy){const v=Math.hypot(p.vx,p.vy);if(v<.3)return 0;return Math.min(1,v/3)*(1-(p.vx*dx+p.vy*dy)/v)/2}
const drej9=(x,y,a)=>[x*Math.cos(a)-y*Math.sin(a),x*Math.sin(a)+y*Math.cos(a)];
// afleveringens vægt: bolden skal nå frem med va i fart på det græs, der er
let VA9=5.7,LD9=.6,TL9=1;const grs9=()=>.085*(WX==1?.8:WX==2?1.3:1),vaeg9=d=>Math.min(10.4,Math.sqrt((VA9+d*.0022)**2+2*grs9()*Math.max(0,d-12.5)));
const tid9=(d,v)=>{const a=grs9(),q=v*v-2*a*Math.max(0,d-12.5);return q<=0?v/a:(v-Math.sqrt(q))/a};
// mødepunkt: hvor er modtageren, når bolden kommer
function moed9(p,q){let x=q.x,y=q.y,t=0,v=0;for(let i=0;i<6;i++){const d=Math.hypot(x-p.x,y-p.y);v=vaeg9(d);t=Math.min(52,tid9(d,v));x=clamp(q.x+q.vx*t*LD9,16,W-16);y=clamp(q.y+q.vy*t*LD9,T+12,B-12)}return{x,y,t,v}}
// hvor tæt på boldens linje står den nærmeste modstander (kun dem, der kan nå den)
function fri9(p,x,y){const rx=x-p.x,ry=y-p.y,d=Math.hypot(rx,ry)||1,ux=rx/d,uy=ry/d;let mi=99,mt=0;for(const o of P){if(o.t==p.t||o.gk)continue;const px=o.x-p.x,py=o.y-p.y,t=px*ux+py*uy;if(t<16||t>d-14)continue;const s=Math.abs(px*uy-py*ux);if(s<mi){mi=s;mt=t/d}}return[mi,mt]}
// sjældent, lavt løft: kun når en mand spærrer midt på linjen, og der ikke er plads til siden for ham
const LG9=15.5,LD8=130;
function loeft9(p,q,m){const dx=m.x-p.x,dy=m.y-p.y,d=Math.hypot(dx,dy),tt=clamp(d/6,27,38);NYB=1;kick(p,dx,dy,d/tt+.013*tt,.06*tt);NYB=0;ball.hard=false;ball.isPass=1;ball.chip=1;ball.tgt=q;ball.tgtT=140}
function nyPass(p,q){const d=dist(p,q);const m=moed9(p,q);
 const f=fri9(p,m.x,m.y);if(f[0]<15){const L=Math.hypot(m.x-p.x,m.y-p.y)||1,nx=-(m.y-p.y)/L,ny=(m.x-p.x)/L;let bs=f[0]-4,bd=null;for(const s of[8,-8,16,-16,24,-24,32,-32]){if(Math.abs(s)>L*.16+4)continue;const x=clamp(m.x+nx*s,16,W-16),y=clamp(m.y+ny*s,T+12,B-12),k=Math.min(16,fri9(p,x,y)[0])-Math.abs(s)*.16;if(k>bs){bs=k;bd=[x,y]}}if(bd){m.x=bd[0];m.y=bd[1]}const h9=fri9(p,m.x,m.y);if(h9[0]<LG9&&d>LD8&&h9[1]>.22&&h9[1]<.8&&Math.abs(p.y-(p.t?T:B))>270){loeft9(p,q,m);return}}
 const hum=p===ctl||p===ctl2;let dx=m.x-p.x,dy=m.y-p.y;const l=Math.hypot(dx,dy)||1,pr=pres9(p),ba=bal9(p,dx/l,dy/l);
 let s=(.3+1.9*pr+1.4*ba)*pe(p);if(p.t&&!TWO)s+=(.4+.7*pr)*pe(p);const e=clamp(gaus()*s,-13,13)*Math.PI/180;[dx,dy]=drej9(dx,dy,e);const v=m.v*(1+gaus()*(.008+.03*pr*pe(p)));
 NYB=1;kick(p,dx,dy,v,0);NYB=0;ball.hard=false;ball.isPass=1;ball.tgt=q;ball.tgtT=140;ball.ptg=q;ball.mp={x:m.x,y:m.y,end:S.cf+m.t,sid:ball.sid}}
// modtageren løber videre til mødepunktet i stedet for at vende om mod bolden
function til9(p){const m=ball.mp;if(!NYT||!TL9||!m||m.sid!=ball.sid||ball.owner||!ball.isPass)return null;const r=m.end-S.cf;if(r<3||dist(p,ball)<46)return null;for(const o of P)if(o.t!=p.t&&!o.gk&&Math.hypot(o.x-m.x,o.y-m.y)<62&&r<26)return null;const dx=m.x-p.x,dy=m.y-p.y,d=Math.hypot(dx,dy);if(d<5)return[0,0];const k=clamp(d/r/(SP*.95),.25,1);return[dx/d*k,dy/d*k]}
// skud: pw 0..1 er hvor længe knappen har været holdt
function nySigt(c,dx,dy){const gy=c.t?B:T,vy=gy-c.y,vx=W/2-c.x,dg=Math.hypot(vx,vy),m=Math.hypot(dx,dy)||1;dx/=m;dy/=m;const hw=(GX1-GX0)/2,side=Math.abs(dy)<.01,back=!side&&dy*vy<0,box=Math.abs(vy)<PD+70&&Math.abs(c.x-W/2)<PH+90;if(dg<30||((back||side)&&!box))return[dx,dy];
 let tx;if(side||back)tx=W/2+(Math.abs(dx)>.3?Math.sign(dx):0)*(hw-15);else{tx=c.x+dx*vy/dy;const an=Math.acos(clamp((dx*vx+dy*vy)/dg,-1,1)),h2=Math.atan2(hw,Math.abs(vy));if(an>h2+1.1)return[dx,dy];tx=clamp(tx,W/2-hw+15,W/2+hw-15)}
 const ex=tx-c.x,l=Math.hypot(ex,vy)||1;return[ex/l,vy/l]}
function hoej9(d,sp,idx){const z=Math.max(8,idx)*.3025,q=Math.max(0,sp*sp-.04*d),n=clamp((sp-Math.sqrt(q))/.02,4,75);return Math.min(4.4,(z-.1+.06*n*(n-1))/n)}
function nyShot(c,pw,o){o=o||{};const a=[...(o.a||nySigt(c,c.dx,c.dy))],gy=c.t?B:T,dg=Math.hypot(W/2-c.x,gy-c.y),pr=pres9(c),ba=bal9(c,a[0],a[1]),sk=clamp((8-(c.shk!=null?c.shk:4))/8,0,1),hi=clamp((pw-.72)/.28,0,1),ek=o.ek||0;
 {const l=Math.abs((gy-c.y)/(Math.abs(a[1])>.15?a[1]:9)),u=gaus()*(8+9*sk+8*pr+8*ba+11*pw*pw+4*ek);a[0]+=u/Math.max(60,l);const m=Math.hypot(a[0],a[1]);a[0]/=m;a[1]/=m}
 const s=.4+1.2*sk+1*pr+1*ba+.8*pw*pw+ek*.5,e=clamp(gaus()*s,-14,14)*Math.PI/180,b=drej9(a[0],a[1],e),kF=clamp((dg-600)/200,0,1),sp=Math.min(13.5,(8.3+3.3*pw)*shB(c)*(1-.3*kF)*(o.f||1)),dl=Math.abs(b[1])>.15?Math.min(700,Math.abs(gy-c.y)/Math.abs(b[1])):dg;
 let ix=(o.mn||0)+12+50*pw+gaus()*(5+8*sk+7*pr+7*ba+13*pw*pw+ek*3)+hi*36;NYB=1;kick(c,b[0],b[1],sp,hoej9(Math.max(20,dl-12.5),sp,Math.max(6,ix)));NYB=0;ball.hard=true;ball.far=kF;ball.lad=o.a?0:pw;c.hold=0}
const kraft9=c=>clamp((c.hold-4)/17,0,1);
function kick(p,dx,dy,sp,vz){""")
one("if(PHYS){const dg=Math.min(Math.abs(dx),Math.abs(dy))*2;sp*=.9+.1*(1-Math.min(1,dg));","const ny9=NYT&&!p.gk&&(NYB||p===ctl||p===ctl2);if(PHYS){const dg=Math.min(Math.abs(dx),Math.abs(dy))*2;if(!ny9)sp*=.9+.1*(1-Math.min(1,dg));")
one("ball.vx=dx*sp+p.vx*.4;ball.vy=dy*sp+p.vy*.4;","{const iv9=ny9?.05:.4;ball.vx=dx*sp+p.vx*iv9;ball.vy=dy*sp+p.vy*iv9}")
one("p.react=Math.random()<.9*Math.pow(q,.6)*(b.ftp?.85:1);","const la=NYT&&b.lad||0;p.react=Math.random()<Math.min(.94,.9*Math.pow(q,.6)*(b.ftp?.85:1)+.14*la);")
one("p.seen=S.cf+Math.round(12*sideA(p))+(b.ftp?3:0)}","p.seen=S.cf+Math.round(12*sideA(p))+(b.ftp?3:0)-Math.round(3*la)}")
one("ball.ftp=0;ball.chip=0;","ball.ftp=0;ball.lad=0;ball.chip=0;")
# --- afleveringer ---
one(" const{q,a,d}=best;if(chipPass(p,q,d))return;"," const{q,a,d}=best;if(NYT){nyPass(p,q);return}if(chipPass(p,q,d))return;")
one("function passKick(p,q){const d=dist(p,q);","function passKick(p,q){if(NYT){nyPass(p,q);return}const d=dist(p,q);")
one("if(b.isPass&&b.ptg){const q=b.ptg,ev","if(!NYT&&b.isPass&&b.ptg){const q=b.ptg,ev")
one("if(p===ball.tgt&&!o){go(p,","if(p===ball.tgt&&!o){const n9=til9(p);if(n9){p.ix=n9[0];p.iy=n9[1];p.sp=1;const l=dist(p,ball)||1;if(!n9[0]&&!n9[1]){p.dx=(ball.x-p.x)/l;p.dy=(ball.y-p.y)/l}else{p.dx=n9[0];p.dy=n9[1]}continue}go(p,")
one("c.ix=bx/bl*k;c.iy=by/bl*k}","c.ix=bx/bl*k;c.iy=by/bl*k;const n9=til9(c);if(n9){c.ix=n9[0];c.iy=n9[1]}}")
# forbi modtageren falder farten jævnt lidt hurtigere, uden den gamle hårde bremse
one("if(!NYT&&b.isPass&&b.ptg){","if(NYT&&b.isPass&&b.mp&&b.mp.sid==b.sid&&S.cf>b.mp.end+3){const v=Math.hypot(b.vx,b.vy),f=v>0?Math.max(0,v-.11)/v:1;b.vx*=f;b.vy*=f}if(!NYT&&b.isPass&&b.ptg){")
# --- skud ---
one("if(GP&&o===c&&!c.gk&&c.hold>=6){gpShot(c);return}","if(GP&&o===c&&!c.gk&&c.hold>=(NYT?26:6)){gpShot(c);return}")
one("function gpShot(c){const hi=c.pbT>0,","function gpShot(c){if(NYT&&!(c.pbT>0)){nyShot(c,kraft9(c));return}const hi=c.pbT>0,")
one(" {const as=ftAssist(c,dx,dy,.1*lat+(perf?.08:0));if(as){"," if(NYT){const gy=c.t?B:T,near=dgF<480&&Math.abs(gy-c.y)>20;let a=nySigt(c,dx,dy);if(near&&!I.ax){const gk=P.find(o=>o.gk&&o.t!=c.t),x9=W/2+((gk?gk.x:W/2)<W/2?1:-1)*((GX1-GX0)/2-20),l=Math.hypot(x9-c.x,gy-c.y)||1,fw=((c.dx||0)*(W/2-c.x)+(c.dy||0)*(gy-c.y))/dgF;if(fw>-.1)a=[(x9-c.x)/l,(gy-c.y)/l]}\n  nyShot(c,clamp((pw-.55)/.45,.12,1),{a,ek:perf?0:1.1+.18*Math.max(0,is-5),mn:air?16:0,f:ib*(perf?1.08:1)});fp();I.fb=0;return}\n {const as=ftAssist(c,dx,dy,.1*lat+(perf?.08:0));if(as){")
# den kraftmåler, der allerede findes, viser nu den rigtige kraft: rød = risiko for at gå over
one("if(p.hold>12){const pw=Math.max(.6,Math.min(1,.6+(p.hold-10)/20*.4));","if(p.hold>(NYT?3:12)&&!(NYT&&S.fk&&S.fk.p===p)){const ny=NYT,kr=ny?Math.max(.05,kraft9(p)):0,pw=ny?(kr<.45?kr:kr<.72?Math.max(.5,kr):Math.max(.86,kr)):Math.max(.6,Math.min(1,.6+(p.hold-10)/20*.4));")
one("g.fillRect(x-22,y+11,44*pw,6)","g.fillRect(x-22,y+11,44*(ny?kr:pw),6)")
one("if(ctl&&ctl.hold>12){","if(ctl&&ctl.hold>(NYT?3:12)){");one("6.28*Math.min(1,(ctl.hold-10)/22)","6.28*(NYT?kraft9(ctl):Math.min(1,(ctl.hold-10)/22))")
# knap til at skifte mellem ny og gammel
h=h.replace("closest('#menu,#pz,#pb')","closest('#menu,#pz,#pb,#nyb')").replace("closest('#pb,#menu,#pz')","closest('#pb,#menu,#pz,#nyb')")
one("const pbn=document.createElement('button');","const nyb=document.createElement('button');nyb.id='nyb';nyb.type='button';const nyv=()=>{nyb.textContent=NYT?'NY':'GAMMEL';nyb.style.background=NYT?'rgba(20,130,60,.85)':'rgba(120,60,20,.85)'};nyv();nyb.onclick=()=>{NYT=NYT?0:1;nyv();nyb.blur()};(document.body||{appendChild(){}}).appendChild(nyb);\nconst pbn=document.createElement('button');")
one("pbn.style.display=(inMatch()&&!PAUSED)?'block':'none';","pbn.style.display=nyb.style.display=(inMatch()&&!PAUSED)?'block':'none';")
one("#pb{position:fixed;","#nyb{position:fixed;left:max(8px,env(safe-area-inset-left,0px));top:calc(108px + env(safe-area-inset-top,0px));min-width:42px;height:42px;padding:0 6px;z-index:20;border:2px solid #fff;color:#fff;font:700 10px 'Courier New',monospace;border-radius:6px;display:none;cursor:pointer;touch-action:manipulation}#pb{position:fixed;")
open(sys.argv[2],'w').write(h)

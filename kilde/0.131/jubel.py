# ---- 0.131: fem jubelscener for hele holdet
i=h.index('function celebrate(){');j=h.index('function walkOff(){')
h=h[:i]+r"""// Jubelscener: 0 knæglid, 1 menneskebunke, 2 flyvere på række, 3 robåden, 4 kastet i luften.
// Alle fem kommer, før en af dem gentages
let JP9=[],JF9=null;const JL9=[205,225,225,250,255];
function jubNy(){const s=S.scr,sc=1-S.kt;if(!JP9.length){JP9=[0,1,2,3,4].sort(()=>Math.random()-.5);if(JP9[0]===S.js9)JP9.push(JP9.shift())}
 S.js9=JF9!=null?JF9:JP9.shift();S.t=JL9[S.js9];S.jn9=S.cel0;S.jt9=[];S.jk9=0;
 const J=S.js9,c=S.celT||[W-46,sc?B-70:T+70];let dx=c[0]-s.x,dy=c[1]-s.y;const d=Math.hypot(dx,dy)||1,l=Math.min(d,J==0?230:J==2?60:150);let tx=s.x+dx/d*l,ty=s.y+dy/d*l;
 if(J!=0){const m=J==3?95:60;tx=clamp(tx,m,W-m);ty=clamp(ty,T+75,B-75);if(Math.abs(tx-W/2)<150&&(ty<T+95||ty>B-95))ty=sc?B-115:T+115}
 S.ja9=[tx,ty];S.jv9=Math.atan2(ty-s.y,tx-s.x);
 const L=P.filter(p=>p.t==sc&&!p.gk&&p!==s).sort((a,b)=>Math.hypot(a.x-tx,a.y-ty)-Math.hypot(b.x-tx,b.y-ty)).slice(0,[5,5,5,5,6][J]);
 [s,...L].forEach((p,i)=>{p.jl=S.cel0;p.jr=i;p.jn=0;p.slide=p.stun=0;p.jx0=p.x;p.jy0=p.y});S.jm9=L}
const jSt=p=>{p.ix=p.iy=p.vx=p.vy=0};
function jGa(p,x,y,s,r){const d=Math.hypot(x-p.x,y-p.y);if(d>(r||6)){go(p,x,y,s);if(d<22)p.sp=Math.max(p.sp,.5);return false}jSt(p);if(!p.jn)p.jn=S.cf;return true}
function celebrate(){const s=S.scr;if(!s||S.cf-(S.cel0||0)<14)return;if(S.jn9!==S.cel0)jubNy();const J=S.js9,M=S.jm9,[tx,ty]=S.ja9,a=S.cf-S.cel0-14,fast=p=>clamp(Math.hypot(p.x-tx,p.y-ty)/130,1.15,1.75);
 if(J==0){ // knæglid mod hjørnet; to følger efter på knæ
  const sl=(p,ux,uy)=>{const n=S.cf-p.jn;jSt(p);if(n<44){const v=4.6*(1-n/44);p.x=clamp(p.x+ux*v,14,W-14);p.y=clamp(p.y+uy*v,T+12,B-12)}};
  const g=S.jv9,ux=Math.cos(g),uy=Math.sin(g),nx=-uy,ny=ux;
  if(s.jn)sl(s,ux,uy);else jGa(s,tx-ux*100,ty-uy*100,1.25,10);
  M.forEach((p,i)=>{const k=i%2?1:-1,o=i<2?26:16+i*12,f=i<2?34:-4-i*7;if(i<2){if(p.jn)sl(p,ux,uy);else jGa(p,s.x+nx*k*o-ux*(s.jn?78:40),s.y+ny*k*o-uy*(s.jn?78:40),fast(p),14)}else jGa(p,s.x-ux*26+nx*k*o*.6,s.y-uy*20+ny*k*o*.6,fast(p))})}
 else if(J==1){ // målscoreren smider sig, og holdet hopper oven i
  if(!s.jn)jGa(s,tx,ty,1.25);else jSt(s);
  M.forEach((p,i)=>{if(p.jn){jSt(p);const u=clamp((S.cf-p.jn)/16,0,1),ox=[-7,8,-2,11,-11][i],oy=[1,2,3,4,5][i];p.x=p.jx0+(s.x+ox-p.jx0)*u;p.y=p.jy0+(s.y+oy-p.jy0)*u;return}
   const w=i*2.5+.6,d=dist(p,s),kl=s.jn&&S.cf-s.jn>16+i*13;go(p,s.x+Math.cos(w)*30,s.y+Math.sin(w)*22,fast(p));if(kl&&d<46){p.jn=S.cf;p.jx0=p.x;p.jy0=p.y;jSt(p)}})}
 else if(J==2){ // flyvere: målscoreren svinger af sted, resten følger hans spor
  let g=S.jv9+Math.sin(a*.045)*1.15;const X=s.x+Math.cos(g)*60,Y=s.y+Math.sin(g)*60;if(X<60||X>W-60||Y<T+60||Y>B-60||Math.abs(X-W/2)<140&&(Y<T+80||Y>B-80)){const c=Math.atan2((T+B)/2-s.y,W/2-s.x);let q=c-S.jv9;q=Math.atan2(Math.sin(q),Math.cos(q));S.jv9+=clamp(q,-.09,.09);g=S.jv9}
  go(s,s.x+Math.cos(g)*60,s.y+Math.sin(g)*60,.92);S.jt9.push([s.x,s.y]);
  M.forEach((p,i)=>{const q=S.jt9[Math.max(0,S.jt9.length-1-(i+1)*9)],d=Math.hypot(q[0]-p.x,q[1]-p.y);if(d>3)go(p,q[0],q[1],clamp(.92+(d-8)/90,.7,1.75));if(d<20)p.jn=p.jn||S.cf})}
 else if(J==3){ // robåden: holdet sætter sig på række og ror, målscoreren giver takten
  const k=tx<W/2?1:-1;S.jk9=k;if(jGa(s,tx+k*52,ty,1.25))s.jn=s.jn||S.cf;
  const fri=[0,1,2,3,4],V=M.slice().sort((p,q)=>k*(q.x-p.x));V.forEach((p,i)=>jGa(p,tx+k*(28-i*19),ty,fast(p)));S.jo9=M.filter(p=>p.jn).length}
 else{ // holdet løfter målscoreren og kaster ham op
  if(!s.jn)jGa(s,tx,ty,1.25);else jSt(s);
  M.forEach((p,i)=>{const w=Math.PI/6+i*Math.PI/3;jGa(p,tx+Math.cos(w)*23,ty+Math.sin(w)*13+1,fast(p))});
  if(!S.jk9&&s.jn&&M.filter(p=>p.jn).length>=4)S.jk9=S.cf}}
"""+h[j:]
one("if(S.cf-(S.cel0||0)>30){const sc0=1-S.kt;for(const p of P){if(p===S.scr||(S.scr&&p.t==sc0&&!p.gk&&dist(p,S.scr)<=700))continue;","if(S.cf-(S.cel0||0)>30){for(const p of P){if(p===S.scr||p.jl===S.cel0)continue;")
one("(RESP&&S.t<110&&(inp.press||inp.passP))","(RESP&&S.cf-(S.cel0||0)>45&&(inp.press||inp.passP))")
one("const a=P[i],b=P[j],d=dist(a,b);if(d<12.5&&d>.01){","const a=P[i],b=P[j],d=dist(a,b);if(d<12.5&&d>.01&&!(S.mode=='goal'&&(a.jl===S.cel0||b.jl===S.cel0))){")
# positurer til scenerne: [navn, positur, retning, løft, -, drejning]
one("function stilling(p){",r"""const SIDB=c=>({L:{h:88-26*c,k:10+78*c,a:0,ab:7},R:{h:88-26*c,k:10+78*c,a:0,ab:7},aL:{s:78-8*c,e:62-56*c,ab:9},aR:{s:78-8*c,e:62-56*c,ab:9},ln:-22+46*c,tw:0,sd:0,H:2.4}),
LIG=t=>({L:{h:10+14*t,k:22,a:-20,ab:9},R:{h:-10-12*t,k:34,a:-30,ab:9},aL:{s:150,e:14,ab:34+10*t},aR:{s:150,e:14,ab:34-10*t},ln:0,tw:0,sd:0,H:10.4}),
KASTO=t=>{const w=runPose(0,0);w.H=null;const k=14*t;w.L={h:10+k,k:20+2*k,a:0,ab:7};w.R={h:10+k,k:20+2*k,a:0,ab:7};w.aL={s:150-34*t,e:8+34*t,ab:12};w.aR={s:150-34*t,e:8+34*t,ab:12};w.ln=3;return w};
function jub9(p){const J=S.js9,r=p.jr,cf=S.cf,n=p.jn?cf-p.jn:-1,am=Math.hypot(p.vx,p.vy)>.5,N=v=>((v%1)+1)%1,rf=()=>Math.floor(N(p.ph/6.2832)*14),s=S.scr,mod=Math.atan2(s.y-p.y,s.x-p.x),hop=()=>{const f=Math.floor(N(cf/52+r*.23)*14),b=r%2;return['j'+(b?6:2)+f,()=>{const w=jubel(2,f/14);if(b)w.aL={...w.aR};return w},p===s?Math.PI/2:mod]},lob=()=>{const f=rf();return['J'+(r%3)+f,()=>{const w=runPose(f/14,.95);if(r%3!=1)w.aR={s:150,e:18,ab:18};if(r%3)w.aL={s:r%3==1?70:150,e:18,ab:r%3==1?60:18};return w}]};
 if(J==0){if(p.jn&&r<3){const f=Math.floor(N(cf/60+r*.3)*14);return['j0'+f,()=>jubel(0,f/14),S.jv9]}return am?lob():hop()}
 if(J==1){if(p.jn){const u=clamp(n/16,0,1),sd=r%2?-1:1,f=Math.floor(N(cf/34+r*.31)*6),y=r?r*4:0;return['lg'+f,()=>LIG(Math.sin(f/6*6.283)),r%3==1?-Math.PI/2:Math.PI/2,(r?y:0)*u+Math.sin(Math.PI*u)*(r?11:4),0,sd*(1.5+(r%3)*.12)*u]}return am?lob():hop()}
 if(J==2){const f=rf();return am?['j1'+f,()=>jubel(1,f/14)]:hop()}
 if(J==3){const k=S.jk9,ro=N(cf/46),c=(1-Math.cos(ro*6.283))/2;if(r&&p.jn){const f=Math.round(c*9);return['ro'+f,()=>SIDB(f/9),k>0?0:Math.PI]}if(!r&&p.jn){const f=Math.round(c*6);return['rt'+f,()=>{const w=runPose(0,0);w.H=null;w.aL={s:60+80*f/6,e:12,ab:20};w.aR={s:60+80*f/6,e:12,ab:20};w.ln=6-8*f/6;return w},k>0?Math.PI:0]}return am?lob():hop()}
 const q=S.jk9?(cf-S.jk9)/40:-1,u=N(q),op=q<0?0:u<.24?0:Math.sin((u-.24)/.76*Math.PI);if(!r){if(q<0)return am?lob():hop();const f=Math.floor(N(cf/30)*6),i=Math.min(1,q*4);return['lg'+f,()=>LIG(Math.sin(f/6*6.283)),Math.PI/2,i*(8+op*24),0,(1.57+Math.sin(cf*.05)*.16)*i]}
 if(p.jn){const f=q<0?2:u<.24?Math.round(Math.sin(u/.24*Math.PI)*5):0;return['kx'+f,()=>KASTO(f/5),mod]}return am?lob():hop()}
function stilling(p){if(S.mode=='goal'&&p.jl===S.cel0&&S.jn9===S.cel0&&S.cf-S.cel0>15&&!(p.kk>0))return jub9(p);""")
one("if(fl||Math.abs(hx9)>.012||hy9<.995){","if(Q[5]){g.save();g.translate(X,Y-7-up);g.rotate(Q[5]);g.drawImage(sp,-SX,-SY+22,SW,SH);g.restore()}else if(fl||Math.abs(hx9)>.012||hy9<.995){")
one("so=SOL()&&!(p.slide>0)&&solsk(","so=SOL()&&!(p.slide>0)&&!Q[5]&&solsk(")
# teksten giver plads til jublen
one("if(S.mode=='goal'){txt('MÅÅÅL!',VW/2,300,52,'#ffe600');","if(S.mode=='goal'){const u9=clamp((S.cf-(S.cel0||0)-62)/26,0,1);g.save();g.translate(VW/2*(1-(1-.5*u9)),100*u9-58*u9*u9);g.scale(1-.5*u9,1-.5*u9);txt('MÅÅÅL!',VW/2,300,52,'#ffe600');")
one("txt((lg.fn||lg.nm)+' '+lg.min+\"'\",VW/2,376,17,'#fff')}","txt((lg.fn||lg.nm)+' '+lg.min+\"'\",VW/2,376,17,'#fff');g.restore()}")
one("(p.slide>0?15.4:8.4)*(1-up*.02),(p.slide>0?4.8:3.9)*(1-up*.02)","(p.slide>0?15.4:Q[5]?13:8.4)*Math.max(.4,1-up*.013),(p.slide>0?4.8:3.9)*Math.max(.4,1-up*.013)")
# kameraet går tættere på under jublen
one("if(FX==null)return ZM0;const s=v=>","if(FX==null)return ZM0;if(S.mode=='goal'&&S.jn9===S.cel0&&ZT&&S.cf-S.cel0>24){const z=ZM0*(S.js9==2?1.18:1.5);ZT+=clamp((z-ZT)*.05,-.012,.012);return ZT}const s=v=>")
one("function nameTags(){if(S.intro>0||","function nameTags(){if(S.mode=='goal'&&S.cf-(S.cel0||0)>30)return;if(S.intro>0||")
one("const me=p===ctl||p===ctl2,x=p.x,y=p.y,C=look(p),k=1.6","const me=(p===ctl||p===ctl2)&&!(S.mode=='goal'&&S.cf-(S.cel0||0)>30),x=p.x,y=p.y,C=look(p),k=1.6")

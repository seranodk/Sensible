# ---- 0.132: fem almindelige måder at juble på, 2,5 sekund
i=h.index('function celebrate(){');j=h.index('function walkOff(){')
h=h[:i]+r"""// Jubel: 0 knæglid, 1 løb med armene ude, 2 hop med knytnæven, 3 hånd til øret, 4 peger mod himlen.
// Alle fem kommer, før en af dem gentages. De nærmeste medspillere løber hen til målscoreren
let JP9=[],JF9=null;
function jubNy(){const s=S.scr,sc=1-S.kt;if(!JP9.length){JP9=[0,1,2,3,4].sort(()=>Math.random()-.5);if(JP9[0]===S.js9)JP9.push(JP9.shift())}
 S.js9=JF9!=null?JF9:JP9.shift();S.jn9=S.cel0;const c=S.celT||[W-46,sc?B-70:T+70],dx=c[0]-s.x,dy=c[1]-s.y,d=Math.hypot(dx,dy)||1,l=Math.min(d,[190,260,90,120,80][S.js9]);S.ja9=[s.x+dx/d*l,s.y+dy/d*l];S.jv9=Math.atan2(dy,dx);
 const L=P.filter(p=>p.t==sc&&!p.gk&&p!==s).sort((a,b)=>Math.hypot(a.x-S.ja9[0],a.y-S.ja9[1])-Math.hypot(b.x-S.ja9[0],b.y-S.ja9[1])).slice(0,4);
 [s,...L].forEach((p,i)=>{p.jl=S.cel0;p.jr=i;p.jn=0;p.slide=p.stun=0});S.jm9=L}
const jSt=p=>{p.ix=p.iy=p.vx=p.vy=0};
function jGa(p,x,y,s,r){const d=Math.hypot(x-p.x,y-p.y);if(d>(r||6)&&!(p.jn&&d<16)){go(p,x,y,s);if(d<22)p.sp=Math.max(p.sp,.5);return false}jSt(p);if(!p.jn)p.jn=S.cf;return true}
function celebrate(){const s=S.scr;if(!s||S.cf-(S.cel0||0)<14)return;if(S.jn9!==S.cel0)jubNy();const J=S.js9,[tx,ty]=S.ja9,ux=Math.cos(S.jv9),uy=Math.sin(S.jv9);
 if(J==0){if(s.jn){const n=S.cf-s.jn;jSt(s);if(n<44){const v=4.6*(1-n/44);s.x=clamp(s.x+ux*v,14,W-14);s.y=clamp(s.y+uy*v,T+12,B-12)}}else jGa(s,tx-ux*100,ty-uy*100,1.2,10)}
 else if(s.jn)jSt(s);else jGa(s,tx,ty,J==1?1.05:1.2);
 const K=J==0?[[-34,-14],[36,-10],[-30,16],[33,20]]:[[-27,2],[28,4],[-20,21],[23,23]];S.jm9.forEach((p,i)=>jGa(p,s.x+K[i][0]-(s.jn?0:ux*18),s.y+K[i][1]-(s.jn?0:uy*18),clamp(dist(p,s)/130,1.05,1.3)))}
"""+h[j:]
one("if(S.cf-(S.cel0||0)>30){const sc0=1-S.kt;for(const p of P){if(p===S.scr||(S.scr&&p.t==sc0&&!p.gk&&dist(p,S.scr)<=700))continue;","if(S.cf-(S.cel0||0)>30){for(const p of P){if(p===S.scr||p.jl===S.cel0)continue;")
one("function stilling(p){",r"""function jub9(p){const J=S.js9,r=p.jr,cf=S.cf,am=Math.hypot(p.vx,p.vy)>.5,N=v=>((v%1)+1)%1,rf=()=>Math.floor(N(p.ph/6.2832)*14),s=S.scr,f=Math.floor(N(cf/56+r*.23)*14);
 if(!r){if(J==0&&p.jn)return['j0'+f,()=>jubel(0,f/14),S.jv9];if(am){const q=rf();return J==1?['j1'+q,()=>jubel(1,q/14)]:['J0'+q,()=>{const w=runPose(q/14,.95);w.aR={s:150,e:18,ab:18};return w}]}const j=J==1?4:J;return['j'+j+f,()=>jubel(j,f/14),J==3?S.jv9:Math.PI/2]}
 if(am){const q=rf();return r%2?['J2'+q,()=>{const w=runPose(q/14,.95);w.aR={s:150,e:18,ab:18};w.aL={s:150,e:18,ab:18};return w}]:['r1'+q,()=>runPose(q/14,1)]}
 const j=[0,5,2,4,5][r];return['j'+j+f,()=>jubel(j,f/14),Math.atan2(s.y-p.y,s.x-p.x)]}
function stilling(p){if(S.mode=='goal'&&p.jl===S.cel0&&S.jn9===S.cel0&&S.cf-S.cel0>15&&!(p.kk>0))return jub9(p);""")
# kun målscorerens navn, øverst og småt
one("if(S.mode=='goal'){txt('MÅÅÅL!',VW/2,300,52,'#ffe600');txt(S.msg,VW/2,340,20);","if(S.mode=='goal'){")
one("txt((lg.fn||lg.nm)+' '+lg.min+\"'\",VW/2,376,17,'#fff')}","txt((lg.fn||lg.nm)+' '+lg.min+\"'\",VW/2,118,16,'#fff')}")
one("if(FX==null)return ZM0;const s=v=>","if(FX==null)return ZM0;if(S.mode=='goal'&&S.jn9===S.cel0&&ZT&&S.cf-S.cel0>24){ZT+=clamp((ZM0*1.28-ZT)*.05,-.01,.01);return ZT}const s=v=>")
one("function nameTags(){if(S.intro>0||","function nameTags(){if(S.mode=='goal'&&S.cf-(S.cel0||0)>30)return;if(S.intro>0||")
one("const me=p===ctl||p===ctl2,x=p.x,y=p.y,C=look(p),k=1.6","const me=(p===ctl||p===ctl2)&&!(S.mode=='goal'&&S.cf-(S.cel0||0)>30),x=p.x,y=p.y,C=look(p),k=1.6")

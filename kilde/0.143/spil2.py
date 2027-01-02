# ---- 0.136: frispark, målmand, hjørnespark og statistik
one("function foul(q,o){","""// computerens forsvarere glidetackler, mest når de er bagud i løbet. I eget felt er de forsigtige
function pcTackl(p,o){if(p.t!=1||TWO||!o||o.t!=0||o.gk||p.slide>0||p.stun>0||p.cool>0||S.freeze>0||S.fk||S.cor||o.th||o.prot>0)return false;const dx=o.x+o.vx*6-p.x,dy=o.y+o.vy*6-p.y,d=Math.hypot(dx,dy),rd=dist(p,o);if(rd<19||rd>46||S.cf-(S.pcT||-999)<170)return false;
 const felt=Math.abs(o.x-W/2)<PH&&o.y-T<PD,dg=Math.hypot(W/2-o.x,o.y-T);if(Math.random()>(felt?.011:dg<430?.055:.022)*[.7,1,1.15][DIFF])return false;S.pcT=S.cf;p.slide=14;p.sdx=dx/(d||1);p.sdy=dy/(d||1);p.ix=p.iy=0;return true}
function foul(q,o){st9('fs',o.t);""")
one("if(S.cf-(S.foulT||-9999)>600&&Math.random()<(((q.sdx||0)*o.dx+(q.sdy||0)*o.dy)>.3?.5:.25)){foul(q,o);return}","if(S.cf-(S.foulT||-9999)>600&&Math.random()<(((q.sdx||0)*o.dx+(q.sdy||0)*o.dy)>.3?.6:.38)){foul(q,o);return}")
one("dq<(sl?26:14)&&Math.random()<(sl?.3:","dq<(sl?26:14)&&Math.random()<(sl?(q.t&&!TWO?.1:.3):")
# skub og hiv i trøjen: en lille del af de stående tacklinger
one("{o.cool=35;if(sl)o.stun=25;setOwner(q);break}","{if(!sl&&!TWO&&S.cf-(S.foulT||-9999)>600&&!(Math.abs(o.x-W/2)<PH&&Math.abs(o.y-(o.t?B:T))<PD)&&Math.random()<(Math.hypot(W/2-o.x,(o.t?B:T)-o.y)<430?(o.t?.05:.2):.02)){foul(q,o);return}o.cool=35;if(sl)o.stun=25;setOwner(q);break}")
one("if(p===ch||p===ch0){const wo=","if((p===ch||p===ch2)&&pcTackl(p,o))continue;if(p===ch||p===ch0){const wo=")
# computerens målmand
one("DQ=[.1,.38,.68]","DQ=[.26,.8,.95]")
# flere redninger og blokeringer går over baglinjen
one("if(Math.random()<.3){const vyy=","if(Math.random()<.58){const vyy=")
one("b.last=p.t;p.cool=24;b.guard=0;{const a=.25","b.last=p.t;p.cool=24;b.guard=0;if(Math.random()<.5){const tf=Math.max(3,Math.abs(gy-b.y)/4.2);b.vy=-inw*4.2;b.vx=((side>0?GX1+30:GX0-30)-b.x)/tf;b.vz=2.2;b.sp=0;b.kt=0;b.air=false;return}{const a=.25")
one("if(sp>7&&best.t!=b.last&&!best.gk&&Math.random()<.4){","if(sp>7&&best.t!=b.last&&!best.gk&&!b.isPass&&Math.abs(best.y-(best.t?T:B))<230&&(b.vy<0)==(best.t==1)&&Math.random()<.5){const g0=best.t?T:B,s0=b.x<W/2?-1:1,tx=s0>0?GX1+30+rnd(90):GX0-30-rnd(90),l=Math.hypot(tx-b.x,g0-b.y)||1,v=Math.min(sp*.75,7);b.vx=(tx-b.x)/l*v;b.vy=(g0-b.y)/l*v;b.vz=1.3;b.last=best.t;best.cool=14;b.sp=0;b.hard=true}else if(sp>7&&best.t!=b.last&&!best.gk&&Math.random()<.4){")
# statistik
one("function kick(p,dx,dy,sp,vz){","function st9(k,t,n=1){const s=S.st9=S.st9||{};(s[k]=s[k]||[0,0])[t]+=n}\nfunction kick(p,dx,dy,sp,vz){S.sk9=null;if(!p.gk&&S.mode=='play'){const gy=p.t?B:T,a=gy-p.y;if(dy*a>0&&Math.hypot(W/2-p.x,a)<520&&Math.abs(p.x+dx*(a/dy)-W/2)<190)S.sk9={t:p.t,ny:1}}")
one("function gkSave(p,hi){","function gkSave(p,hi){if(S.sk9&&S.sk9.t!=p.t&&!S.sk9.ny&&!S.sk9.rd){S.sk9.rd=1;st9('rd',p.t)}")
one("S.goals=[];S.hld=null;","S.goals=[];S.st9={};S.sk9=null;S.hld=null;")
one("S.clock+=90/(MATCH*60)/SPD;","S.clock+=90/(MATCH*60)/SPD;if(S.sk9&&S.sk9.ny){S.sk9.ny=0;if(ball.isPass)S.sk9=null;else st9('sk',S.sk9.t)}st9('bs',ball.owner?ball.owner.t:ball.last?1:0);")
one("function setupCorner(","function setupCorner(t9){st9('hj',t9);return setupCorner1.apply(this,arguments)}\nfunction setupCorner1(")
one("const KGG=(p.t==0&&!TWO)?1.5:1;","const KGG=TWO?1:p.t==0?1.5:[1,1.14,1.2][DIFF];")

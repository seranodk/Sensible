# ---- 0.141: bagkæden står på linje, opdækning i feltet og returbolde
one("function AI0(){loeb9();","""// bagkædens højde fra eget mål, fælles for de fire bagerste: rykker roligt op, falder hurtigt
const KL=[0,0],RB9=[null,null],OPD=[null,null];
function kaede9(){const o=ball.owner;for(const t of[0,1]){const inw=t?1:-1,gy=t?T:B,bd=inw*(ball.y-gy),own=o?o.t==t:ball.last==t;
 let L=own?clamp(bd-165,190,700):clamp(bd-(bd>520?190:bd>300?115:80),62,560);
 if(!own){let m=1e9,n=0;for(const q of P)if(q.t!=t&&!q.gk&&q!==o){const d=inw*(q.y-gy);if(d<m)m=d}if(m<L)L=Math.max(L-90,m-4,62)}
 if(!KL[t])KL[t]=L;KL[t]+=clamp(L-KL[t],own?-2.2:-2.6,own?1.7:1.15)}
 // returbold: når der skydes på mål, følger to angribere med ind til hver sin side af målmanden
 const s=S.sk9;if(s&&s!==RB9.s&&S.mode=='play'&&!S.fk&&!S.cor){RB9.s=s;const t=s.t,gy=t?B:T,d=t?1:-1;if(Math.hypot(ball.x-W/2,ball.y-gy)<330){const L=P.filter(p=>p.t==t&&!p.gk&&p!==ctl&&p!==ctl2&&p!==ball.kicker&&p.stun<=0&&p.fy>.3&&d*(gy-p.y)<430).sort((a,b)=>Math.hypot(a.x-W/2,a.y-gy)-Math.hypot(b.x-W/2,b.y-gy)).slice(0,2);if(L.length==2&&L[0].x>L[1].x)L.reverse();const sd=ball.x+ball.vx*9<W/2?-1:1;RB9[t]={e:S.cf+130,L,m:L.length==1?[sd*48]:[-52,52]}}}
 for(const t of[0,1]){const r=RB9[t];if(r&&(S.cf>r.e||S.mode!='play'||S.ob||S.fk||S.cor||o&&(o.t!=t||o.gk)))RB9[t]=null}
 for(const t of[0,1])OPD[t]=opd9(t,o)}
// opdækning: når bolden er tæt på eget mål, får hver modstander i feltet sin egen mand, der står mellem ham og målet
function opd9(t,o){const inw=t?1:-1,gy=t?T:B,bd=inw*(ball.y-gy);if(bd>430||S.cor||S.ob||S.fk||S.gkx||S.mode!='play'||o&&(o.t==t||o.gk)||!o&&ball.last==t&&ball.isPass)return null;const M=new Map(),A=[];
 for(const q of P)if(q.t!=t&&!q.gk&&q!==o){const d=inw*(q.y-gy);if(d<PD+55&&Math.abs(q.x-W/2)<PH+45)A.push([q,d+Math.abs(q.x-W/2)*.5])}A.sort((a,b)=>a[1]-b[1]);
 for(const[q]of A.slice(0,t==1&&!TWO?[2,3,5][DIFF]:5)){let b=null,bs=230;for(const p of P){if(p.t!=t||p.gk||p===ctl||p===ctl2||M.has(p)||p.fy>.45||p.stun>10)continue;const s=dist(p,q)+(p.fy>.3?35:0)-(p.opd===q?30:0);if(s<bs){bs=s;b=p}}if(b){M.set(b,q);b.opd=q}}return M}
function opdP(p,q){const inw=p.t?1:-1,gy=p.t?T:B,x=q.x+q.vx*7,y=q.y+q.vy*7,ux=W/2-x,uy=gy-y,l=Math.hypot(ux,uy)||1,bx=ball.x-x,by=ball.y-y,m=Math.hypot(bx,by)||1,k=Math.min(OPA,l*.5);return[clamp(x+ux/l*k+bx/m*5,24,W-24),clamp(y+uy/l*k+by/m*5,T+10,B-10)]}
const OPA=22,FRM=[200,[250,230,190]];
// bagkædens plads: fælles linje, siderne en anelse højere, men aldrig bag ryggen på en modstander, der løber igennem
function kaedeH(p,h,o,mt){if(p.fy>=.3||p.gk)return h;const t=p.t,inw=t?1:-1,gy=t?T:B,own=o&&o.t==t,wd=p.i==1||p.i==4;let d=KL[t]+(wd?(own?70:7):0),x=h[0];
 if(!own){x=W/2+(p.fx-.5)*W*.64+(ball.x-W/2)*.32;if(mt){const md=inw*(mt[1]-gy),f=md-d;x+=(mt[0]-x)*(f<150?(t==1&&!TWO?[.6,.7,.85][DIFF]:.85):.5);if(f<0)d=Math.max(md,d-130);else if(f<(t==1&&!TWO?FRM[1][DIFF]:FRM[0])&&Math.hypot(ball.x-mt[0],ball.y-mt[1])<380)d=md}}
 else if(wd)x=clamp(x,185,W-185);
 return[clamp(x,wd?110:30,W-(wd?110:30)),clamp(gy+inw*d,T+16,B-16)]}
function AI0(){loeb9();kaede9();""")
one("else if(p.rn&&o&&o.t==p.t){go(p,p.rn.x,p.rn.y,1.06)}else{let h=home(p);const mt=kh?null:markTarget(p,o,mk);if(mt)h=mt;h=sepH(p,h);",
"else if(p.rn&&o&&o.t==p.t){go(p,p.rn.x,p.rn.y,1.06)}else if(RB9[p.t]&&RB9[p.t].L.includes(p)){const r=RB9[p.t],gy=p.t?B:T,d=p.t?1:-1,x=W/2+r.m[r.L.indexOf(p)],lo=!o&&S.cf-(ball.svT||-99)<90;if(lo&&dist(p,ball)<150)go(p,ball.x+ball.vx*8,ball.y+ball.vy*8,1.05);else go(p,x,gy-d*58,1.03)}else if(OPD[p.t]&&OPD[p.t].has(p)){const q=opdP(p,OPD[p.t].get(p));go(p,q[0],q[1],(p.t&&!TWO)?[.78,.88,1][DIFF]:1)}else{let h=home(p);const mt=kh?null:markTarget(p,o,mk);if(mt&&p.fy>=.3)h=mt;h=sepH(p,h);if(!kh&&!S.cor&&!S.fk)h=kaedeH(p,h,o,mt);")
# ny kamp og nyt spark: kæden starter forfra
one("S.goals=[];S.st9={};S.sk9=null;","KL[0]=KL[1]=0;RB9[0]=RB9[1]=RB9.s=null;S.goals=[];S.st9={};S.sk9=null;")

# dommeren venter med at fløjte: frispark, straffe og hjørne skal tages, og et angreb i feltet spilles færdigt
one("function AI0(){loeb9();","""let FLV=null;
function vent9(){const o=ball.owner;if(S.fk&&S.fk.kind!='ti'||S.cor){FLV={t:S.fk&&S.fk.kind!='ti'?S.fk.team:S.cor.taker?S.cor.taker.t:ball.last,f:S.cf};return true}
 if(o&&!o.gk&&Math.abs(o.x-W/2)<PH&&(o.t?B-o.y:o.y-T)<PD)return true;
 if(!o&&S.sk9&&!S.ob)FLV=FLV&&S.cf-FLV.f<150?FLV:{t:S.sk9.t,f:ball.ny9f===ball.sid?-999:S.cf};if(!o&&S.sk9)ball.ny9f=ball.sid;
 if(FLV&&S.cf-FLV.f<150&&S.cf>=FLV.f&&!S.ob&&!(o&&(o.t!=FLV.t||o.gk)))return true;FLV=null;return false}
function AI0(){loeb9();""")
one("if(S.half==1&&S.clock>=45){","if(S.half==1&&S.clock>=45&&!vent9()){")
one("if(S.clock>=90){if(SEAM","if(S.clock>=90&&!vent9()){if(SEAM")
one("if(S.fsp){S.mode='end';b.owner=null}else kickoff(S.kt)","if(S.fsp||S.half==2&&S.clock>=90&&!(SEAM&&SEAM.ko&&S.score[0]==S.score[1])){S.mode='end';b.owner=null}else if(S.half==1&&S.clock>=45){S.clock=45;S.mode='half';S.t=300;b.owner=null}else kickoff(S.kt)")
one("[.76,.6,.5][DIFF]","[.74,.5,.43][DIFF]")
one("go(p,h[0],h[1],(p.t&&!TWO)?.8:.95)","go(p,h[0],h[1],(p.t&&!TWO)?(o&&o.t==1?[.84,.93,1][DIFF]:.8):.95)")
one("if(bd>430||","if(bd>(t==1&&!TWO?[260,340,430][DIFF]:430)||")

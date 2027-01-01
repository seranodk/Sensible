# ---- 0.130: løb i dybden, stikninger og en farligere modstander
one("function AI0(){","""// Løb i dybden. Når holdet har bolden, starter en fri medspiller et løb ind bag modstanderens bagkæde
const RN9=[0,0];
const bagl9=t=>{const d=t?1:-1;let m=-1e9;for(const q of P)if(q.t!=t&&!q.gk)m=Math.max(m,d*q.y);return m*d};
const plads9=(t,x,y)=>{let m=999;for(const q of P)if(q.t!=t&&!q.gk)m=Math.min(m,Math.hypot(q.x-x,q.y-y));return m};
function loeb9(){for(const t of[0,1]){const d=t?1:-1,gy=t?B:T,o=ball.owner,L=P.filter(p=>p.t==t&&!p.gk);
 if(S.mode!='play'||S.cor||S.ob||S.freeze>0||o&&(o.t!=t||o.gk)||!o&&!(ball.isPass&&ball.last==t)){for(const p of L)p.rn=null;RN9[t]=Math.max(RN9[t],S.cf+20);continue}
 let n=0;for(const p of L)if(p.rn){if(p===o||S.cf>p.rn.e||Math.hypot(p.rn.x-p.x,p.rn.y-p.y)<12)p.rn=null;else n++}
 const pc=t==1&&!TWO;if(!o||S.cf<RN9[t]||n>=(pc?[1,2,2][DIFF]:2))continue;
 const ly=bagl9(t),ty=gy-d*Math.max(100,d*(gy-ly)-60);let be=null,bs=-1e9;
 for(const p of L){if(p===o||p===ctl||p===ctl2||p.rn||p.fy<.3||p.stun>0)continue;const dd=dist(p,o),fr=d*(p.y-o.y);if(dd<70||dd>430||fr<-80||d*(ty-p.y)<35)continue;
  for(const ex of[0,40,-40,80,-80]){const x=clamp(p.x+ex,40,W-40),sp=plads9(t,x,ty);if(sp<36)continue;const s=Math.min(sp,120)+2*Math.min(30,fri9(o,x,ty)[0])-Math.abs(ex)*.3-dd*.08-Math.abs(x-W/2)*.06+Math.random()*35;if(s>bs){bs=s;be={p,x}}}}
 if(be){be.p.rn={x:be.x,y:ty,e:S.cf+80+rnd(40)}}RN9[t]=S.cf+(pc?[150,75,45][DIFF]:45)+rnd(40)}}
// Stikning: bolden lægges i det rum, medspilleren løber ind i, så han og bolden når frem samtidig
function stik9(p,dx,dy,pc){const m0=Math.hypot(dx,dy)||1;dx/=m0;dy/=m0;const d=p.t?1:-1,gy=p.t?B:T;let be=null,bs=-1e9;
 for(const q of P){if(q.t!=p.t||q===p||q.gk||q.stun>0)continue;const qx=q.x-p.x,qy=q.y-p.y,dq=Math.hypot(qx,qy);if(dq<45||dq>460)continue;
  let rx,ry;if(q.rn){rx=q.rn.x-q.x;ry=q.rn.y-q.y}else{rx=q.vx*.5;ry=q.vy*.3+d*2}const rl=Math.hypot(rx,ry)||1;rx/=rl;ry/=rl;
  for(const w of[0,.3,-.3]){const[ax,ay]=drej9(rx,ry,w);let L=60,x,y,v,t;for(let i=0;i<5;i++){x=clamp(q.x+ax*L,26,W-26);y=q.y+ay*L;y=d*(gy-y)<80?gy-d*80:y;const D=Math.hypot(x-p.x,y-p.y);v=vaeg9(D);t=tid9(D,v);L=clamp(t*SP*.9+6,40,150)}
   const ux=x-p.x,uy=y-p.y,D=Math.hypot(ux,uy)||1,a=Math.acos(clamp((ux*dx+uy*dy)/D,-1,1))*57.3;if(a>(pc?75:55)||D<60||t>62)continue;
   const f=fri9(p,x,y)[0];let op=999;for(const z of P)if(z.t!=p.t)op=Math.min(op,Math.hypot(z.x-x,z.y-y));const mg=op-Math.hypot(x-q.x,y-q.y);
   if(f<(pc?15:10)||mg<(pc?0:-45))continue;const s=-a*1.1+2*Math.min(f,28)+.6*clamp(mg,-60,60)+(q.rn?28:0)+d*(y-p.y)*.07;if(s>bs){bs=s;be={q,x,y,v,t}}}}
 return be}
function stikK(p,b){const pr=pres9(p),s=(.3+1.3*pr)*pe(p)*(p.t&&!TWO?1.3:1);let dx=b.x-p.x,dy=b.y-p.y;[dx,dy]=drej9(dx,dy,clamp(gaus()*s,-9,9)*Math.PI/180);
 NYB=1;kick(p,dx,dy,b.v*(1+gaus()*.012),0);NYB=0;ball.hard=false;ball.isPass=1;ball.tgt=b.q;ball.tgtT=160;ball.ptg=b.q;ball.stk=1;ball.mp={x:b.x,y:b.y,end:S.cf+b.t,sid:ball.sid};b.q.rn=null}
// computerens valg med bolden: stikning, aflevering til en fri mand foran mål
function pcValg(p,dg,nd){const lv=DIFF,d=p.t?1:-1,gy=p.t?B:T;
 if(p.aiT>12&&Math.random()<[.015,.032,.055][lv]){const b=stik9(p,0,d,1);if(b){stikK(p,b);return true}}
 if(dg<380&&p.aiT>10&&(Math.abs(p.x-W/2)>120||nd<55)&&Math.random()<[.015,.05,.09][lv]){let q9=null,bs=0;for(const q of P){if(q.t!=p.t||q===p||q.gk)continue;const g2=Math.hypot(W/2-q.x,gy-q.y),D=dist(p,q);if(g2>240||g2>dg+40||Math.abs(q.x-W/2)>140||D<40||D>330)continue;const r=plads9(p.t,q.x,q.y),f=fri9(p,q.x,q.y)[0];if(r<30||f<14)continue;const s=r+300-g2;if(s>bs){bs=s;q9=q}}if(q9){nyPass(p,q9);return true}}
 return false}
function AI0(){loeb9();""")
one("else{let h=home(p);const mt=","else if(p.rn&&o&&o.t==p.t){go(p,p.rn.x,p.rn.y,1.06)}else{let h=home(p);const mt=")
one(" if(p.aiT>20&&dg>200&&Math.random()<.006){"," if(p.t==1&&!TWO&&pcValg(p,dg,nd))return;\n if(p.aiT>20&&dg>200&&Math.random()<.006){")
one("if(nd<38&&p.aiT>30&&Math.random()<.07)","if(nd<(p.t&&!TWO?[38,48,55][DIFF]:38)&&p.aiT>(p.t&&!TWO?[30,16,10][DIFF]:30)&&Math.random()<(p.t&&!TWO?[.07,.1,.14][DIFF]:.07))")
one("p.sp=(p.t&&!TWO)?.85:1}\nfunction sepH","p.sp=(p.t&&!TWO)?[.9,.975,1][DIFF]:1}\nfunction sepH")
one("DSP=[.84,.92,1],DSH=[.55,.9,1.35]","DSP=[.87,.965,1],DSH=[.8,1.7,1.8]")
n9="(p.t&&!TWO?[0,.9,1.6][DIFF]:0)"
one("const s9=6.9+Math.random()*1.6;","const s9=6.9+Math.random()*1.6+%s;"%n9)
one("const s9=6+Math.random()*2;","const s9=6+Math.random()*2+%s;"%n9)
# PASS: kort tryk er en aflevering, hold knappen nede for en stikning
one("{const s=I.ax||I.ay;I.pdx=I.ax;I.pdy=I.ay;I.pg=55;aimPass(c,s?I.ax:c.dx,s?I.ay:c.dy);return}I.pw=1;I.pwT=0}","{if(!I.pass||c.gk||S.fk){const s=I.ax||I.ay;I.pdx=I.ax;I.pdy=I.ay;I.pg=55;aimPass(c,s?I.ax:c.dx,s?I.ay:c.dy);return}}I.pw=1;I.pwT=0;I.hold9=0}")
one("if(I.pass){I.pwT++;if(I.pwT>=16){I.pw=0;if(c.gk||GP)aimPass(c,ax,ay);else lobPass(c,ax,ay)}return}I.pw=0;aimPass(c,ax,ay);return}","if(I.pass&&++I.pwT<STK9)return;const st=I.pass?stik9(c,ax,ay):null;I.pw=0;I.pdx=I.ax;I.pdy=I.ay;I.pg=55;if(st)stikK(c,st);else aimPass(c,ax,ay);return}")
one("function humanN(c,I){","// så mange billeder skal PASS holdes, før det bliver en stikning\nconst STK9=10;\nfunction humanN(c,I){")
one("function kick(p,dx,dy,sp,vz){","function kick(p,dx,dy,sp,vz){ball.stk=0;")
one("if((dg<190&&p.aiT>12&&Math.random()","if((dg<(p.t&&!TWO?[200,230,230][DIFF]:190)&&p.aiT>(p.t&&!TWO?[12,8,7][DIFF]:12)&&Math.random()")
# dødvande: målmandens tilløb uden bold spærrede feltet resten af kampen, så ingen kunne hente bolden
one("if(S.mode!='play'){S.gkx=null;return}const t=x.p.t","if(S.mode!='play'||x.st==0&&!b.owner&&(x.u=(x.u||0)+1)>6){S.gkx=null;return}const t=x.p.t")
# sikkerhedsnet: ligger bolden stille uden ejer i fem sekunder, får den nærmeste spiller den
one("function bounds(){const b=ball;","""function dvand(){const b=ball;if(S.mode!='play'||b.owner||S.ob||S.fk||S.freeze>0||Math.hypot(b.vx,b.vy)>.3||b.z>2){S.dv=0;return}if((S.dv=(S.dv||0)+1)<300)return;S.dv=0;S.gkx=null;S.cor=null;let q=null,m=1e9;for(const p of P){const d=dist(p,b);if(!p.gk&&d<m){m=d;q=p}}if(q){b.x=clamp(b.x,12,W-12);b.y=clamp(b.y,T+8,B-8);q.x=b.x;q.y=b.y;q.stun=q.slide=q.cool=0;setOwner(q);window.DVN=(window.DVN||0)+1}}
function bounds(){dvand();const b=ball;""")
# vis, hvor stikningen lander, mens PASS holdes nede
one("if(!c||ball.owner!==c||c.gk)continue;const s2=I.ax||I.ay,b=passTgt(","if(!c||ball.owner!==c||c.gk)continue;const s2=I.ax||I.ay;if(I.pw&&I.pwT>2){const z=stik9(c,s2?I.ax:c.dx,s2?I.ay:c.dy);if(z){g.save();g.strokeStyle='#ffe600';g.lineWidth=2.5;g.setLineDash([7,5]);g.beginPath();g.moveTo(z.q.x,z.q.y+2);g.lineTo(z.x,z.y);g.stroke();g.setLineDash([]);g.beginPath();g.ellipse(z.x,z.y,12,6,0,0,7);g.stroke();g.restore();continue}}const b=passTgt(")

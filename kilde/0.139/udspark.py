# ---- 0.139: styrkemåler til målmandens udspark og pile til skru ved frispark
one("function gkKick0(c){const dir=c.t?1:-1;","""// kort tryk giver et middel udspark, hold SKYD for at bestemme længden. Banen er 105 meter
const gkPw=c=>c.gkh>6?clamp((c.gkh-6)/46,0,1):c.gkh>0?0:-1,gkLen=u=>230+u*640,gkM=u=>Math.round(gkLen(u)*105/LEN);
function gkMaal(c,u){const dir=c.t?1:-1;let dx=c.dx,dy=c.dy;if(Math.hypot(dx,dy)<.3||dy*dir<.15){dx=dx*.5;dy=dir*.7}const m=Math.hypot(dx,dy)||1,L=gkLen(u);return[clamp(c.x+dx/m*L,40,W-40),clamp(c.y+dy/m*L,T+60,B-60)]}
function gkKick0(c){if(c.gkP!=null){const u=c.gkP,q=gkMaal(c,u);c.gkP=null;const ex=q[0]-c.x+gaus()*(5+12*u),ey=q[1]-c.y+gaus()*(5+14*u),d=Math.hypot(ex,ey)||1,vz=2.5+1.05*u,T2=2*vz/.12;kick(c,ex,ey,d/T2/(PHYS?1:.95)+(PHYS?.03*T2/2:0),vz);return}const dir=c.t?1:-1;""")
one("if(pq){I.pb=0;gkKick(c,1)}else if(I.press||c.aiT>=(GP?120:300))gkKick(c,0);return}","""if(c.grK)return;if(pq){I.pb=0;c.gkh=0;c.gkP=null;gkKick(c,1)}else if(I.press&&!(c.gkh>0)){c.gkh=1}else if(c.gkh>0&&I.fire){c.gkh=Math.min(70,c.gkh+1);c.aiT=Math.min(c.aiT,200)}else if(c.gkh>0){c.gkP=c.gkh>6?gkPw(c):.5;c.gkh=0;gkKick(c,0)}else if(c.aiT>=300){c.gkP=null;gkKick(c,0)}return}""")
one("p.aiT=0;p.wk=0;p.hold=0;","p.aiT=0;p.wk=0;p.hold=0;p.gkh=0;p.gkP=null;")
# skru med pile
one("if(I.pb>0){I.pb=0;if(!f.pen){f.ci=(f.ci+1)%5;f.cs=FKORD[f.ci]}}","if(I.pb>0){I.pb=0;if(!f.pen){f.ci=(FKORD.indexOf(f.cs)+1)%5;f.cs=FKORD[f.ci]}}")
one("const TL=[500,500],","""const FKP=[[VW-214,VH=>VH-62],[VW-142,VH=>VH-62]];
function fkPil(t,r){const f=S.fk;if(!f||f.pen||!f.aim||f.st!=0||S.mode!='play'||!(f.p===ctl||f.p===ctl2)||!fkOn(f.p))return false;const x=(t.clientX-r.left)/r.width*VW,y=(t.clientY-r.top)/r.height*VH;for(const i of[0,1])if(Math.hypot(x-FKP[i][0],y-FKP[i][1](VH))<36){f.cs=clamp(f.cs+(i?1:-1),-2,2);f.pt=[i,S.cf];f.w=0;return true}return Math.hypot(x-(VW-150),y-(VH-62))<48}
const TL=[500,500],""")
one("for(const t of e.changedTouches){const l=t.clientX<innerWidth/2;const r=cv.getBoundingClientRect(),pb=","for(const t of e.changedTouches){const r=cv.getBoundingClientRect();if(fkPil(t,r))continue;const l=t.clientX<innerWidth/2,pb=")
i=h.index("const pw=f.chg?Math.min(1,f.pc/30):0,x0=VW/2+20");j=h.index("function fkStep()",i)
h=h[:i]+"""kraftM(f.chg?Math.min(1,f.pc/30):0,VW-178,VH-150,.86,'KRAFT');
 if(!f.pen){const X=VW-178,Y=VH-112;for(let i=-2;i<=2;i++){const v=i==f.cs,x=X+i*25;g.fillStyle=v?'#ffe600':'rgba(0,0,0,.5)';g.beginPath();g.arc(x,Y,v?8:5.5,0,7);g.fill();g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=1.2;g.stroke()}
  if(TOUCH)for(const i of[0,1]){const x=FKP[i][0],y=FKP[i][1](VH),s=i?1:-1,on=f.pt&&f.pt[0]==i&&S.cf-f.pt[1]<9,max=f.cs==s*2;g.fillStyle=on?'rgba(255,230,0,.6)':'rgba(255,255,255,.2)';g.beginPath();g.arc(x,y,29,0,7);g.fill();g.strokeStyle='rgba(255,255,255,'+(max?.25:.65)+')';g.lineWidth=3;g.stroke();
   // buet pil, der viser hvilken vej bolden skruer
   g.strokeStyle='rgba(255,255,255,'+(max?.35:.95)+')';g.lineWidth=4;g.lineCap='round';g.beginPath();g.moveTo(x-s*8,y+13);g.quadraticCurveTo(x-s*9,y-7,x+s*9,y-7);g.stroke();g.beginPath();g.moveTo(x+s*3,y-15);g.lineTo(x+s*12,y-7);g.lineTo(x+s*3,y+1);g.stroke();g.lineCap='butt'}}}
// fælles kraftmåler
function kraftM(u,cx0,y,rod,t){const w=150,x=cx0-w/2;g.save();g.fillStyle='rgba(0,0,0,.6)';g.beginPath();g.roundRect(x-5,y-5,w+10,22,6);g.fill();g.fillStyle='rgba(255,255,255,.18)';g.fillRect(x,y,w,12);const q=g.createLinearGradient(x,0,x+w,0);q.addColorStop(0,'#35d46a');q.addColorStop(.6,'#ffd60a');q.addColorStop(1,'#ff4a3a');g.fillStyle=q;g.fillRect(x,y,w*u,12);if(rod){g.fillStyle='rgba(255,255,255,.75)';g.fillRect(x+w*rod,y-3,2,18)}for(const k of rod?[]:[.25,.5,.75]){g.fillStyle='rgba(255,255,255,.45)';g.fillRect(x+w*k,y,1.5,12)}g.textBaseline='middle';if(t){g.fillStyle='rgba(0,0,0,.6)';g.font='800 17px '+TVS;const b=tvW(t)+16;g.beginPath();g.roundRect(cx0-b/2,y-30,b,22,5);g.fill();tvTxt(t,cx0,y-18,17,'#ffffff','center')}g.restore()}
// målmandens udspark: måler med længde i meter
function gkHud(){for(const c of[ctl,ctl2]){if(!c||!c.gk||ball.owner!==c||S.mode!='play'||S.freeze>0)continue;const u=gkPw(c);if(u>=0)kraftM(u,VW-178,VH-150,0,gkM(u)+' m');else if(!c.grK&&c.aiT>14)kraftM(0,VW-178,VH-150,0,'Hold SKYD: længde')}}
function gkMark(){for(const c of[ctl,ctl2]){if(!c||!c.gk||ball.owner!==c||S.mode!='play'||!(c.gkh>6))continue;const u=gkPw(c),q=gkMaal(c,u),h9=46+46*u;g.save();g.strokeStyle='#ffe600';g.lineWidth=2.5;g.setLineDash([8,7]);g.beginPath();g.moveTo(c.x,c.y-8);g.quadraticCurveTo((c.x+q[0])/2,(c.y+q[1])/2-h9,q[0],q[1]);g.stroke();g.setLineDash([]);g.fillStyle='rgba(255,230,0,.22)';g.beginPath();g.ellipse(q[0],q[1],22,13,0,0,7);g.fill();g.stroke();g.beginPath();g.ellipse(q[0],q[1],4,2.5,0,0,7);g.stroke();g.restore()}}
"""+h[j:]
one("'Sigt, PASS skruer, hold SKYD for kraft'","(TOUCH?'Sigt, skru med pilene, hold SKYD for kraft':'Sigt, PASS skruer, hold SKYD for kraft')")
one("g.fillStyle=inp.pass?'rgba(80,200,255,.55)'","if(!(S.fk&&!S.fk.pen&&S.fk.aim&&S.fk.st==0&&fkOn(S.fk.p)&&(S.fk.p===ctl||S.fk.p===ctl2))){g.fillStyle=inp.pass?'rgba(80,200,255,.55)'")
one("txt('PASS',VW-150,VH-57,13,'rgba(255,255,255,.85)');","txt('PASS',VW-150,VH-57,13,'rgba(255,255,255,.85)')}")
one("airHint();tgtMark();","airHint();tgtMark();gkMark();")
one(" if(S.mode=='half')tvStat(0);"," gkHud();if(S.mode=='half')tvStat(0);")
# kameraet viser mere af banen foran målmanden, mens han skal sparke
one(" const fo=cfo||((S.mode=='goal'"," for(const c of[ctl,ctl2])if(!cfo&&c&&c.gk&&ball.owner===c&&S.mode=='play'&&!grebN(c)){const u=Math.max(0,gkPw(c)),q=gkMaal(c,u);cfo={x:c.x+(q[0]-c.x)*.55*u,y:c.y+(c.t?1:-1)*vh*(.27+.06*u),vx:0,vy:0}}\n const fo=cfo||((S.mode=='goal'")
# det første sekund efter et frispark eller hjørne tæller tryk fra kampen ikke med
one("const f=S.fk={p:tk,kind:'fk',","const f=S.fk={f0:S.cf,p:tk,kind:'fk',")
one("function fkAim(c,I){const f=S.fk;","const FKLAAS=62,fkLaas=f=>S.cf-(f.f0||0)<FKLAAS;\nfunction fkAim(c,I){const f=S.fk;if(fkLaas(f)){I.press=0;I.release=0;I.pb=0;I.fb=0}")
one("if(RESP&&S.freeze>0&&S.freeze<=22&&ball.owner","if(RESP&&S.freeze>0&&S.freeze<=22&&!S.fk&&ball.owner")
one("S.cor.w++;if(pq||I.press||S.cor.w>480)","S.cor.w++;if(S.cor.w<40){I.pb=0;I.fb=0;return}if(pq||I.press||S.cor.w>480)")
one("f.pen?'Sigt, hold SKYD og slip':","fkLaas(f)?'Gør dig klar':f.pen?'Sigt, hold SKYD og slip':")

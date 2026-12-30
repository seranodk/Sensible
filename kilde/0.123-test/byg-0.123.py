import sys
h=open(sys.argv[1]).read()
def one(a,b,n=1):
    global h
    c=h.count(a);assert c==n,(c,a[:110]);h=h.replace(a,b)
one("Sensible 0.122",sys.argv[3] if len(sys.argv)>3 else "Sensible 0.123 test 1",h.count("Sensible 0.122"))
# ---- 1. drible: foden skubber bolden, den triller frem og hentes igen
one("function ballStep(){const b=ball,o=b.owner;","""const vinkel=a=>Math.atan2(Math.sin(a),Math.cos(a)),FODFREM=.89;
function dribl(b,o){const v=Math.hypot(o.vx,o.vy),ma=Math.atan2(o.dy,o.dx),cy=o.ph/6.2832-FODFREM;let D=b.dr;
 if(!D||D.o!==o||S.cf-D.cf>2){D=b.dr={o,a:v>.5||b.owner?Math.atan2(b.y-o.y,b.x-o.x):ma,t:cy,n:1,A:0,r:0,cf:S.cf};if(Math.hypot(b.x-o.x,b.y-o.y)<3)D.a=ma;const iv=o.iv&&S.cf-o.ft<3?o.iv:null;D.nyt=1;D.vx=iv?(iv.vx-o.vx)*.3:0;D.vy=iv?(iv.vy-o.vy)*.3:0;modtag(o,iv)}
 D.cf=S.cf;const da=vinkel(ma-D.a),dr=clamp(da*.42,-.55,.55);D.a+=dr;
 // et nyt spark hver gang højre fod er fremme, hvert andet skridt i fuld fart, og straks når der vendes
 const hel=Math.floor(cy);if(v>.4&&(D.h==null||hel!==D.h)){if(D.h==null||cy-D.t>=D.n-.3){D.t=hel;D.n=v>2.2?2:1;D.A=Math.min(8,v*2.7)*(o.hold>2?.4:1)}D.h=hel}
 const u=clamp((cy-D.t)/D.n,0,1),R0=9.5+(v>.4?D.A*4*u*(1-u):0)*Math.max(0,1-Math.abs(da)*.9);D.r+=(R0-D.r)*(D.nyt||v>.4?1:.25);
 const s=1.8*Math.min(1,v/1.5),tx=o.x+Math.cos(D.a)*D.r-Math.sin(D.a)*s,ty=o.y+Math.sin(D.a)*D.r+Math.cos(D.a)*s;
 if(D.nyt){D.nyt=0;D.x=b.x-tx;D.y=b.y-ty}D.x=(D.x+D.vx)*.74;D.y=(D.y+D.vy)*.74;D.vx*=.55;D.vy*=.55;b.x=tx+D.x;b.y=ty+D.y}
// ---- 2. modtagelse: 0 inderside, 1 lår, 2 bryst
function modtag(p,iv){if(!iv||p.gk||S.mode!='play')return;const v=Math.hypot(iv.vx,iv.vy);if(v<1.2)return;if(p.md&&S.cf-p.md.f<12)return;p.md={f:S.cf,ty:0,a:Math.atan2(-iv.vy,-iv.vx),n:9}}
function daemp(){const b=ball;if(b.z<9.5||b.z>20||b.vz>.4||b.cl||b.gkl||S.fk||S.cor||S.freeze>0||S.cf-(b.hitT||-99)<9||Math.hypot(b.vx,b.vy)>7.5||S.mode!='play')return false;
 for(const p of P){if(p.gk||p.t!=b.last||p.cool>0||p.stun>0||p.slide>0||dist(p,b)>11)continue;if((p===ctl||p===ctl2)&&((p===ctl2?inp2:inp).fire||(p===ctl2?inp2:inp).fb>0))continue;if(P.some(q=>q.t!=p.t&&dist(q,p)<26))continue;
  p.md={f:S.cf,ty:b.z>14?2:1,a:Math.atan2(-b.vy,-b.vx),n:15};{const c9=Math.cos(p.md.a),s9=Math.sin(p.md.a);b.vx=p.vx*.8+(p.x+c9*6-b.x)*.12;b.vy=p.vy*.8+(p.y+s9*6-b.y)*.12}b.vz=b.z>14?-.55:0;b.sp=0;b.kt=0;b.hitT=S.cf;b.tr=[];b.chip=0;b.tgt=null;return true}return false}
// ---- 3. kroppen: læner sig efter kraften, drejer gennem svinget og sætter foden i
function krops(p){const v=Math.hypot(p.vx,p.vy),ax=p.vx-(p.pvx||0),ay=p.vy-(p.pvy||0);p.pvx=p.vx;p.pvy=p.vy;p.lx=(p.lx||0)*.8+ax*.3;p.ly=(p.ly||0)*.8+ay*.3;
 const m=Math.atan2(p.dy,p.dx);if(p.va==null||p.kk>0||p.hold>0||p.slide>0||p.stun>0||S.freeze>0||p.gk&&ball.owner===p)p.va=m;else{const d=vinkel(m-p.va),r=clamp(d*.5,-.7,.7);p.va+=r;p.ph+=Math.abs(r)*.45}
 const i=Math.hypot(p.ix||0,p.iy||0),fart=p.fa||0;if(!p.gk&&fart>1.9&&p.slide<=0&&p.stun<=0&&!(p.pl&&S.cf-p.pl.f<(p===ctl||p===ctl2||ball.owner===p?16:50))){const st=i<.05,cs=st?1:((p.ix*(p.hx||0)+p.iy*(p.hy||0))/i);if(st?v<fart*.75:cs<.2)p.pl={f:S.cf,n:st?10:7,a:Math.atan2(p.hy||0,p.hx||0),st}}
 p.fa=fart+(v-fart)*.3;if(v>1.2){p.hx=p.vx/v;p.hy=p.vy/v}}
function ballStep(){const b=ball,o=b.owner;if(!o)b.dr=null;""")
one("fk=RESP&&!o.gk?.24:.3;b.x+=(o.x+o.dx*off-b.x)*fk;b.y+=(o.y+o.dy*off-b.y)*fk;","fk=RESP&&!o.gk?.24:.3;if(o.gk||o.th||S.cor&&S.cor.taker===o&&!S.cor.fl||S.fk&&S.fk.p===o&&S.fk.st==0||S.freeze>0||S.mode!='play'){b.dr=null;b.x+=(o.x+o.dx*off-b.x)*fk;b.y+=(o.y+o.dy*off-b.y)*fk}else dribl(b,o);")
one("if(b.z>=9&&gl<0&&airContact())return;","if(b.z>=9&&gl<0&&(airContact()||daemp()))return;")
one("p.ph+=Math.hypot(p.vx,p.vy)*.2}\n for(let i=0;i<22;i++)","p.ph+=Math.hypot(p.vx,p.vy)*.2;krops(p)}\n for(let i=0;i<22;i++)")
one("for(const p of P){p.hide=0;const h=home(p,1);p.x=h[0];p.y=h[1];","for(const p of P){p.hide=0;p.md=p.pl=null;p.lx=p.ly=p.fa=0;p.va=null;const h=home(p,1);p.x=h[0];p.y=h[1];")
# stillinger
one("const naer=(a,b,q)=>mixP(a,a,b,b,q);","""const naer=(a,b,q)=>mixP(a,a,b,b,q);
const MOD0={L:{h:16,k:34,a:0,ab:7},R:{h:38,k:18,a:14,ab:14,ro:84},aL:{s:22,e:34,ab:46},aR:{s:-24,e:38,ab:40},ln:7,tw:6,sd:-7},MOD1={L:{h:14,k:30,a:0,ab:7},R:{h:2,k:40,a:6,ab:14,ro:80},aL:{s:10,e:40,ab:40},aR:{s:-12,e:42,ab:36},ln:9,tw:-4,sd:-6},
 LAAR={L:{h:6,k:14,a:0,ab:6},R:{h:84,k:86,a:-10,ab:8},aL:{s:30,e:30,ab:58},aR:{s:-30,e:30,ab:56},ln:-6,tw:4,sd:-3},BRYT={L:{h:26,k:46,a:0,ab:9},R:{h:-10,k:38,a:-16,ab:9},aL:{s:-34,e:36,ab:58},aR:{s:-34,e:36,ab:58},ln:-20,tw:0,sd:0},
 BREMS={L:{h:54,k:12,a:16,ab:8},R:{h:12,k:74,a:-20,ab:9},aL:{s:-30,e:40,ab:50},aR:{s:36,e:50,ab:42},ln:-15,tw:-8,sd:0},BREM2={L:{h:34,k:52,a:0,ab:9},R:{h:-6,k:58,a:-30,ab:8},aL:{s:14,e:56,ab:34},aR:{s:-8,e:58,ab:32},ln:12,tw:0,sd:0};
// nærbillede af en modtagelse, en opbremsning eller null
function kropPose(p,am,sp){const b=ball,cf=S.cf||0;if(p.gk||S.mode!='play')return null;
 const m=p.md;if(m&&cf-m.f<m.n){const imod=sp<1.5||(Math.cos(m.a)*p.vx+Math.sin(m.a)*p.vy)/sp>.35&&sp<2.7;if(imod||m.ty){const q=clamp((cf-m.f)/m.n,0,1),f=Math.min(3,Math.floor(q*4)),A=[MOD0,LAAR,BRYT][m.ty],Z=m.ty?runPose(0,0):MOD1;return['M'+m.ty+f,()=>m.ty?naer(A,Z,Math.max(0,f-1)/3):f<3?naer(A,Z,f/2):naer(Z,runPose(0,0),.5),m.a]}}
 // foden er fremme, før afleveringen når frem
 if(!b.owner&&b.last==p.t&&b.z<9&&sp<1.6&&!(p.kk>0)&&!(p.slide>0)&&!(p.stun>0)){const ex=p.x-b.x,ey=p.y-b.y,v=Math.hypot(b.vx,b.vy);if(v>1.5&&Math.abs(ex)+Math.abs(ey)<90){const t=(ex*b.vx+ey*b.vy)/v/v,sk=Math.abs(ex*b.vy-ey*b.vx)/v;if(t>0&&t<9&&sk<14){const f=t>5?1:2;return['m'+f,()=>naer(runPose(0,0),MOD0,f/2),Math.atan2(-ey,-ex)]}}}
 const l=p.pl;if(l&&cf-l.f<l.n&&!(p.kk>0)&&!(p.hold>1)){const f=Math.min(2,Math.floor((cf-l.f)/l.n*3));return['P'+f,()=>f==0?BREMS:f==1?naer(BREMS,BREM2,.6):naer(BREM2,runPose(0,0),.45)]}
 return null}""")
one(" if(p.kk>0){if(p.kk>=9.5||p.kP==null)"," if(!(p.kk>0)&&!(p.hold>1&&b.owner===p)&&!(p.hd>0)){const K=kropPose(p,am,sp);if(K)return K}\n if(p.kk>0){if(p.kk>=9.5||p.kP==null)")
one("const q=((Math.round(Math.atan2(p.dy,p.dx)/(Math.PI*2)*16)%16)+16)%16,sv=","const q=((Math.round((p.va==null?Math.atan2(p.dy,p.dx):p.va)/(Math.PI*2)*16)%16)+16)%16,sv=")
one("a=Q[2]!=null?Q[2]:Math.atan2(p.dy,p.dx),dir=","a=Q[2]!=null?Q[2]:p.va!=null&&!(p.kk>0)?p.va:Math.atan2(p.dy,p.dx),lae=!(p.slide>0)&&!(p.stun>0),hx9=lae?clamp((p.lx||0)*.17,-.2,.2):0,hy9=lae?1-Math.min(.06,Math.abs(p.ly||0)*.045):1,dir=")
one("if(fl){g.save();g.translate(X,0);g.scale(-1,1);g.drawImage(sp,-SX,Y-SY-up,SW,SH);g.restore()}else g.drawImage(sp,X-SX,Y-SY-up,SW,SH)}","if(fl||Math.abs(hx9)>.012||hy9<.995){g.save();g.transform(1,0,-hx9,hy9,X,Y);if(fl)g.scale(-1,1);g.drawImage(sp,-SX,-SY-up,SW,SH);g.restore()}else g.drawImage(sp,X-SX,Y-SY-up,SW,SH)}")
open(sys.argv[2],'w').write(h)

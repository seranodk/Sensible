# ---- 0.143: stolpe og overligger
one("function goalFrame(b,px,py){","""// bolden ramte træværket: m er farten ind mod det
function ramt9(b,x,gy,bar,m,top){if(m<2.2)return;const H=S.hit,ny=!(H&&S.cf-H.t<30);S.hit={x,gy,z:b.z,t:S.cf,bar,m:Math.min(m,13),s:bar?1:(b.x<x?1:-1)};b.sp=0;b.lf9=0;b.far=0;b.isPass=0;b.tgt=null;b.hw9=S.cf;if(b.kt)b.kt=0;
 if(!ny||S.mode!='play')return;const t=gy==T?0:1;if(b.last!=t||m<4)return;S.hit.t9=t;const p=S.sk9&&b.kicker&&b.kicker.t==t?b.kicker:null;S.hit.p=p;if(p)p.hov=S.cf;st9('tr',t);if(FLV)FLV.f=S.cf;if(RB9[t])RB9[t].e=Math.max(RB9[t].e,S.cf+100)}
function goalFrame(b,px,py){""")
one("S.hit={x:b.x,gy,z:b.z,t:S.cf,bar:1};{const sn","ramt9(b,x,gy,1,Math.hypot(b.vx,b.vy,b.vz));{const sn")
one("if(vn<0){b.vy-=1.7*vn*ny;b.vz-=1.7*vn*nz}","if(vn<0){b.vy-=1.72*vn*ny;b.vz-=1.72*vn*nz}")
one("if(Math.hypot(b.vx,b.vy)>2.5)S.hit={x:x0,gy,z:b.z,t:S.cf,bar:0};b.x=x0+nx*6.3;","{const m9=-(b.vx*nx+b.vy*ny);b.x=cx;ramt9(b,x0,gy,0,m9)}b.x=x0+nx*6.3;")
# stolpen giver bolden et rigtigt tilbagespring i stedet for at æde farten
one("if(dp<0){b.vx-=1.4*dp*nx;b.vy-=1.4*dp*ny;b.vx*=.78;b.vy*=.78}","if(dp<0){const e=1+(dp<-2.5?.68:.45);b.vx-=e*dp*nx;b.vy-=e*dp*ny;b.vx*=.93;b.vy*=.93;if(dp<-4)b.vz+=.25+Math.random()*.55}")
i=h.index("function frames(){ARENA.maal(T,-1,1);");j=h.index("const vinkel=a=>",i)
h=h[:i]+"""// målet ryster i træværket: stolpen svajer til siden, overliggeren op og ned, og det hele falder hurtigt til ro
function ryst9(gy){const q=S.hit,a=q?S.cf+(typeof LA=='number'?LA:0)-q.t:99;if(!q||q.gy!=gy||a<0||a>48)return 0;return 2.9*q.m/9*Math.exp(-a/12)*Math.cos(a*1.75)}
function frames(){for(const[gy,od]of[[T,-1],[B,1]]){const r=ryst9(gy);if(!r){ARENA.maal(gy,od,1);continue}const k=r/38.5;g.save();if(S.hit.bar)g.transform(1,0,0,1+k,0,-k*gy);else g.transform(1,0,-k*S.hit.s,1,k*S.hit.s*gy,0);ARENA.maal(gy,od,1);g.restore()}
 const q=S.hit,a=q?S.cf-q.t:99;if(q&&a<20&&q.m>4){const hy=q.gy-q.z*1.1-4,u=a/20,vaad=WX==1||WX==2,n=vaad?12:6;g.save();g.fillStyle=vaad?'rgba(215,232,255,'+(.8*(1-u)).toFixed(2)+')':'rgba(255,255,255,'+(.6*(1-u)).toFixed(2)+')';for(let i=0;i<n;i++){const v=i*2.4+q.t,f=(.6+(i%3)*.35)*(vaad?1.25:.9);g.beginPath();g.arc(q.x+Math.cos(v)*f*a,hy+Math.sin(v)*f*a*.7+a*a*.045,vaad?1.15:.9,0,7);g.fill()}g.restore()}}
"""+h[j:]
one("*(S.hit&&S.cf-S.hit.t<14?1+.4*(1-(S.cf-S.hit.t)/14):1)","")
# et lille ryk i kameraet
one("g.save();g.scale(ZM,ZM);g.translate(-cx,-cam);{const r=FLY","{const q=S.hit,a=q?S.cf-q.t:99;KRY=a>=0&&a<14&&q.m>5?1.9*q.m/9*(1-a/14)*Math.cos(a*2.1):0}g.save();g.scale(ZM,ZM);g.translate(-cx,-cam+KRY);{const r=FLY")
one("function frames(){","let KRY=0;\nfunction frames(){")
# skytten tager sig til hovedet
one("function stilling(p){","function hovH(p){const a=S.cf-(p.hov||-999);return a>9&&a<72&&S.mode=='play'&&ball.owner!==p&&dist(p,ball)>46&&!(p.kk>0)&&!(p.slide>0)&&!(p.stun>0)&&!p.th}\nconst HOV=w=>{w.aR={s:150,e:135,ab:20,a2:-30};w.aL={s:150,e:135,ab:20,a2:-30};return w};\nfunction stilling(p){if(hovH(p)){const v=Math.hypot(p.vx,p.vy);if(v<.5)return['hv',()=>HOV(Object.assign(runPose(0,0),{H:null})),Math.atan2(p.dy,p.dx)];const f=Math.floor((((p.ph/6.2832)%1+1)%1)*14);return['hv'+f,()=>HOV(runPose(f/14,v<1.3?.55:1))]}")
# skilt i samme stil som tv-skiltene
one("if(S.mode=='goal'){const lg=","if(S.hit&&S.hit.t9!=null&&S.mode=='play'&&!S.fk&&!S.cor){const a=S.cf-S.hit.t;if(a>12&&a<100)tvSkilt(S.hit.bar?'OVERLIGGEREN':'STOLPEN',S.hit.p?S.hit.p.nm:'',S.hit.t9,Math.min(1,(a-12)/8,(100-a)/12))}\n if(S.mode=='goal'){const lg=")
# returbold efter træværket: angriberne går efter bolden
one("lo=!o&&S.cf-(ball.svT||-99)<90","lo=!o&&S.cf-Math.max(ball.svT||-99,ball.hw9||-99)<90")
# et mål via stolpen tæller ikke som træværk, men statistikken viser resten
one("S.score[top?0:1]++;S.cheer","if(S.hit&&S.hit.t9!=null&&S.cf-S.hit.t<45)st9('tr',S.hit.t9,-1);S.score[top?0:1]++;S.cheer")
one("['Frispark',v('fs')]]","['Frispark',v('fs')]].concat(v('tr')[0]+v('tr')[1]>0?[['Træværk',v('tr')]]:[])")
one("S.goals=[];S.st9={};S.sk9=null;","S.hit=null;S.goals=[];S.st9={};S.sk9=null;")

# høje bolde: buen skal kun nå op i målhøjde, når målet er inden for rækkevidde
one("function nyShot(c,pw,o){","// langt fra mål (eller væk fra det) holdes bolden lav i stedet for at blive løftet hele vejen frem\nconst loft9=(d,pw)=>{const t=clamp((d-360)/200,0,1);return 2.9-1.6*t+.7*pw};\nfunction nyShot(c,pw,o){")
one("hoej9(Math.max(20,dl-12.5),sp,Math.max(6,ix)));NYB=0","Math.min(loft9(dl,pw),hoej9(Math.max(20,dl-12.5),sp,Math.max(6,ix))));NYB=0")
one("*(1-.3*kF)*(o.f||1)),dl=","*(1-.3*kF)*(1-.12*clamp((dg-420)/180,0,1)*(1-kF))*(o.f||1)),dl=")
# hovedstød og clearinger i forsvaret: lavere og kortere
one("sp=7.8+Math.random()*1.2;vz=hd?2.4+Math.random()*.8:2}","sp=6.8+Math.random()*1.1;vz=hd?1.1+Math.random()*.6:1.5}")
# løftede afleveringer dør mere, når de rammer græsset, så de ikke ruller langt forbi manden
one("const hb=b.hard&&b.vz<-.9;if(PHYS","const hb=b.hard&&b.vz<-.9;if(b.lf9&&!hb&&b.vz<-.9){b.vx*=.74;b.vy*=.74;b.vz*=.8}if(PHYS")
one("function kick(p,dx,dy,sp,vz){","function kick(p,dx,dy,sp,vz){ball.lf9=0;")
one("NYB=0;ball.hard=false;ball.isPass=1;ball.chip=1;","NYB=0;ball.lf9=1;ball.hard=false;ball.isPass=1;ball.chip=1;")
one("vz=clamp(1.5+d/300,1.8,3.4),T2=2*vz/.12;let tx","vz=clamp(1.4+d/380,1.7,2.4),T2=2*vz/.12;let tx")
one("ball.hard=false;ball.rcv=q}\nconst GSW","ball.hard=false;ball.lf9=1;ball.rcv=q}\nconst GSW")
# spillerne 10 % større, tegnet skarpt i den nye størrelse
one("SW=56,SX=28,SY=46,SH=58,KF=1.66","SW=62,SX=31,SY=51,SH=64,KF=1.826")
one("C=look(p),k=1.45,air=","C=look(p),k=1.6,air=")
one("(p.slide>0?14:7.6)*(1-up*.02),(p.slide>0?4.4:3.5)*","(p.slide>0?15.4:8.4)*(1-up*.02),(p.slide>0?4.8:3.9)*")
one("-SX,-SY+20,SW,SH)","-SX,-SY+22,SW,SH)")
one("d=Math.hypot(dx,dy)||1,vz=3.8,T2=","d=Math.hypot(dx,dy)||1,vz=3.4,T2=")
# flag holder sig fra hjørnerne, hvor nabotribunens tag dækker
one("const l=q.L0+(i+.5)*(q.L1-q.L0)/13+R()*30,c=14+R()*q.dp*(1-SPC.rc[k])*.5","const l=clamp(q.L0+(i+.5)*(q.L1-q.L0)/13+R()*30,(k<2?BY0:BX0)+8,(k<2?BY1:BX1)-26),c=14+R()*q.dp*(1-SPC.rc[k])*.5")
# det sidste tryk gælder: PASS efter SKYD er altid en aflevering
one("if(pp)I.pb=RESP?20:12;else if(I.pb>0)I.pb--;if(I.press){","if(pp){I.pb=RESP?20:12;I.fb=0;I.pl=1}else if(I.pb>0)I.pb--;if(I.press){I.pl=0;")
one("<=(RESP?6:1)&&(I.fire||I.fb>0)){firstTime","<=(RESP?6:1)&&(I.fire||I.fb>0)&&!(pq&&I.pl)){firstTime")
one("if(hum){arm=!!(I.fire||I.fb>0);","if(hum){arm=!!(I.fire||I.fb>0)&&!(I.pb>0&&I.pl);")
# aflevering uden en medspiller i retningen: kortere, og det sjældne løft kun over korte afstande
one("if(!best){kick(p,dx,dy,6*(GP?1.25:1),0);ball.isPass=1;return}","if(!best){kick(p,dx,dy,NYT?6.3:6*(GP?1.25:1),0);ball.hard=false;ball.isPass=1;return}")
one("if(h9[0]<LG9&&d>LD8&&d<290&&","if(h9[0]<LG9&&d>LD8&&d<290&&Math.hypot(m.x-p.x,m.y-p.y)<300&&")

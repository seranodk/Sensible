one("return['r'+(am>.9?1:0)+f,()=>runPose(f/8,am)]","const q=((Math.round(Math.atan2(p.dy,p.dx)/(Math.PI*2)*16)%16)+16)%16,sv=q>4&&q<12,f2=sv?(f+4)%8:f;return['r'+(am>.9?1:0)+f2,()=>runPose(f2/8,am),null,0,sv?(24-q)%16:-1]")
i=s.index("if(SOL()){const z=c.sil||");j=s.index("SPR.set(id,{c,t:MISS?HV+1:0});",i);s=s[:i]+"c.sk=key+'#'+dir;"+s[j:]
one("const SPR=new Map(),","const SIL=new Map(),SPR=new Map(),")
one("function solsk(c,x,y,up){if(!c.sil||ARENA.iSkygge(x,y))return false;","""// skyggen er ens for alle spillere i samme stilling, så den gemmes kun én gang
function skyg(c){let z=SIL.get(c.sk);if(z)return z;if(SIL.size>500)SIL.clear();z=document.createElement('canvas');const a=z.width=Math.ceil(c.width/2),b=z.height=Math.ceil(c.height/2),X=z.getContext('2d');X.drawImage(c,0,0,a,b);X.globalCompositeOperation='source-in';X.fillStyle='#04140a';X.fillRect(0,0,a,b);SIL.set(c.sk,z);return z}
function solsk(c,x,y,up,fl){if(ARENA.iSkygge(x,y))return false;const sil=skyg(c);""")
one("g.drawImage(c.sil,-SX,-SY,SW,SH);g.restore();return true}","if(fl)g.scale(-1,1);g.drawImage(sil,-SX,-SY,SW,SH);g.restore();return true}")
one("sp=sprite(C,Q[0],dir,Q[1],p),so=SOL()&&!(p.slide>0)&&solsk(sp,X,Y,up);","sv=Q[4]>=0,sp=sprite(C,Q[0],sv?Q[4]:dir,Q[1],p),fl=sp.sk===Q[0]+'#'+(sv?Q[4]:dir)?sv:!!p.sidstF,so=SOL()&&!(p.slide>0)&&solsk(sp,X,Y,up,fl);p.sidstF=fl;")
one("g.drawImage(sp,X-SX,Y-SY-up,SW,SH)","if(fl){g.save();g.translate(X,0);g.scale(-1,1);g.drawImage(sp,-SX,Y-SY-up,SW,SH);g.restore()}else g.drawImage(sp,X-SX,Y-SY-up,SW,SH)")

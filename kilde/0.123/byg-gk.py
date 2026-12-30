import sys
h=open(sys.argv[1]).read()
def one(a,b,n=1):
    global h
    c=h.count(a);assert c==n,(c,a[:110]);h=h.replace(a,b)
# skud lige på målmanden: han tager dem næsten altid og griber flere af dem
one("if(Math.random()<((1-gq(p))*clamp((sp-3)/3,0,1)*MISS*(cen?.15:nr?.45:1)+.45*sideA(p)*clamp((sp-3)/3,0,1)*(cen?.3:nr?.6:1)))","const lige=ligePaa(p,b),lg9=1-.93*lige;if(Math.random()<lg9*((1-gq(p))*clamp((sp-3)/3,0,1)*MISS*(cen?.15:nr?.45:1)+.45*sideA(p)*clamp((sp-3)/3,0,1)*(cen?.3:nr?.6:1)))")
one("*(cen?1.4:1))){setOwner(p);return}","*(cen?1.4:1)+.3*lige)){setOwner(p);return}")
one("function gkSave0(p,hi){","""// 1 når skuddet var på vej lige mod kroppen, da det blev sparket, og 0 når han skulle flytte sig langt
function ligePaa(p,b){return b.lig&&b.lig.sid===b.sid&&b.lig.t===p.t?clamp((30-b.lig.d)/17,0,1):clamp((14-Math.abs(b.x-p.x))/10,0,1)*.5}
function gkSave0(p,hi){""")
one("p.seen=S.cf+Math.round(12*sideA(p))+(b.ftp?3:0)-Math.round(3*la)}","p.seen=S.cf+Math.round(12*sideA(p))+(b.ftp?3:0)-Math.round(3*la);const tt=Math.abs(b.vy)>.5?(p.y-b.y)/b.vy:-1;b.lig={sid:b.sid,t:p.t,d:tt>0?Math.abs(b.x+b.vx*tt-p.x):99}}")
# tæt på kroppen tager han et roligt skridt i stedet for at kaste sig forbi bolden
one("const amp=(3+.25*Math.abs(need))*sp/9,","const amp=(3+.25*Math.abs(need))*sp/9*clamp((Math.abs(need)-8)/24,.15,1),")
if len(sys.argv)>3: one("Sensible 0.123 test 1",sys.argv[3],h.count("Sensible 0.123 test 1"))
open(sys.argv[2],'w').write(h)

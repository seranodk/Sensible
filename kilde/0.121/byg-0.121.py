import sys
h=open(sys.argv[1]).read()
def one(a,b,n=1):
    global h
    c=h.count(a);assert c==n,(c,a[:110]);h=h.replace(a,b)
one("Sensible 0.120","Sensible 0.121",h.count("Sensible 0.120"))
# opstillingen står 3 sekunder, og længere hvis stadion ikke er helt færdigt. Intet ufærdigt vises nogensinde
one("if(S.intro>INTRO0-1)S.vent=0;if(S.intro<=232&&!(FORB&&FORB.kl)&&(S.vent=(S.vent||0)+1)<900)return;","if(S.intro>INTRO0-1)S.vent=S.lt=0;S.lt++;if(S.intro<=232&&(FORB?!FORB.kl:(S.vent=(S.vent||0)+1)<900))return;if(S.intro<=232&&S.intro>226&&!S.fast&&S.lt<122)return;")
one("if(!FORB.kl&&S.intro>=230||IT>212){opstilling(IT,1);return}","if(!FORB.kl||IT>206){opstilling(Math.max(IT,206),1);return}")
# først forsvinder teksten, så toner det blå over i det færdige stadion
one("al=clamp((IT-188)/22,0,1),st9","al=clamp((IT-206)/8,0,1),bl=clamp((IT-188)/17,0,1),st9")
one("if(al>0){g.save();g.globalAlpha=al;forside(al);g.globalAlpha=al;","if(bl>0)forside(bl);if(al>0){g.save();g.globalAlpha=al;")
i=h.index("// baggrunden: hjemmeholdets farve til venstre");j=h.index("function draw(){FIG.nyRamme();",i)
h=h[:i]+"// helt blå baggrund\nfunction forside(al=1){g.save();g.globalAlpha=al;g.fillStyle='#1b3fae';g.fillRect(0,0,VW,VH);g.restore()}\n"+h[j:]
one("g.fillStyle='rgba(255,255,255,.1)';g.fillRect(x,y+rk*.27,200,1)","g.fillStyle='rgba(255,255,255,.16)';g.fillRect(x,y+rk*.27,200,1)")
one("IT>206){opstilling(Math.max(IT,206),1)","IT>214){opstilling(Math.max(IT,214),1)")
one("al=clamp((IT-206)/8,0,1)","al=clamp((IT-205)/8,0,1)")
# bjælken kommer kun frem, hvis det trækker ud
one("const p=S.intro>0&&FORB&&!FORB.kl?FORB.p:-1;","const p=S.intro>0&&FORB&&!FORB.kl&&performance.now()-FORB.t0>3200?FORB.p:-1;")
# joystick og knapper er væk under opstillingen
one("const bs=document.createElement('div'),kn=document.createElement('div');","const bs=document.createElement('div'),kn=document.createElement('div');bs.className=kn.className='stk';")
one("pbn.style.display=(inMatch()&&!PAUSED&&S.intro<205)?","{const b9=document.body;if(b9&&b9.classList)b9.classList.toggle('opst',mn.style.display=='none'&&S.intro>45)}pbn.style.display=(inMatch()&&!PAUSED&&S.intro<188)?")
one("#lad{position:fixed;",".opst .stk{display:none!important}#lad{position:fixed;")
# når spillernavnene er på plads, hjælper hovedtråden med at tegne, mens billedet alligevel står stille
one("function byg(ms){if(arbOk()){arbVagt();arbFordel();arbInd(3);return}arbInd(3);","function byg(ms){if(arbOk()){arbVagt();arbFordel();arbInd(3);if(!(hjaelp()&&(JOB||KOE.length&&!KOE[0][1])))return}arbInd(3);")
one("function forbTrin(ms){","const hjaelp=()=>!!FORB&&!FORB.kl&&S.intro>0&&performance.now()-FORB.t0>1500;\nfunction forbTrin(ms){")
one("ARENA.byg(4);pp();yield r.value}","ARENA.byg(hjaelp()?22:4);pp();yield r.value}")
one("{ARENA.byg(4);pp();yield arbOk()?1:0}F.p=.88;","{ARENA.byg(hjaelp()?22:4);pp();yield arbOk()?1:0}F.p=.88;")
one("while(JOB||KOE.length){if(!JOB){const[q0,s,f]=KOE.shift();","while(JOB||KOE.length){if(!JOB){if(arbOk()&&KOE[0][1])return;const[q0,s,f]=KOE.shift();")
# lille måling i pausemenuen
one("""id="pmenu">TIL HOVEDMENU</button></div>'""","""id="pmenu">TIL HOVEDMENU</button><div id="mt9" style="font-size:9px;opacity:.6;margin-top:8px"></div></div>'""")
one("F.kl=1;F.kf=performance.now();","F.kl=1;F.kf=performance.now();{const e=$('mt9');if(e)e.textContent='Stadion klar på '+((F.kf-F.t0)/1000).toFixed(1).replace('.',',')+' sek. · '+ARB.w.filter(w=>w.ok).length+' tråde'}")
i=h.index("txt('PASS',VW-150");j=h.rindex("if(TOUCH",0,i);assert i-j<1500;h=h[:j]+"if(!(S.intro>45)&&TOUCH"+h[j+8:]
open(sys.argv[2],'w').write(h)

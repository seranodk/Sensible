import sys
h=open(sys.argv[1]).read()
def one(a,b,n=1):
    global h
    c=h.count(a);assert c==n,(c,a[:110]);h=h.replace(a,b)
one("Sensible 0.118","Sensible 0.119",2)
# --- stadion tegnes i forvejen, mens man er i menuen
one("function newMatch(a,b){wxPick();","""// når holdene er valgt i menuen, begynder tegningen af stadion med det samme
let PRE=null,PREV=0;
function forhent(){clearTimeout(PREV);PREV=setTimeout(()=>{if(SEAM||mn.style.display=='none'||STEP<1)return;let L=TEAMS,a=+$('s0').value,b=+$('s1').value;if(VEN){if(!VEN.a||!VEN.b)return;L=ALLT;a=L.findIndex(t=>t[0]==VEN.a);b=L.findIndex(t=>t[0]==VEN.b)}else if(a==b)b=(b+1)%L.length;const A=L[a],B=L[b];if(!A||!B||PRE&&PRE.a==A[0]&&PRE.b==B[0]&&PRE.nat==NIGHT&&PRE.wxs==WXS)return;wxPick();const q=STAD.findIndex(z=>z.team==A[0]);SI=q>=0?q:rnd(10);TM=pickKits(A,B);PRE={a:A[0],b:B[0],si:SI,wx:WX,wxs:WXS,nat:NIGHT,it:forarb()}},220)}
function* forarb(){setSpec(STAD[SI]);yield 1;yield* sikrTurf();yield 1;yield* ARENA.start();yield 1;while(!ARENA.klar()){ARENA.byg(4);yield}}
function preTrin(ms){if(!PRE||!PRE.it)return;const t0=performance.now();for(;;){const r=PRE.it.next();if(r.done){PRE.it=null;return}if(r.value||performance.now()-t0>ms)return}}
function newMatch(a,b){const pr=PRE;PRE=null;clearTimeout(PREV);wxPick();""")
one("SI=rnd(10);{const q=","SI=rnd(10);if(pr&&!SEAM&&pr.a==TEAMS[a][0]&&pr.b==TEAMS[b][0]){SI=pr.si;if(pr.wxs==WXS)WX=pr.wx}{const q=")
one("function kitUI(){refreshSel()}","{const r9=refreshSel;refreshSel=function(){r9();forhent()}}\nfunction kitUI(){refreshSel()}")
one("lerpIn(acc/16.67);draw();lerpOut();","if(PRE&&mn.style.display!='none')preTrin(11);else{lerpIn(acc/16.67);draw();lerpOut()}")
# --- stadion toner frem, efterhånden som det tegnes
one("""F.p=Math.min(.18,F.p+.006);yield r.value}
 const n0=ARENA.rest()||1;while(!ARENA.klar()){ARENA.byg(5);F.p=.18+.7*(1-ARENA.rest()/n0);yield}
""","""F.p=Math.min(.18,F.p+.006);yield r.value}
""")
i=h.index(" til(()=>bund(st));for(let i=0;;i++)");j=h.index(" const d=document.createElement('canvas');d.width=Math.ceil(VW*RS)",i)
h=h[:i]+""" if(NIGHT){const n=document.createElement('canvas');n.width=Math.ceil(VW*RS);n.height=Math.ceil(VH*RS);const y=n.getContext('2d');y.setTransform(RS,0,0,RS,0,0);paa(y,M.z,x0,y0,()=>FIG.stadionlys());yield 1}
 const fl={c,x:x0,y:y0,w:c.width/k,h:c.height/k,z:M.z};F.fly=fl;F.ts=performance.now();yield 1;
 const n0=ARENA.rest()||1,skridt=()=>{if(!ARENA.klar())ARENA.byg(4);F.p=.18+.74*(1-ARENA.rest()/n0)};while(!ARENA.rolig()||!ARENA.bag()&&!ARENA.klar()){skridt();yield}
 // hele stadion samles usynligt og toner så frem på én gang
 til(()=>{bund(st);ARENA.felt(-1)});yield 1;for(let i=0;;i++){let m;til(()=>{m=ARENA.felt(i)});if(!m)break;if(i%4==3)yield 1}til(()=>pitch(1));yield 1;F.hel=performance.now();
 while(!ARENA.klar()){skridt();yield}
"""+h[j:]
one("if(NIGHT){paa(y,M.z,x0,y0,()=>FIG.stadionlys());yield 1}\n","\n")
one(" FLY={c,x:x0,y:y0,w:c.width/k,h:c.height/k,z:M.z};F.p=1;"," while(performance.now()-F.hel<930)yield 1;FLY=fl;F.p=1;")
one("function felt(i){if(!i&&BAG){const q=BAG.q;g.drawImage(BAG,q.x,q.y,q.w,q.h)}const q=FL[i];","const bag=()=>!!BAG;function felt(i){if(i<0){if(BAG){const q=BAG.q;g.drawImage(BAG,q.x,q.y,q.w,q.h)}return 0}const q=FL[i];")
one("return{start,rest,byg,felt,","return{start,rest,byg,felt,bag,")
one("function draw(){FIG.nyRamme();","""// set fra luften: først toner banen frem, så hele stadion
function luftBygges(F){const L=F.fly,t=performance.now(),b=F.hel?gled((t-F.hel)/900):0;setSpec(STAD[SI]||STAD[0]);g.save();paa(g,L.z,L.x,L.y,()=>{g.scale(L.z,L.z);g.translate(-L.x,-L.y);if(b<1){g.globalAlpha=gled((t-F.ts)/600);pitch(2)}if(b>0){g.globalAlpha=b;g.drawImage(L.c,L.x,L.y,L.w,L.h)}});g.restore();if(NIGHT&&b>0){g.save();g.globalAlpha=b;paa(g,L.z,L.x,L.y,()=>FIG.stadionlys());g.restore()}}
function draw(){FIG.nyRamme();""")
one("forbTrin(22);","{const F=FORB,t=performance.now();forbTrin(F&&(F.fly&&t-F.ts<650||F.hel&&t-F.hel<950)?12:27)}")
one("{forside();opstilling(IT,0);return}","{forside();if(FORB.fly)luftBygges(FORB);opstilling(IT,0);return}")
# LED-lyset nulstiller ikke gennemsigtigheden, når banen toner frem
one("W+2*MX,LEN+MT+MB)}ARENA.led();","W+2*MX,LEN+MT+MB)}if(uden==2)return;ARENA.led();")
# overgang: spillerne toner ind i stedet for at dukke op
i=h.index("const m=FORB&&FORB.kl?1-gled(");j=h.index("opstilling(IT,1)}",i);h=h[:i]+h[j:]
one("g.restore();\n if(NIGHT){FIG.stadionlys();","{const m=FM&&FLY&&FORB&&FORB.kl?1-gled((performance.now()-FORB.kf)/450):0;if(m>0){g.globalAlpha=m;g.drawImage(FLY.c,FLY.x,FLY.y,FLY.w,FLY.h);g.globalAlpha=1}}g.restore();\n if(NIGHT){FIG.stadionlys();")
one("function forside9(m){g.fillStyle='#0a1020';g.fillRect(0,0,VW,VH)}\n","")
open(sys.argv[2],'w').write(h)

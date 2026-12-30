import sys,base64
src=open('byg-t.py').read().replace("open('t.html','w').write(h)","")
exec(src)
OUT=sys.argv[1] if len(sys.argv)>1 else 'ny.html';VER=sys.argv[2] if len(sys.argv)>2 else 'Sensible 0.127'
def fra(a,b,ny,incl=False):
    global h
    assert h.count(a)==1,(h.count(a),a);i=h.index(a);j=h.index(b,i);h=h[:i]+ny+h[j+(len(b) if incl else 0):]
ff=''.join("@font-face{font-family:BC;font-weight:%s;font-style:%s;src:url(data:font/woff2;base64,%s) format('woff2')}\n"%(w[:3],w[4:],base64.b64encode(open('barlow-condensed-latin-%s.woff2'%w,'rb').read()).decode()) for w in['600-normal','800-normal','800-italic'])
one('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Press+Start+2P&display=swap">','')
fra("#menu{position:fixed;inset:0;background:radial","#pz{position:fixed",ff+open('menu.css').read())
fra("#pz{position:fixed;inset:0;background:rgba(4,9,58",".opst .stk",'')
fra("#menu{overflow-x:hidden}@supports(height:100dvh)","</style>","@supports(height:100dvh){#menu{height:100dvh;bottom:auto}}\n")
fra('<div id="menu" data-c="x">','<script>',open('menu.html').read())
fra("function forhent(){","// H er hjemmebanens","")
fra("let HK9=null;function forHurtig","function* forarb","")
fra("let STEP=0,VEN=null;","addEventListener('visibilitychange'",open('menu.js').read())
one("forHurtig();{const s9=show;show=function(id){s9(id);if(id=='pg-main')forHurtig()}}","if(typeof ITRAAD=='undefined')show('pg-main');")
# forlænget spilletid i slutspillet: næste mål vinder
one("if(S.clock>=90){S.mode='end';ball.owner=null;return}","if(S.clock>=90){if(SEAM&&SEAM.ko&&S.score[0]==S.score[1]){if(!S.fsp)S.fsp=S.cf||1}else{S.mode='end';ball.owner=null;return}}")
one("S.half=1;kickoff(0);S.intro=INTRO0;","S.half=1;S.fsp=0;kickoff(0);S.intro=INTRO0;")
one("(inp.press||inp.passP)))kickoff(S.kt);","(inp.press||inp.passP))){if(S.fsp){S.mode='end';b.owner=null}else kickoff(S.kt)}")
one(" if(S.mode=='goal'){txt('MÅÅÅL!'"," if(S.fsp&&S.mode=='play'&&S.cf-S.fsp<230){txt('FORLÆNGET SPILLETID',VW/2,300,25,'#ffe600');txt('NÆSTE MÅL VINDER',VW/2,332,18)}\n if(S.mode=='goal'){txt('MÅÅÅL!'")
one("const j=w.j.shift();if(d.id!==ARB.id){","const j=w.j.shift();if(d.g&&ARB.g&&ARB.g.tk==d.g){const t=d.a;t.lille=d.b;t.tk=d.g;t.sk=d.sk;ARB.g.t=t}else if(d.id!==ARB.id){")
one('<title>Sensible 0.123</title>','<title>%s</title>'%VER);one('Sensible 0.124</div>',VER+'</div>')
import re
open(OUT,'w').write(h);open('/tmp/s.js','w').write(re.findall(r'<script>([\s\S]*?)</script>',h)[0])
print(len(h),[w for w in["VEN","STEP","HK9","tven","'s0'","venLab","buildGrid","shirtSvg","Press Start","pg-comp","dataset.c="] if w in h])

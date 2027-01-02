import sys,base64
src=open('byg-t.py').read().replace("open('t.html','w').write(h)","")
exec(src)
OUT=sys.argv[1] if len(sys.argv)>1 else 'ny.html';VER=sys.argv[2] if len(sys.argv)>2 else 'Sensible 0.143'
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

# tilskuere: fanfarver, hjørner, vagter, flag og folk uden for
one("function pickKit(A,B)","""// tilskuerne går i klubbens egne farver. Ligner de to klubber hinanden, viser udefansene den trøje, holdet spiller i
function fanF(t){const f=n=>{const k=(KITS[TM[n][0]]||[])[0]||TM[n].slice(1),e=k[5]&&k[5].fc;return e||[k[0],k[2]&&k[2]!=k[0]&&/^[vhlcax]$/.test(k[4])?k[2]:k[1]]};const h=(STAD[SI]||STAD[0]).team==TM[1][0]&&TM[0][0]!=TM[1][0]?1:0,a=f(t);return t!=h&&farveD(a[0],f(h)[0])<34?[TM[t][1],TM[t][2]]:a}
function pickKit(A,B)""")
one("const c1=TM[tm][1],c2=TM[tm][2]==c1?'#ffffff':TM[tm][2],q=R()","const [c1,c9]=fanF(tm),c2=c9==c1?'#ffffff':c9,q=R()")
# udeafsnittet fortsætter om hjørnet, når det går helt ud til enden af siden
one("q=(l-a)/(b-a);for(const z of av)if(AK[z[0]]==k&&q>=z[1]","q0=(l-a)/(b-a);if(k>1&&(q0<0||q0>1))return iUde(q0<0?0:1,k==2?BY0-1:BY1+1,c==null?null:c);const q=Math.max(0,Math.min(1,q0));for(const z of av)if(AK[z[0]]==k&&q>=z[1]")
# runde stadions: to udeafsnit, der mødes i et hjørne, er ét afsnit
one("const u=av.some(z=>skaalZ(z,k,q,c)),e=.009;if(u!=av.some(z=>skaalZ(z,k,q-e,c))||u!=av.some(z=>skaalZ(z,k,q+e,c)))","const UZ=(k,q)=>{if(q<0||q>1){[k,q]=k<2?[q<0?2:3,k]:[q<0?0:1,k-2]}return av.some(z=>skaalZ(z,k,q,c))},u=UZ(k,q),e=.009;if(u!=UZ(k,q-e)||u!=UZ(k,q+e))")
one("let ud=iUde(k,l),zo=iZone(SPC.fan,k,l)","let ud=iUde(k,l,c),zo=iZone(SPC.fan,k,l)")
one("ud=av.some(z=>skaalZ(z,kk,qq));zo=","ud=av.some(z=>skaalZ(z,kk,qq,c));zo=")
# folk uden for stadion går kun på fortovet, ikke på hustagene
one("if(p[0]<r.x-6||p[0]>r.x+r.w+6||p[1]<r.y-6||p[1]>r.y+r.h+6)continue;g.fillStyle='rgba(0,0,0,.3)';g.beginPath();g.ellipse(p[0]+1.6","if(p[0]<r.x-6||p[0]>r.x+r.w+6||p[1]<r.y-6||p[1]>r.y+r.h+6)continue;if(!sp0&&g.isPointInStroke&&g.getTransform){const M=g.getTransform();g.beginPath();olV(UD);g.lineWidth=62;if(M&&!g.isPointInStroke(M.a*p[0]+M.e,M.d*p[1]+M.f))continue}g.fillStyle='rgba(0,0,0,.3)';g.beginPath();g.ellipse(p[0]+1.6")
exec(open("hold.py").read())
exec(open("loeft.py").read())
exec(open("spil.py").read())
exec(open("jubel.py").read())
exec(open("greb.py").read())
exec(open("skilt.py").read())
exec(open("tv.py").read())
exec(open("spil2.py").read())
exec(open("panel.py").read())
exec(open("tv2.py").read())
exec(open("ro.py").read())
exec(open("udspark.py").read())
exec(open("frilob.py").read())
exec(open("tal.py").read())
exec(open("forsvar.py").read())
exec(open("takl.py").read())
exec(open("trae.py").read())
one('<title>Sensible 0.123</title>','<title>%s</title>'%VER);one('Sensible 0.124</div>',VER+'</div>')
import re
open(OUT,'w').write(h);open('/tmp/s.js','w').write(re.findall(r'<script>([\s\S]*?)</script>',h)[0])
print(len(h),[w for w in["VEN","STEP","HK9","tven","'s0'","venLab","buildGrid","shirtSvg","Press Start","pg-comp","dataset.c="] if w in h])

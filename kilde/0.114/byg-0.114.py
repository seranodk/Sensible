# Bygger Sensible 0.114 ud fra 0.113: python3 byg-0.114.py ind.html ud.html
import re,sys
import data
h=open(sys.argv[1]).read()
def one(a,b,n=1):
    global h
    assert h.count(a)==n,(h.count(a),a[:90]);h=h.replace(a,b)
one('Sensible 0.113','Sensible 0.114',2)
PL=[a[0].replace("'","\\'") for a in data.ALLE[:20]]
# 1) design af alle 35 stadions
i=h.index('const SPEC={')+len('const SPEC={');j=h.index('\n// d er her tribunens',i)
h=h[:i]+'\n'+',\n'.join(data.SPJ)+','+h[j:]
k=h.index("'Tottenham Hotspur':{d:[1,1,1.25,.9]");e=h.index('}};',k)
h=h[:k].rstrip().rstrip(',')+'};'+h[e+3:]
# 2) lysmaster
i=h.index("'Arsenal':{k:'r',L:15");e=h.index('};\nfunction lysKilder',i)
h=h[:i]+',\n'.join(data.LYJ)+h[e:]
# 3) stadionliste i stedet for PLX
i=h.index('const PLX={');e=h.index('for(const q of STAD){const x=PLX',i);e2=h.index('\n',e)
h=h[:i]+"const STN=["+',\n'.join(data.SLJ)+"];\nfor(const[team,n,tn,cap,away]of STN){let q=STAD.find(z=>z.team==team);if(!q)STAD.push(q={team,base:'#222',cm:'m',r:.5,rf:Object.assign({},RF0)});Object.assign(q,{n,tn,cap,away,bowl:1,D:100,sp:null})}"+h[e2:]
# neutrale navne til hold uden eget stadion
for a,b in(("n:'Anfield'","n:'Nationalstadion'"),("n:'Allianz Arena'","n:'City Arena'"),("n:'Westfalenstadion'","n:'Stadion Vest'"),("n:'Olympiastadion'","n:'Olympisk Stadion'"),("n:'Santiago Bernab\\u00e9u'","n:'Kongestadion'"),("n:'Camp Nou'","n:'Stadion Syd'"),("n:'Old Trafford'","n:'Gamle Stadion'"),("n:'Mestalla'","n:'Byens Stadion'"),("n:'Etihad'","n:'Arena Øst'"),("n:'Tottenham Stadium'","n:'Arena Nord'")):one('{'+a+',base','{'+b+',base')
# 4) tre synlige ringe, tomme ringe, udeafsnit i én ring, blandede sæder
one("const etager=(k)=>(SPC.tr[k]>=3?[.44,.86]","const etager=(k)=>(SPC.tr[k]>=4?[.32,.62]:SPC.tr[k]>=3?[.44,.86]")
one("function iUde(k,l){","function iUde(k,l,c){")
one("if(AK[z[0]]==k&&q>=z[1]&&q<=z[2])return true;return false}","if(AK[z[0]]==k&&q>=z[1]&&q<=z[2]&&(c==null||!z[3]||(z[3]=='n')==(c<etager(k)[0])))return true;return false}")
one("const u=iUde(k,l);if(u!=iUde(k,l-9)||u!=iUde(k,l+9))","if(sp.tom&&c>dp*sp.tom)continue;const u=iUde(k,l,c);if(u!=iUde(k,l-9,c)||u!=iUde(k,l+9,c))")
one("{g.fillStyle=dk(seat,.5);g.fillRect(x-3.3,y-3.4,6.6,5.6);g.fillStyle=dk(seat,.92)","{const sf=Array.isArray(seat)?seat[Math.floor(u3*seat.length)]:seat;g.fillStyle=dk(sf,.5);g.fillRect(x-3.3,y-3.4,6.6,5.6);g.fillStyle=dk(sf,.92)")
# 5) vand og jernbane ved siden af, bygninger af flere slags
one(" yield* omgiv(r,sp.om||'by');"," yield* omgiv(r,sp.om||'by');for(const n of['vand','rail'])if(sp[n])strimmel(n,AK[sp[n]]);")
one("function* tag(st){","""function strimmel(n,k){const q=side(k),a=q.dp+15,R=(l0,l1,c0,c1,col)=>{const p=q.XY(l0,c0),e=q.XY(l1,c1);g.fillStyle=col;g.fillRect(Math.min(p[0],e[0]),Math.min(p[1],e[1]),Math.abs(e[0]-p[0]),Math.abs(e[1]-p[1]))},A=-500,B9=1900,z=n=='vand'?170:44;
 if(n=='vand'){R(A,B9,a-5,a,'#cfd3d8');R(A,B9,a,a+z,'#27607f');const s=rs(77);for(let i=0;i<900;i++){const l=A+s()*(B9-A),c=a+3+s()*z;R(l,l+8+s()*20,c,c+1.1,s()<.5?'rgba(190,228,245,.35)':'rgba(6,30,52,.3)')}R(A,B9,a,a+3,'rgba(0,10,25,.35)')}
 else{R(A,B9,a-4,a+z,'#6d675f');for(const t of[4,24]){for(let l=A;l<B9;l+=7)R(l,l+3,a+t-2,a+t+13,'#4a3f36');R(A,B9,a+t+1,a+t+2.4,'#c3c9d1');R(A,B9,a+t+8.6,a+t+10,'#c3c9d1')}}}
// oppustede tage, kabler, fri stålkonstruktion og betonribber
function* pynt(ci,ud){const sp=SPC;
 if(sp.ribben){g.save();g.beginPath();olV(DP.map(v=>v+16));olV(DP.map(v=>v+2));g.fillStyle=sp.ribben;g.fill('evenodd');g.strokeStyle='rgba(0,0,0,.4)';g.lineWidth=2.4;sideRibs(0,0,13,DP.map(v=>v+2),DP.map(v=>v+16));g.strokeStyle='rgba(255,255,255,.5)';g.lineWidth=1.4;g.beginPath();olV(DP.map(v=>v+2));g.stroke();g.restore();yield}
 if(sp.gitter){const a=DP.map(v=>v*.74),b=DP.map(v=>v+6),m=DP.map(v=>v*.87);g.save();g.translate(3,4);g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=3;sideRibs(0,0,40,a,b);g.restore();g.strokeStyle=sp.gitter;g.lineWidth=3;sideRibs(0,0,40,a,b);for(const v of[a,m,b]){g.lineWidth=v==m?1.6:3.4;g.beginPath();olV(v);g.stroke()}yield}
 if(sp.kab){const o=DP.map(v=>v+2),m=(x,y,dx,dy,a,b)=>{const L=b-a;g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=1.4;for(const s of[0,1]){g.beginPath();for(const w of[-46,0,46]){g.moveTo(x+(s?0:2),y+(s?0:3));g.lineTo(x+dx*L+(dx?0:w)+(s?0:2),y+dy*L+(dy?0:w)+(s?0:3))}g.stroke();g.strokeStyle=sp.kab;g.lineWidth=1.3}g.fillStyle='rgba(0,0,0,.4)';g.beginPath();g.arc(x+2,y+3,6,0,7);g.fill();g.fillStyle=sp.kab;g.beginPath();g.arc(x,y,5.5,0,7);g.fill();g.fillStyle='rgba(0,0,0,.25)';g.beginPath();g.arc(x+1,y+1,2.4,0,7);g.fill()};
  for(let i=0;i<8;i++){const y=BY0+(BY1-BY0)*(i+.5)/8;m(BX0-o[0]*.8,y,1,0,ci[0],o[0]*.8);m(BX1+o[1]*.8,y,-1,0,ci[1],o[1]*.8)}for(let i=0;i<6;i++){const x=BX0+(BX1-BX0)*(i+.5)/6;m(x,BY0-o[2]*.8,0,1,ci[2],o[2]*.8);m(x,BY1+o[3]*.8,0,-1,ci[3],o[3]*.8)}yield}}
function ting(b){const p=b.f(DP),[x,y]=p,ci=(a,c,r,f)=>{g.fillStyle=f;g.beginPath();g.arc(a,c,r,0,7);g.fill()};
 if(b.t=='taarn'){const r=b.r;for(let i=0;i<5;i++)ci(x+2+i*2.4,y+3+i*2.6,r,'rgba(0,0,8,.12)');ci(x,y,r,'#b9bdc4');for(let q=r-3;q>4;q-=4){g.strokeStyle=(r-q)%8<4?'rgba(60,66,78,.55)':'rgba(255,255,255,.5)';g.lineWidth=1.6;g.beginPath();g.arc(x,y,q,0,7);g.stroke()}const G=g.createLinearGradient(x-r,y-r,x+r,y+r);G.addColorStop(0,'rgba(255,255,255,.35)');G.addColorStop(1,'rgba(0,0,0,.35)');ci(x,y,r,G);if(b.c){ci(x,y,r*.42,b.c);ci(x-r*.1,y-r*.1,r*.18,'rgba(255,255,255,.35)')}}
 else if(b.t=='pylon'){const dx=p[2],dy=p[3];g.lineWidth=2;for(const s of[0,1]){g.strokeStyle=s?'#ffe100':'rgba(0,0,0,.35)';const o=s?0:3;g.beginPath();for(const w of[-34,-12,12,34]){g.moveTo(x+o,y+o);g.lineTo(x+dx*70+(dx?0:w)+o,y+dy*70+(dy?0:w)+o)}g.stroke()}ci(x+4,y+5,11,'rgba(0,0,0,.35)');ci(x,y,10,'#ffe100');ci(x,y,5.5,'#c9a800');ci(x-2,y-2,2,'#fff7b0')}
 else if(b.t=='kran'){const L=p[2];g.save();g.translate(x,y);g.rotate(b.v==null?.7:b.v);for(const s of[0,1]){const o=s?0:6;g.strokeStyle=s?'#f2b705':'rgba(0,0,0,.35)';g.lineWidth=1.7;g.beginPath();g.moveTo(-L*.32+o,-3.5+o);g.lineTo(L+o,-3.5+o);g.moveTo(-L*.32+o,3.5+o);g.lineTo(L+o,3.5+o);for(let i=-L*.32;i<L-6;i+=9){g.moveTo(i+o,-3.5+o);g.lineTo(i+4.5+o,3.5+o);g.lineTo(i+9+o,-3.5+o)}g.stroke()}g.fillStyle='#59616e';g.fillRect(-L*.34,-7,14,14);g.fillStyle='#f2b705';g.fillRect(-6,-6,12,12);g.fillStyle='#23262d';g.fillRect(-2.5,-2.5,5,5);g.restore()}
 else if(b.t=='hane'){ci(x+4,y+6,13,'rgba(0,0,0,.35)');ci(x,y,13,'#f4f6f8');g.fillStyle='#d9a515';g.beginPath();g.ellipse(x,y+1,6.4,4.4,-.3,0,7);g.fill();g.beginPath();g.moveTo(x-4,y);g.lineTo(x-12,y-7);g.lineTo(x-9,y+3);g.fill();ci(x+6,y-4.6,2.8,'#e8bb35');g.fillStyle='#c4161f';g.fillRect(x+5,y-9,3,2.4)}
 else{const[,,w,h2]=p;for(let i=0;i<5;i++){g.fillStyle='rgba(0,0,8,.1)';g.fillRect(x+2+i*2,y+2+i*2,w,h2)}g.fillStyle='#a5452f';g.fillRect(x,y,w,h2);g.fillStyle='#7c3426';g.fillRect(x,y+h2/2,w,h2/2);g.fillStyle='rgba(0,0,0,.18)';for(let i=4;i<w;i+=5)g.fillRect(x+i,y,.9,h2);g.fillStyle='#e6d9c4';g.fillRect(x,y+h2/2-1.2,w,2.4);g.fillStyle='#8b4a3a';for(const u of[.2,.75]){g.fillRect(x+w*u,y+h2*.3,7,9);g.fillStyle='#d9cdb8';g.fillRect(x+w*u,y+h2*.3,7,2);g.fillStyle='#8b4a3a'}
  g.fillStyle='#f4f1ea';g.fillRect(x+w-3,y+3,13,h2+4);g.fillStyle='#6a5a49';g.fillRect(x+w-1,y+5,9,h2);g.fillStyle='#fff';for(let i=5;i<h2+4;i+=5)g.fillRect(x+w+7,y+i,3,1.6)}}
function* tag(st){""")
one("yield;yield* tag(st);yield* bygn(st,r)}","yield;if(sp.ribben||sp.gitter)yield* pynt([],[]);yield* tag(st);yield* bygn(st,r)}")
one("if(!har.some(v=>v))return;","if(!har.some(v=>v))return;const K9=SPC.kab;")
one("g.beginPath();fo();g.stroke()}g.restore()}}\n// særlige bygninger","g.beginPath();fo();g.stroke()}g.restore()}\n if(K9){const S9=SPC;SPC=Object.assign({},S9,{ribben:0,gitter:0});try{for(const _ of pynt(ci,ud));}finally{SPC=S9}yield}}\n// særlige bygninger")
one("const sp=SPC.sp||64;g.strokeStyle='rgba(25,32,48,.35)'","""if(SPC.pude){for(const s of[0,1]){g.strokeStyle=s?'rgba(255,255,255,.95)':'rgba(70,82,104,.42)';g.lineWidth=s?1.5:3.6;g.beginPath();for(let u=-1700;u<2900;u+=44){g.moveTo(u-(s?1:0),-400);g.lineTo(u+1100,1800);g.moveTo(u-(s?1:0),-400);g.lineTo(u-1100,1800)}g.stroke()}yield}
 const sp=SPC.sp||64;g.strokeStyle='rgba(25,32,48,.35)'""")
one("function* bygn(st,r){for(const b of SPC.by||[]){const","function* bygn(st,r){for(const b of SPC.by||[]){if(b.t){const p=b.f(DP);if(p[0]>r.x+r.w+160||p[0]<r.x-160||p[1]>r.y+r.h+160||p[1]<r.y-160)continue;ting(b);yield;continue}const")
# 6) lukkede hjørner får én samling på tværs, og San Siro sine røde dragere
one("if(!SPC.cn[k])return;for(const th of[.5,1.05])","if(!SPC.cn[k])return;if(SPC.cn[k]==1){ln(cx+sx*a[ix],cy+sy*a[iy],cx+sx*b[ix],cy+sy*b[iy]);return}for(const th of[.5,1.05])")
one("g.strokeStyle='#eef1f5';g.lineWidth=3.2;sideRibs(0,0,sp,ci,ud)","g.strokeStyle=SPC.dr||'#eef1f5';g.lineWidth=SPC.dr?7:3.2;sideRibs(0,0,sp,ci,ud)")
# 7) kameraet må se lidt længere ud, hvor der er vand eller jernbane ved siden af
import re as _r
n0=h.count('DP[0]+26')+h.count('DP[1]+26')+h.count('DP[2]+34');assert n0==3,n0
h=h.replace('DP[0]+26','DP[0]+UDS(0,26)').replace('DP[1]+26','DP[1]+UDS(1,26)').replace('DP[2]+34','DP[2]+UDS(2,34)')
one("function olV(dv){","const UDS=(k,n)=>{const q=['left','right','top','bottom'][k];return SPC&&(SPC.vand==q||SPC.rail==q)?54:n};\nfunction olV(dv){")
# 8) banneret følger udeholdets fans op i den øvre ring
one("p=XY(m,5);g.save();g.translate(p[0],p[1]);if(vert)g.rotate(k?Math.PI/2:-Math.PI/2);g.fillStyle='rgba(0,0,0,.35)'","p=XY(m,z[3]=='o'&&fr.length?fr[0]+3:5);g.save();g.translate(p[0],p[1]);if(vert)g.rotate(k?Math.PI/2:-Math.PI/2);g.fillStyle='rgba(0,0,0,.35)'")
open(sys.argv[2],'w').write(h)

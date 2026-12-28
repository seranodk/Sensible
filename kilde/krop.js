// Spiller med rigtige led i 3D (frem, side, op), drejet efter løberetning og set med spillets kamera
var D2R=Math.PI/180;
function cr(a,b,c,d,q){return .5*((2*b)+(-a+c)*q+(2*a-5*b+4*c-d)*q*q+(-a+3*b-3*c+d)*q*q*q)}
function key(K,t){t=((t%1)+1)%1;const n=K.length;let i=0;while(i<n-1&&K[i+1][0]<=t)i++;const G=k=>K[(k+n)%n],t0=K[i][0],t1=i<n-1?K[i+1][0]:K[0][0]+1,q=(t-t0)/(t1-t0);return K[i].slice(1).map((v,j)=>cr(G(i-1)[j+1],v,G(i+1)[j+1],G(i+2)[j+1],q))}
// [fase, fod frem/tilbage, ankel over jorden, fodvinkel]  0=landing. Foden kører jævnt bagud, mens den har kontakt
var FOD=[[0,3.35,0,10],[.08,1.72,0,0],[.16,.09,0,0],[.24,-1.54,.02,-3],[.31,-2.97,.42,-22],[.37,-4.15,1.35,-50],[.46,-4.75,3.5,-80],[.56,-3.35,5.0,-78],[.67,-.2,4.5,-46],[.77,2.9,3.2,-14],[.87,4.5,1.7,6],[.945,4.2,.55,14]],SKR=20.4;
function ik(x,z){const A=4.7,B2=4.6,d=Math.min(A+B2-.02,Math.hypot(x,z)),kn=Math.PI-Math.acos(clamp((A*A+B2*B2-d*d)/(2*A*B2),-1,1)),h=Math.atan2(x,-z)+Math.acos(clamp((A*A+d*d-B2*B2)/(2*A*d),-1,1));return[h/D2R,kn/D2R]}
function runPose(t,am){const H=10.55-.72*am+.17*am*Math.cos((t*2-.86)*2*Math.PI),leg=u=>{const f=key(FOD,u),[h,kn]=ik(f[0]*am+(1-am)*.15,-(H-1.4-Math.max(0,f[1])*am)),p=f[2]*am;return{h,k:kn,a:p-(h-kn),ab:2}},s=Math.sin((t+.1)*2*Math.PI)*am,R=leg(t),L=leg(t+.5);
 return{L,R,H,aL:{s:s*44+4*am,e:14+72*am+s*10,ab:9},aR:{s:-s*44+4*am,e:14+72*am-s*10,ab:9},ln:7*am,tw:s*9,sd:0,up:0}}
var KICK=[
 {n:'Tilløb',L:{h:38,k:18,a:0,ab:3},R:{h:-16,k:55,a:-20,ab:5},aL:{s:-20,e:35,ab:55},aR:{s:35,e:60,ab:18},ln:3,tw:-8,sd:-4,up:.8},
 {n:'Støtteben ned, ben tilbage',L:{h:30,k:26,a:0,ab:8},R:{h:-28,k:98,a:-30,ab:12},aL:{s:-42,e:18,ab:82},aR:{s:38,e:55,ab:22},ln:-4,tw:-26,sd:-11},
 {n:'Knæet fører',L:{h:24,k:34,a:0,ab:8},R:{h:10,k:88,a:-35,ab:12},aL:{s:-10,e:15,ab:84},aR:{s:5,e:45,ab:28},ln:4,tw:-8,sd:-11},
 {n:'Kontakt',L:{h:17,k:32,a:0,ab:8},R:{h:22,k:24,a:-30,ab:8},aL:{s:25,e:18,ab:70},aR:{s:-25,e:35,ab:30},ln:8,tw:10,sd:-10},
 {n:'Sving igennem',L:{h:0,k:10,a:-14,ab:6},R:{h:80,k:12,a:-30,ab:-10},aL:{s:62,e:35,ab:30},aR:{s:-48,e:25,ab:28},ln:6,tw:28,sd:-7,up:.4}];
var PASS=[
 {n:'Ben tilbage',L:{h:20,k:24,a:0,ab:6},R:{h:-20,k:50,a:0,ab:12,ro:60},aL:{s:-15,e:25,ab:48},aR:{s:22,e:45,ab:18},ln:4,tw:-10,sd:-6},
 {n:'Kontakt med indersiden',L:{h:10,k:26,a:0,ab:6},R:{h:20,k:16,a:10,ab:10,ro:88},aL:{s:10,e:25,ab:46},aR:{s:-10,e:35,ab:22},ln:5,tw:2,sd:-6},
 {n:'Kort eftersving',L:{h:2,k:16,a:0,ab:6},R:{h:42,k:12,a:10,ab:4,ro:80},aL:{s:25,e:30,ab:32},aR:{s:-24,e:30,ab:20},ln:5,tw:10,sd:-5}];
function shade(c,f){if(c[0]=='r')return'rgb('+c.match(/\d+/g).map(v=>Math.min(255,Math.round(v*f))).join(',')+')';const h=c.length==4?'#'+c[1]+c[1]+c[2]+c[2]+c[3]+c[3]:c;return'rgb('+[1,3,5].map(i=>Math.min(255,Math.round(parseInt(h.slice(i,i+2),16)*f))).join(',')+')'}
var SHC={};function sh(c,f){const k=c+f;return SHC[k]||(SHC[k]=shade(c,f))}
function krop(g,x,y,th,o,C,k,noSh){const ct=Math.cos(th),st=Math.sin(th),TH=4.7,SH=4.6,FT=2.1,TO=6.6,UA=3.3,FA=3.1;
 const leg=(l,s)=>{const h=l.h*D2R,ab=(l.ab||0)*D2R,kn=l.k*D2R,hp=[0,s*1.12,0],t1=h,t2=h-kn,cs=Math.cos(ab),sn=Math.sin(ab);
  const K=[hp[0]+Math.sin(t1)*TH,hp[1]+s*sn*Math.cos(t1)*TH,-Math.cos(t1)*cs*TH],A=[K[0]+Math.sin(t2)*SH,K[1]+s*sn*.8*Math.cos(t2)*SH,K[2]-Math.cos(t2)*cs*SH],t3=t2+(l.a||0)*D2R,ro=(l.ro||0)*D2R;
  const f=[Math.cos(t3)*Math.cos(ro),s*Math.sin(ro),Math.sin(t3)*Math.cos(ro)],n=[-Math.sin(t3),0,Math.cos(t3)],w=[f[1]*n[2]-f[2]*n[1],f[2]*n[0]-f[0]*n[2],f[0]*n[1]-f[1]*n[0]],P=(a,c,b)=>A.map((v,i)=>v+f[i]*a+n[i]*c+w[i]*(b||0));return{hp,K,A,P,s,low:Math.min(P(-.9,-1.1)[2],P(2.4,-1.1)[2])}};
 const L=leg(o.L,-1),R=leg(o.R,1),low=Math.min(L.low,R.low,L.K[2]-1,R.K[2]-1),H=o.H!=null?o.H:-low+.3+(o.up||0),ln=o.ln*D2R,sd=o.sd*D2R,tw=o.tw*D2R;
 const up=(a,b,c)=>{const z=c,a1=a*Math.cos(ln)+z*Math.sin(ln),z1=z*Math.cos(ln)-a*Math.sin(ln);return[a1,b*Math.cos(sd)+z1*Math.sin(sd),z1*Math.cos(sd)-b*Math.sin(sd)]};
 const arm=(q,s)=>{const b0=s*2.9,S=[-Math.sin(tw)*b0,Math.cos(tw)*b0,TO-.75],f=q.s*D2R+tw*s*-.4,ab=q.ab*D2R,e=q.e*D2R,d=(an,l)=>[Math.sin(an)*Math.cos(ab)*l,s*Math.sin(ab)*l,-Math.cos(an)*Math.cos(ab)*l],u=d(f,UA),E=S.map((v,i)=>v+u[i]),w=d(f+e,FA),W2=E.map((v,i)=>v+w[i]);return[S,E,W2].map(v=>up(...v))};
 const AL=arm(o.aL,-1),AR=arm(o.aR,1),hd=up(.5,0,TO+3.4),sL=up(Math.sin(tw)*3,-Math.cos(tw)*3,TO),sR=up(-Math.sin(tw)*3,Math.cos(tw)*3,TO);
 const pr=p=>[x+(p[0]*ct-p[1]*st)*k,y+(p[0]*st+p[1]*ct)*.5*k-(p[2]+H)*k*.93],dp=p=>p[0]*st+p[1]*ct;
 const seg=(a,b,w,c)=>{const p=pr(a),q=pr(b);g.strokeStyle=c;g.lineWidth=w*k;g.lineCap='round';g.beginPath();g.moveTo(p[0],p[1]);g.lineTo(q[0],q[1]);g.stroke()},mid=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
 if(!noSh){g.fillStyle='rgba(0,0,0,.28)';g.beginPath();g.ellipse(x+1.5*k,y+.4*k,6*k,2.5*k,0,0,7);g.fill()}
 const hul=pts=>{const P=pts.slice().sort((p,q)=>p[0]-q[0]||p[1]-q[1]),c3=(o,a,b)=>(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]),h=[];for(const pass of[P,P.slice().reverse()]){const l=[];for(const p of pass){while(l.length>1&&c3(l[l.length-2],l[l.length-1],p)<=0)l.pop();l.push(p)}l.pop();h.push(...l)}return h},
  poly=(pts,c,lw)=>{const h=hul(pts);g.fillStyle=g.strokeStyle=c;g.lineJoin='round';g.lineWidth=lw*k;g.beginPath();h.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.closePath();g.fill();g.stroke()},
  tap=(a,b,w1,w2,c)=>{const p=pr(a),q=pr(b),dx=q[0]-p[0],dy=q[1]-p[1],m=Math.hypot(dx,dy)||1,nx=-dy/m,ny=dx/m,A1=w1*k/2,B1=w2*k/2;const sg=(nx*-.6+ny*-.8)>0?1:-1,lm=Math.max(A1,B1);if(k>3||1){const gr=g.createLinearGradient(p[0]+nx*lm*sg,p[1]+ny*lm*sg,p[0]-nx*lm*sg,p[1]-ny*lm*sg);gr.addColorStop(0,sh(c,1.1));gr.addColorStop(.45,c);gr.addColorStop(1,sh(c,.68));g.fillStyle=gr}g.beginPath();g.moveTo(p[0]+nx*A1,p[1]+ny*A1);g.lineTo(q[0]+nx*B1,q[1]+ny*B1);g.arc(q[0],q[1],B1,Math.atan2(ny,nx),Math.atan2(-ny,-nx),true);g.lineTo(p[0]-nx*A1,p[1]-ny*A1);g.arc(p[0],p[1],A1,Math.atan2(-ny,-nx),Math.atan2(ny,nx),true);g.fill()},
  boot=(l,f)=>{const b=C.bt||BOOT[0],P=l.P,pts=(L,h)=>{const o=[];for(const[a,c,w]of L)for(const z of[-w,w])o.push(pr(P(a,c,z)));return o};
   // knopper under sålen
   g.fillStyle=sh(b.st,f);for(const[a,z]of[[-.7,-.35],[-.7,.35],[1.1,-.45],[1.1,.45],[1.95,-.35],[1.95,.35]]){const q=pr(P(a,-1.38,z)),m=pr(P(a,-1.1,z));g.lineWidth=.34*k;g.strokeStyle=sh(b.st,f);g.lineCap='butt';g.beginPath();g.moveTo(...m);g.lineTo(...q);g.stroke()}
   const wd=a=>a<-.6?.5:a<1.6?.5+.24*(a+.6)/2.2:Math.max(.2,.74-(a-1.6)*.42),ext=(pf,c,lw)=>{const A1=pf.map(q=>pr(P(q[0],q[1],-wd(q[0])))),B1=pf.map(q=>pr(P(q[0],q[1],wd(q[0])))),n=pf.length;g.fillStyle=g.strokeStyle=c;g.lineJoin='round';g.lineWidth=lw*k;const F=q=>{g.beginPath();q.forEach((z,i)=>i?g.lineTo(...z):g.moveTo(...z));g.closePath();g.fill();g.stroke()};F(A1);F(B1);for(let i=0;i<n;i++){const m=(i+1)%n;F([A1[i],A1[m],B1[m],B1[i]])}},
    smo=(pf,n)=>{const o=[],N=pf.length;for(let i=0;i<N;i++)for(let q=0;q<n;q++)o.push([0,1].map(z=>cr(pf[(i+N-1)%N][z],pf[i][z],pf[(i+1)%N][z],pf[(i+2)%N][z],q/n)));return o},q3=k>6?4:2;
   ext(smo([[-1,-.9],[-1.02,-1.1],[0,-1.06],[.5,-.99],[1.6,-1.14],[2.45,-1.1],[2.82,-.88],[2.3,-.94],[.6,-.86]],q3),sh(b.so,f),.1);
   if(b.hi)ext([[-.78,.2],[-.7,1.05],[.42,1.2],[.6,.2]],sh(b.c2,f),.1);
   ext(smo([[-1,-.95],[-1.14,-.5],[-1,-.08],[-.95,.34],[-.6,.42],[-.05,.18],[.5,.42],[.95,.06],[1.45,-.26],[2.05,-.46],[2.55,-.62],[2.8,-.85],[2.5,-1],[1.4,-.98],[.4,-.9]],q3),sh(b.c,f),.08);
   if(b.m==0)ext(smo([[-1,-.93],[-1.12,-.5],[-.99,-.08],[-.7,-.05],[-.35,-.5],[-.2,-.9]],q3),sh(b.c2,f),.06);
   if(b.m==1)ext([[.62,.26],[1.12,-.06],[.62,-.9],[.05,-.88]],sh(b.c2,f),.05);
   if(b.m==1||b.m==3)ext(smo([[2.1,-.5],[2.55,-.63],[2.79,-.85],[2.5,-.99],[1.95,-.98],[1.9,-.75]],q3),sh(b.c2,f),.05);
   const side=dp(P(0,0,1))-dp(P(0,0,-1))>0?1:-1,z=.6,L3=(q,w,c)=>{g.strokeStyle=sh(c,f);g.lineWidth=w*k;g.lineCap='round';g.lineJoin='round';g.beginPath();q.forEach((z,i)=>{const e=pr(P(z[0],z[1],z[2]*side));i?g.lineTo(...e):g.moveTo(...e)});g.stroke()};
   if(b.m==2)L3([[-.8,-.1,.45],[-.05,-.62,.5],[.45,-.28,.55],[1.25,-.78,z],[1.9,-.6,.52]],.22,b.c2);
   if(b.m==3)for(let i=0;i<5;i++)L3([[-.6+i*.46,-.35-i*.04,.55],[-.6+i*.46+.01,-.35-i*.04,.55]],.34-i*.045,b.c2);
   if(b.m==0)L3([[-.1,-.72,.52],[1,-.62,z],[1.9,-.78,.5]],.13,b.c2);
   L3([[.75,-.08,.42],[1.4,-.42,.5]],.09,'#ffffff');
   for(const a of[.72,1,1.28,1.56])L3([[a,.3-(a-.5)*.62,-.28*side],[a+.05,.2-(a-.5)*.62,.3*side]],.12,b.la)};
  const J=[];const bC=(a,b,c)=>{const q=clamp((c+1.5)/3.5,0,1),z=c,a1=a*Math.cos(ln*q)+Math.max(0,z)*Math.sin(ln*q)+Math.min(0,z)*Math.sin(ln*q)*.3,z1=z*Math.cos(ln*q)-a*Math.sin(ln*q)*q;return[a1,b*Math.cos(sd*q)+z1*Math.sin(sd*q)*q,z1*Math.cos(sd*q)-b*Math.sin(sd*q)*q]},
  ring=(ra,rb,z,t,f)=>{const o=[],n=k>6?22:12;for(let i=0;i<n;i++){const u=i/n*6.2832;let a=Math.cos(u)*ra,b=Math.sin(u)*rb;if(f)[a,b]=f(a,b);const c=Math.cos(t),s=Math.sin(t);o.push(pr(bC(a*c-b*s,a*s+b*c,z)))}return o},
  skal=(Rr,c0,c1,c2)=>{g.beginPath();for(let i=0;i<Rr.length-1;i++){const h=hul(Rr[i].concat(Rr[i+1]));let A=0;h.forEach((p,m)=>{const q=h[(m+1)%h.length];A+=p[0]*q[1]-q[0]*p[1]});if(A<0)h.reverse();h.forEach((p,m)=>m?g.lineTo(...p):g.moveTo(...p));g.closePath()}const xs=Rr.flat().map(p=>p[0]),x0=Math.min(...xs),x1=Math.max(...xs),gr=g.createLinearGradient(x0,0,x1,0);gr.addColorStop(0,c1);gr.addColorStop(.32,c0);gr.addColorStop(1,c2);g.fillStyle=gr;g.fill('nonzero')},
  klud=(a,b,w1,w2,c)=>{const p=pr(a),q=pr(b),dx=q[0]-p[0],dy=q[1]-p[1],m=Math.hypot(dx,dy)||1,ux=dx/m,uy=dy/m,nx=-uy,ny=ux,A1=w1*k/2,B1=w2*k/2,sg=(nx*-.6+ny*-.8)>0?1:-1,gr=g.createLinearGradient(p[0]+nx*B1*sg,p[1]+ny*B1*sg,p[0]-nx*B1*sg,p[1]-ny*B1*sg);gr.addColorStop(0,sh(c,1.06));gr.addColorStop(.5,c);gr.addColorStop(1,sh(c,.74));g.fillStyle=gr;g.beginPath();g.arc(p[0],p[1],A1,0,7);g.fill();g.beginPath();g.moveTo(p[0]+nx*A1,p[1]+ny*A1);g.lineTo(q[0]+nx*B1,q[1]+ny*B1);g.quadraticCurveTo(q[0]+ux*w2*k*.13,q[1]+uy*w2*k*.13,q[0]-nx*B1,q[1]-ny*B1);g.lineTo(p[0]-nx*A1,p[1]-ny*A1);g.fill();if(k>6){g.strokeStyle='rgba(0,0,0,.16)';g.lineWidth=.12*k;g.beginPath();g.moveTo(q[0]+nx*B1*.97-ux*.3*k,q[1]+ny*B1*.97-uy*.3*k);g.quadraticCurveTo(q[0]-ux*.1*k,q[1]-uy*.1*k,q[0]-nx*B1*.97-ux*.3*k,q[1]-ny*B1*.97-uy*.3*k);g.stroke()}},
  ben=(l,s)=>{const f=dp([0,s*1.5,0])<-.35?.84:1;tap(l.hp,l.K,2.35,1.75,sh(C.sk,f));tap(l.K,mid(l.K,l.A,.4),1.72,1.78,sh(C.sk,f));tap(mid(l.K,l.A,.15),mid(l.K,l.A,.46),1.84,1.92,sh(C.so,f));tap(mid(l.K,l.A,.44),l.P(-.1,.2),1.9,1.2,sh(C.so,f));boot(l,f);klud(l.hp,mid(l.hp,l.K,.66),2.35,2.72,sh(C.sh,f))},
  arm2=(a,s)=>{const f=dp([0,s*3,0])<-.6?.84:1;tap(a[0],a[1],1.75,1.4,sh(C.sk,f));tap(a[1],a[2],1.4,1.02,sh(C.sk,f));{const u=a[2].map((v,i)=>v+(a[2][i]-a[1][i])*.17);const w=pr(u),v=pr(a[2]),an=Math.atan2(w[1]-v[1],w[0]-v[0]);tap(a[2],u,1.05,1.15,sh(C.sk,f));g.save();g.translate(w[0],w[1]);g.rotate(an);const hg=g.createLinearGradient(0,-.7*k,0,.7*k);const fl=Math.cos(an)<0;hg.addColorStop(fl?1:0,sh(C.sk,f*1.06));hg.addColorStop(fl?0:1,sh(C.sk,f*.72));g.fillStyle=hg;g.beginPath();g.ellipse(.35*k,0,.88*k,.68*k,0,0,7);g.fill();if(k>6){const m=fl?1:-1;g.strokeStyle='rgba(60,25,10,.3)';g.lineWidth=.09*k;g.lineCap='round';for(const z of[-.3,0,.3]){g.beginPath();g.moveTo(.75*k,z*k);g.lineTo(1.12*k,z*.9*k);g.stroke()}g.fillStyle=sh(C.sk,f*.94);g.beginPath();g.ellipse(.3*k,m*.52*k,.52*k,.24*k,m*.35,0,7);g.fill();g.strokeStyle='rgba(60,25,10,.22)';g.stroke()}g.restore()}klud(a[0],mid(a[0],a[1],.74),2.35,2.55,sh(C.sl||C.t,f))};
 const nL=dp([0,-1.5,0])>dp([0,1.5,0]),far=nL?1:-1,lg=q=>q<0?L:R,ar=q=>q<0?AL:AR,front=Math.abs(ct)<.5;
 const armF=q=>dp(mid(ar(q)[1],ar(q)[2],.4))<(front?-.2:0)||(!front&&q==far);
 for(const q of[far,-far])if(armF(q))arm2(ar(q),q);
 {const a=dp(lg(far).A),b=dp(lg(-far).A);if(front&&a>b){ben(lg(-far),-far);ben(lg(far),far)}else{ben(lg(far),far);ben(lg(-far),-far)}}
 // bælte af shorts under trøjen
 skal([ring(1.2,1.72,.8,0),ring(1.2,1.72,-.7,0)],C.sh,sh(C.sh,.97),sh(C.sh,.76));
 // trøje: hænger løst ned over shortsene og følger lårene
 const hv=Math.max(0,Math.sin(o.L.h*D2R)),hr=Math.max(0,Math.sin(o.R.h*D2R)),hem=(a,b)=>{const u=b<0?hv:hr,v=b<0?Math.max(0,-Math.sin(o.L.h*D2R)):Math.max(0,-Math.sin(o.R.h*D2R));return[a+(a>0?u*.95*Math.min(1,a):-v*.9*Math.min(1,-a)),b*(1+.05*u)]};
 const S1=[ring(.7,1.1,TO+.55,tw),ring(1.05,2.65,TO+.1,tw),ring(1.5,3.15,TO-1.1,tw),ring(1.52,2.95,TO-2.6,tw*.8),ring(1.42,2.55,2.2,tw*.4),ring(1.42,2.34,.4,0),ring(1.48,2.3,-1.1,0,hem)];
 {const s2=S1[6].map(p=>[p[0]+.05*k,p[1]+.32*k]);g.fillStyle='rgba(0,0,20,.2)';g.beginPath();hul(s2).forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));g.fill()}
 skal(S1,C.t,sh(C.t,1.1),sh(C.t,.66));
 if(k>6){g.save();g.clip('nonzero');const hp=S1[6],w=S1[5],m=S1[3],n=hp.length;g.lineCap='round';
  // folder i stoffet
  for(let i=0;i<n;i+=2){const c0=hp[i],c1=w[i],c2=m[(i+1)%n];if(Math.sin(i/n*6.2832)*ct+Math.cos(i/n*6.2832)*st<-.2)continue;g.strokeStyle=i%4?'rgba(0,0,15,.09)':'rgba(255,255,255,.09)';g.lineWidth=(i%4?.32:.24)*k;g.beginPath();g.moveTo(...c0);g.quadraticCurveTo(c1[0]+.25*k*(i%4?1:-1),c1[1],(c1[0]+c2[0])/2,(c1[1]+c2[1])/2);g.stroke()}
  // rygnummer
  if(st<-.3){const c=pr(bC(-1.3,0,TO-2.4));g.save();g.translate(c[0],c[1]);g.rotate(sd*.8);g.scale(Math.min(1,-st*1.05),1);g.font='bold '+3.1*k+'px Liberation Sans,sans-serif';g.textAlign='center';g.fillStyle=C.sl&&C.sl!=C.t?C.sl:'#fff';g.fillText(C.nr||'9',0,1.1*k);g.restore()}
  if(st>.2){const c=pr(bC(1.4,1.05,TO-1.7));g.fillStyle='rgba(255,255,255,.9)';g.beginPath();g.ellipse(c[0],c[1],.3*k*Math.max(.35,st),.36*k,0,0,7);g.fill()}
  g.restore();
  // kant forneden
  const fr=S1[6].filter((p,i)=>Math.sin(i/n*6.2832)*ct+Math.cos(i/n*6.2832)*st>-.05).sort((a,b)=>a[0]-b[0]);g.strokeStyle=sh(C.t,.62);g.lineWidth=.12*k;g.lineJoin='round';g.beginPath();fr.forEach((p,i)=>i?g.lineTo(p[0],p[1]-.28*k):g.moveTo(p[0],p[1]-.28*k));g.stroke()}
 // krave bag halsen, hals, krave foran halsen
 {const c=S1[0],n=c.length,vis=i=>{const u=(i%n)/n*6.2832+tw;return Math.sin(u)*ct+Math.cos(u)*st},kr=fr=>{g.strokeStyle=C.sl&&C.sl!=C.t?(fr?C.sl:sh(C.sl,.78)):sh(C.t,fr?.82:.62);g.lineWidth=.4*k;g.lineCap='round';g.lineJoin='round';for(let i=0;i<n;i++)if((vis(i)+vis(i+1)>=-.12)==fr||Math.abs(vis(i))<.1){g.beginPath();g.moveTo(...c[i]);g.lineTo(...c[(i+1)%n]);g.stroke()}};
  kr(false);const hc=up(.55,0,TO+3.05);tap(up(.02,0,TO+1.25),up(.18,0,TO+2),1.75,1.7,sh(C.sk,.86));kr(true);C.hc=hc}
 // hoved
 {const h=pr(C.hc),yw=Math.round((((th/D2R)%360+360)%360)/(k>6?2:15))*(k>6?2:15)%360,N=k>6?(k>24?260:180):44,im=hoved(C.fo||0,yw,N),w=1.62*2*2.2*k;g.save();g.translate(h[0],h[1]);g.rotate((sd*ct*0+(-ln*.0)+sd*.35*Math.abs(st)*(st<0?1:-1))+(ct>0?1:-1)*ln*.35*Math.abs(ct));g.imageSmoothingQuality='high';g.drawImage(im,-w/2,-w/2,w,w);g.restore()}
 for(const q of[far,-far])if(!armF(q))arm2(ar(q),q);
 pr.tip=pr(R.P(2.35,-.6));pr.hd=pr(hd);return pr}
// jubel: scoreren får sin egen, holdkammeraterne blander
var JUB=['Knæglid','Flyver','Hop med knytnæve','Hånd til øret','Peger mod himlen','Klapper'];
function jubel(n,t){const S=Math.sin(t*2*Math.PI),b=runPose(t*1.35,.9),st=runPose(0,0);
 if(n==0)return{L:{h:12,k:104,a:-70,ab:12},R:{h:8,k:104,a:-70,ab:12},aL:{s:18+S*5,e:12,ab:78+S*4},aR:{s:18-S*5,e:12,ab:78-S*4},ln:-15,tw:S*3,sd:0};
 if(n==1){b.aL={s:4,e:4,ab:86+S*9};b.aR={s:4,e:4,ab:86-S*9};b.sd=S*9;b.tw=0;return b}
 if(n==2){const u=(t*1.15)%1,j=u>.2&&u<.75?Math.sin((u-.2)/.55*Math.PI):0,q=u<.2?Math.sin(u/.2*Math.PI):u>.75?Math.sin((u-.75)/.25*Math.PI):0;return{L:{h:8+38*q+30*j,k:16+70*q+75*j,a:-10*j,ab:5},R:{h:6+38*q-8*j,k:14+70*q+35*j,a:-34*j,ab:5},aL:{s:-20-15*j,e:50,ab:20},aR:{s:40+128*j,e:95-75*j,ab:8},ln:4+8*q-6*j,tw:12*j,sd:0,up:4.6*j}}
 if(n==3){const w=runPose(t*.9,.35);w.H=null;w.aR={s:62,e:128,ab:42};w.aL={s:-12,e:62,ab:34};w.tw=-12;w.ln=6;return w}
 if(n==4){const w=runPose(t*.8,.25);w.H=null;w.aL={s:160+S*4,e:6,ab:13};w.aR={s:160-S*4,e:6,ab:13};w.ln=-6;return w}
 {const c=Math.abs(Math.sin(t*3*Math.PI)),w=runPose(t,.35);w.H=null;w.aL={s:72,e:52,ab:-16+26*c};w.aR={s:72,e:52,ab:-16+26*c};return w}}
var BOOT=[{c:'#d8ff2e',c2:'#111318',so:'#111318',st:'#cfd4dc',la:'#111318',m:1},{c:'#17181d',c2:'#ffffff',so:'#f1f1f1',st:'#d6b25a',la:'#ffffff',m:0},{c:'#ff5a1f',c2:'#1b2fd0',so:'#1b2fd0',st:'#f4f4f4',la:'#ffffff',m:2,hi:1},{c:'#ffffff',c2:'#d0a43a',so:'#20222a',st:'#d0a43a',la:'#9aa3b0',m:1},{c:'#ff3fa4',c2:'#ffffff',so:'#5b1050',st:'#e8e8e8',la:'#ffffff',m:3},{c:'#19c8d8',c2:'#0b2250',so:'#0b2250',st:'#d8ff2e',la:'#ffffff',m:2,hi:1}];
var COL=p=>{const fo=folkFor(TM[p.t][0],p.i,p.nm);return{bt:BOOT[(p.i*5+p.t*2)%6],fo,nr:p.n||p.no||p.i+1,t:TM[p.t][1],sl:TM[p.t][3]&&TM[p.t][5]=='s'?TM[p.t][3]:TM[p.t][1],sh:TM[p.t][2],so:TM[p.t][4]||TM[p.t][1],sk:'rgb('+FOLK[fo].sk.join(',')+')'}};

// Sparket som én sammenhængende bevægelse: t 0..1, kontakt ved KT
var KT=.62;function mixP(a,b,c,d,q){const m=(f)=>cr(f(a),f(b),f(c),f(d),q),z=x=>x||0,o={};for(const n of['L','R']){o[n]={};for(const k of['h','k','a','ab','ro'])o[n][k]=m(p=>z(p[n][k]))}for(const n of['aL','aR']){o[n]={};for(const k of['s','e','ab'])o[n][k]=m(p=>z(p[n][k]))}for(const k of['ln','tw','sd','up'])o[k]=m(p=>z(p[k]));o.up=Math.max(0,o.up);return o}
function seqP(S,t){let i=0;while(i<S.length-2&&S[i+1][0]<=t)i++;const G=k=>S[Math.max(0,Math.min(S.length-1,k))][1],q=clamp((t-S[i][0])/(S[i+1][0]-S[i][0]),0,1);return mixP(G(i-1),G(i),G(i+1),G(i+2),q)}
var KS=()=>[[-.02,runPose(.33,1)],[.16,KICK[0]],[.37,KICK[1]],[.52,KICK[2]],[KT,KICK[3]],[.8,KICK[4]],[1,runPose(.93,.45)]],PS2=()=>[[0,runPose(.33,.8)],[.35,PASS[0]],[KT,PASS[1]],[.8,PASS[2]],[1,runPose(.9,.3)]];
function supX(o){const h=o.L.h*D2R,t=h-o.L.k*D2R;return Math.sin(h)*4.7+Math.sin(t)*4.6}

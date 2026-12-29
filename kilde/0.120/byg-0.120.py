import sys
h=open(sys.argv[1]).read()
def one(a,b,n=1):
    global h
    c=h.count(a);assert c==n,(c,a[:110]);h=h.replace(a,b)
def blok(a,b,ny):
    global h
    assert h.count(a)==1,(h.count(a),a[:90]);i=h.index(a);j=h.index(b,i+len(a));h=h[:i]+ny+h[j:]
one("Sensible 0.119","Sensible 0.120",2)
# ---- tegnere i baggrunden: samme spilkode kører i 2-3 tråde og tegner tribuner og græs
one("/* Alt tungt laves færdigt bag","""/* Stadion tegnes i baggrundstråde, så skærmen aldrig venter. Trådene kører den samme kode uden skærm. Findes tråde ikke, tegnes der som før i små bidder */
const KODE=typeof document!='undefined'&&document.currentScript&&document.currentScript.textContent||'';
const ARB={w:[],ind:[],id:0,g:null,sen:0,t0:0};
const arbOk=()=>ARB.w.some(w=>w.ok)||(ARB.w.length>0&&performance.now()-ARB.t0<2500);
function arbStart(){if(typeof ITRAAD!='undefined'||!KODE||typeof Worker=='undefined'||typeof OffscreenCanvas=='undefined'||ARB.w.length)return;try{
 const foer="const ITRAAD=1;const NOP=()=>{},mkE=()=>new Proxy({style:{},dataset:{},children:[],classList:{toggle:NOP,add:NOP,remove:NOP},querySelectorAll:()=>[],appendChild:NOP,value:0,firstChild:{style:{}},addEventListener:NOP,getBoundingClientRect:()=>({left:0,top:0,width:1,height:1})},{set:(t,k,v)=>{t[k]=v;return true}}),mkC=()=>{const c=new OffscreenCanvas(8,8);c.style={};return c},EL={};const document={getElementById:id=>EL[id]||(EL[id]=id=='c'?mkC():mkE()),createElement:t=>t=='canvas'?mkC():mkE()},window=self,innerWidth=240,innerHeight=400,devicePixelRatio=1,addEventListener=NOP,requestAnimationFrame=()=>0,localStorage={getItem:()=>null,setItem:NOP};\\n",
 efter="\\n;onmessage=e=>{const d=e.data;if(d.s){({SI,TM,RB,RS,QS,VH,NIGHT,WX}=d.s);S.intro=1;ARENA.saet()}if(d.g){NIGHT=!!(d.sk&1);TURF=null;tom9(sikrTurf(1));const l=TURF.lille,a=TURF.transferToImageBitmap(),b=l.transferToImageBitmap();TGEM=TURF=null;postMessage({id:d.id,g:d.g,a,b,sk:d.sk},[a,b])}else if(d.j){const J=ARENA.et(...d.j);if(!J)postMessage({id:d.id});else{const a=J.c.transferToImageBitmap();postMessage({id:d.id,key:J.key,q:J.q,a},[a])}}};postMessage({ok:1})",
 u=URL.createObjectURL(new Blob(['(function(){'+foer+KODE+efter+'})()'],{type:'text/javascript'}));ARB.t0=performance.now();
 const n=clamp((navigator.hardwareConcurrency||4)-1,2,3);for(let i=0;i<n;i++){const w=new Worker(u);w.j=[];w.set=-1;w.t=0;w.onmessage=e=>arbSvar(w,e.data);w.onerror=e=>{if(e&&e.preventDefault)e.preventDefault();arbTabt(w)};ARB.w.push(w)}}catch(e){for(const w of ARB.w.slice())arbTabt(w)}}
// en tråd er gået i stå: dens opgaver lægges tilbage i køen
function arbTabt(w){const i=ARB.w.indexOf(w);if(i<0)return;ARB.w.splice(i,1);try{w.terminate()}catch(e){}for(const j of w.j)if(j.id==ARB.id){if(j.g)ARB.g=null;else ARENA.igen(j.j)}}
function arbVagt(){const t=performance.now();for(const w of ARB.w.slice())if(w.j.length&&t-w.t>9000||!w.ok&&t-ARB.t0>2500)arbTabt(w)}
function arbSvar(w,d){w.t=performance.now();if(d.ok){w.ok=1;arbFordel();return}const j=w.j.shift();if(d.id!==ARB.id){if(d.a)d.a.close();if(d.b)d.b.close()}else if(d.g){if(ARB.g&&ARB.g.tk==d.g){const t=d.a;t.lille=d.b;t.tk=d.g;t.sk=d.sk;ARB.g.t=t}}else{if(d.a){d.a.q=d.q;ARB.ind.push({key:d.key,c:d.a,s:j.j[1]})}else ARENA.hent({key:"",s:j.j[1]})}arbFordel()}
function arbSend(w,m){if(w.set!==ARB.id){w.set=ARB.id;m.s={SI,TM,RB,RS,QS,VH,NIGHT,WX}}m.id=ARB.id;if(!w.j.length)w.t=performance.now();w.j.push({id:ARB.id,j:m.j,g:m.g});w.postMessage(m)}
// under selve kampen arbejder kun én tråd videre på jubelbillederne
function arbFordel(){const L=ARB.w.filter(w=>w.ok);if(ARB.g&&!ARB.g.bedt&&L.length){ARB.g.bedt=1;arbSend(L.reduce((a,b)=>b.j.length<a.j.length?b:a),{g:ARB.g.tk,sk:ARB.g.sk})}
 const rolig=S.intro<=0||FORB&&FORB.kl;for(let r=1;r<=(rolig?1:2);r++)for(const w of rolig?L.slice(0,1):L)if(w.j.length<r){const j=ARENA.naeste();if(!j)return;arbSend(w,{j})}}
// færdige stykker tages ind, få ad gangen
function arbInd(n){while(n-->0&&ARB.ind.length){const q=ARB.ind.shift();ARENA.hent(q);g.drawImage(q.c,0,0,8,8)}}
/* Alt tungt laves færdigt bag""")
one("function* sikrTurf(){const sk=grSk(),tk=SI+'|'+sk+'|'+(RB*ZM0).toFixed(2);if(!TGEM||TGEM.tk!==tk){","""function graesBed(){const sk=grSk(),tk=SI+'|'+sk+'|'+(RB*ZM0).toFixed(2);if(TGEM&&TGEM.tk===tk||!arbOk())return;if(!ARB.g||ARB.g.tk!==tk)ARB.g={tk,sk};arbFordel()}
function* sikrTurf(her){const sk=grSk(),tk=SI+'|'+sk+'|'+(RB*ZM0).toFixed(2);if(!her)while((!TGEM||TGEM.tk!==tk)&&arbOk()){if(!ARB.g||ARB.g.tk!==tk)graesBed();if(ARB.g&&ARB.g.t){if(TGEM&&TGEM.close){TGEM.close();TGEM.lille.close()}TGEM=ARB.g.t;ARB.g=null;g.drawImage(TGEM,0,0,8,8);break}arbVagt();yield 1}
 if(!TGEM||TGEM.tk!==tk){""")
one("tom9(sikrTurf())","tom9(sikrTurf(1))")
# ---- ARENA: køen kan deles ud
one("KEY=key;FSK=0;","KEY=key;ARB.id++;for(const q of ARB.ind)q.c.close();ARB.ind=[];for(const c of TIL.values())if(c.close)c.close();if(BAG&&BAG.close)BAG.close();BASE=0;FSK=0;")
one("let KOE=[],BAG=null;","let KOE=[],BAG=null,BASE=0,UDE=0;")
one("function byg(ms){const t0=performance.now();while(JOB||KOE.length){if(!JOB){","""// ét stykke af stadion gøres klar til at blive tegnet
function opgave(i,s,f){if(i<0){const c=document.createElement('canvas'),q=bagRect(),k=.32;c.width=Math.ceil(q.w*k);c.height=Math.ceil(q.h*k);const x=c.getContext('2d');x.setTransform(k,0,0,k,-q.x*k,-q.y*k);c.q=q;return{key:'bag',c,x,q,it:bagtaeppe(q)}}
 const q0=FL[i],k=s?skala()*.72:skala(),q=s?indre(q0):q0;if(!q)return null;const c=document.createElement('canvas');c.width=Math.ceil(q.w*k);c.height=Math.ceil(q.h*k);const x=c.getContext('2d');x.setTransform(k,0,0,k,-q.x*k,-q.y*k);return{key:i+'|'+s+f,c,x,q,it:mal(q,s,f)}}
const et=(i,s,f)=>{const J=opgave(i,s,f);if(!J)return null;const G0=g;g=J.x;try{tom9(J.it)}finally{g=G0}return J},saet=()=>{KEY='';ny()},
 naeste=()=>{const q=KOE.shift();if(!q)return null;UDE++;if(!q[1])BASE++;return[q[0]?q[0].i:-1,q[1],q[2]]},
 igen=j=>{UDE--;if(!j[1])BASE--;const q=[j[0]<0?0:FL[j[0]],j[1],j[2]];j[1]?KOE.push(q):KOE.unshift(q)},
 hent=d=>{UDE--;if(!d.s)BASE--;if(d.key=="bag")BAG=d.c;else if(d.key)TIL.set(d.key,d.c)};
function byg(ms){if(arbOk()){arbVagt();arbFordel();arbInd(3);return}arbInd(3);const t0=performance.now();while(JOB||KOE.length){if(!JOB){""")
blok("const[q0,s,f]=KOE.shift();","\n  const G0=g;g=JOB.x;","const[q0,s,f]=KOE.shift();JOB=opgave(q0?q0.i:-1,s,f);if(!JOB)continue}")
one("const klar=()=>KEY!==''&&!JOB&&!KOE.length,rolig=()=>KEY!==''&&(!KOE.length||KOE[0][1]>0);","const klar=()=>KEY!==''&&!JOB&&!KOE.length&&UDE<=0,rolig=()=>KEY!==''&&(!KOE.length||KOE[0][1]>0)&&BASE<=0&&!(JOB&&(JOB.key=='bag'||/\\|00$/.test(JOB.key)));")
one("const rest=()=>KOE.length+(JOB?1:0);","const rest=()=>KOE.length+(JOB?1:0)+UDE,mangler=()=>KOE.reduce((n,q)=>n+(q[1]?0:1),0)+BASE;")
one("return{start,rest,byg,felt,bag,","return{start,rest,mangler,byg,et,saet,naeste,igen,hent,felt,bag,")
one("BASE=0;FSK=0;","BASE=UDE=0;FSK=0;")
one("if(!klar()&&(S.intro>0||","if(ARB.ind.length)arbInd(1);if(!klar()&&!arbOk()&&(S.intro>0||")
# ---- tilskuerne lægges ind som færdige pixels i ét hug, i stedet for tusindvis af små billedkopier
one("function tilsk(tm,v,pose,dir,uni){const key=tm+'|'+v+'|'+pose+'|'+dir+(uni||'');if(TCA[key])return TCA[key];return TCA[key]=lav(TW,THH,skala(),x=>{","""function pix(c){if(c.px!==undefined)return c.px;let d=null;try{d=c.getContext('2d').getImageData(0,0,c.width,c.height).data}catch(e){}return c.px=d&&d.buffer?new Uint32Array(d.buffer.slice(0)):null}
function folkInd(L,r,k){if(!L.length)return;const w=Math.ceil(r.w*k),h=Math.ceil(r.h*k);let c,x,im;if(pix(tilsk(...L[0][0],k))){c=document.createElement('canvas');c.width=w;c.height=h;x=c.getContext('2d');im=x.createImageData(w,h)}
 if(!im||!im.data){for(const[a,X,Y]of L)g.drawImage(tilsk(...a),X,Y,TW,THH);return}
 const D=new Uint32Array(im.data.buffer);for(const[a,X,Y]of L){const s=tilsk(...a,k),P=pix(s),sw=s.width,sh=s.height,x0=Math.round((X-r.x)*k),y0=Math.round((Y-r.y)*k),j0=Math.max(0,-y0),j1=Math.min(sh,h-y0),i0=Math.max(0,-x0),i1=Math.min(sw,w-x0);
  for(let j=j0;j<j1;j++){let p=j*sw+i0,o=(y0+j)*w+x0+i0;for(let i=i0;i<i1;i++,p++,o++){const S=P[p],A=S>>>24;if(!A)continue;const E=D[o],F=E>>>24;if(A==255||!F){D[o]=S;continue}
   const fb=F*(255-A)/255,t=A+fb,R=((S&255)*A+(E&255)*fb)/t,G=((S>>8&255)*A+(E>>8&255)*fb)/t,B9=((S>>16&255)*A+(E>>16&255)*fb)/t;D[o]=(t+.5|0)<<24|(B9+.5|0)<<16|(G+.5|0)<<8|(R+.5|0)}}}
 x.putImageData(im,0,0);g.save();g.setTransform(1,0,0,1,0,0);g.drawImage(c,0,0);g.restore()}
function tilsk(tm,v,pose,dir,uni,k){k=k||skala();const key=tm+'|'+v+'|'+pose+'|'+dir+(uni||'')+'|'+k.toFixed(2);if(TCA[key])return TCA[key];return TCA[key]=lav(TW,THH,k,x=>{""")
one("function lav(w,h,k,f){","function lav(w,h,k,f,px){")
one("const x=c.getContext('2d'),G0=g;g=x;try{x.setTransform(k,0,0,k,0,0);f(x)}","const x=px?c.getContext('2d',{willReadFrequently:true}):c.getContext('2d'),G0=g;g=x;try{x.setTransform(k,0,0,k,0,0);f(x)}")
i=h.index("function tilsk(tm,v,pose,dir,uni,k)");j=h.index("\nfunction",i+20);seg=h[i:j];e=seg.rstrip().rfind("})}");assert e>0,seg[-80:];h=h[:i]+seg[:e]+"},1)}"+seg[e+3:]+h[j:]
# de to steder, hvor rækkerne fyldes
one("let nr=0;for(const e of O){","let nr=0;const FK=[],kF=s?skala()*.72:skala();for(const e of O){")
one("  let nr=0;yield;for(const e of O){","  let nr=0;const FK=[],kF=s?skala()*.72:skala();yield;for(const e of O){")
one("if(e[4])g.drawImage(tilsk(H,90,0,dir,'#d6f21f'),x-TW/2,y-THH+3.4,TW,THH);","if(e[4])FK.push([[H,90,0,dir,'#d6f21f'],x-TW/2,y-THH+3.4]);",2)
one("  g.drawImage(bo?tilsk(tm,Math.floor(u*997)%9,pose==2||pose==3?0:pose,dir,sp.bog[2]):tilsk(tm,Math.floor(u*997)%28,pose,dir),x-TW/2,y-THH+3.4-ju,TW,THH)}yield;","  FK.push([bo?[tm,Math.floor(u*997)%9,pose==2||pose==3?0:pose,dir,sp.bog[2]]:[tm,Math.floor(u*997)%28,pose,dir,''],x-TW/2,y-THH+3.4-ju])}yield;folkInd(FK,r,kF);yield;")
one("   g.drawImage(bo?tilsk(tm,Math.floor(u*997)%9,pose==2||pose==3?0:pose,dir,sp.bog[bo+1]):tilsk(tm,Math.floor(u*997)%28,pose,dir),x-TW/2,y-THH+3.4-ju,TW,THH)}\n  yield;","   FK.push([bo?[tm,Math.floor(u*997)%9,pose==2||pose==3?0:pose,dir,sp.bog[bo+1]]:[tm,Math.floor(u*997)%28,pose,dir,''],x-TW/2,y-THH+3.4-ju])}\n  yield;folkInd(FK,r,kF);yield;")
# kortere vej fra holdopstilling til kickoff, og ingen PAUSE-knap oven i trøjerne
one("S.intro-=S.fast?4:1;","S.intro-=S.fast?4:1.35;")
one("(S.fast?4:1)*(1-LA)","(S.fast?4:1.35)*(1-LA)")
one("pbn.style.display=(inMatch()&&!PAUSED)?","pbn.style.display=(inMatch()&&!PAUSED&&S.intro<205)?")
# ---- også hurtig kamp og næste sæsonkamp tegnes i forvejen
one("const q=STAD.findIndex(z=>z.team==A[0]);SI=q>=0?q:rnd(10);TM=pickKits(A,B);PRE={a:A[0],b:B[0],si:SI,wx:WX,wxs:WXS,nat:NIGHT,it:forarb()}},220)}","forNu(A,B,A[0])},220)}\n// H er hjemmebanens hold\nfunction forNu(A,B,H,nat=NIGHT){if(PRE&&PRE.a==A[0]&&PRE.b==B[0]&&PRE.nat==nat&&PRE.wxs==WXS)return;wxPick();const q=STAD.findIndex(z=>z.team==H);SI=q>=0?q:rnd(10);TM=pickKits(A,B);PRE={a:A[0],b:B[0],si:SI,wx:WX,wxs:WXS,nat,it:forarb()}}\nlet HK9=null;function forHurtig(){if(typeof ITRAAD!='undefined')return;clearTimeout(PREV);PREV=setTimeout(()=>{if(mn.style.display=='none'||$('pg-main').style.display=='none')return;const L=COMPS.all.teams;if(!HK9){const n=L.length,a=rnd(n);let b;do b=rnd(n);while(b==a);HK9={a,b,nat:Math.random()<.5}}forNu(L[HK9.a],L[HK9.b],L[HK9.a][0],HK9.nat)},500)}")
one("if(pr&&!SEAM&&pr.a==","if(pr&&pr.a==")
one("NIGHT=Math.random()<.5;$('tm')","const hk=HK9;HK9=null;NIGHT=hk?hk.nat:Math.random()<.5;$('tm')")
one("const n=TEAMS.length,a=rnd(n);let b;do b=rnd(n);while(b==a);$('s0').value=a;$('s1').value=b;$('go').click()}","const n=TEAMS.length,a=hk?hk.a:rnd(n);let b=hk?hk.b:a;while(b==a)b=rnd(n);$('s0').value=a;$('s1').value=b;$('go').click()}")
one("if(nx){$('seago').onclick=seaPlay;","if(nx){{const L=COMPS[SEA.c].teams,A=L[nx.me],B=L[nx.opp];clearTimeout(PREV);PREV=setTimeout(()=>{if(mn.style.display!='none')forNu(A,B,nx.home?A[0]:B[0])},300)}$('seago').onclick=seaPlay;")
one("const t0=performance.now();for(;;){const r=PRE.it.next();if(r.done){PRE.it=null;return}","const t0=performance.now();for(;;){const n9=NIGHT;NIGHT=PRE.nat;let r;try{r=PRE.it.next()}finally{NIGHT=n9}if(r.done){PRE.it=null;return}")
# ---- forberedelse
blok("function* forarb(){","function preTrin(","""function* forarb(){setSpec(STAD[SI]);yield* ARENA.start();graesBed();ARENA.byg(1);yield 1;yield* sikrTurf();yield 1;while(!ARENA.klar()){ARENA.byg(4);yield arbOk()?1:0}}
""")
blok("function* forbered(F){"," const M=flyMaal(),q=1.35,","""function* forbered(F){const st=STAD[SI]||STAD[0];setSpec(st);FIG.varm();yield* ARENA.start();graesBed();ARENA.byg(1);yield 1;
 const n0=Math.max(1,ARENA.mangler()),pp=()=>{F.p=Math.max(F.p,.86*(1-ARENA.mangler()/n0))};for(const it=sikrTurf();;){const r=it.next();if(r.done)break;ARENA.byg(4);pp();yield r.value}
 while(!ARENA.rolig()||!ARENA.bag()&&!ARENA.klar()||!arbOk()&&!ARENA.klar()){ARENA.byg(4);pp();yield arbOk()?1:0}F.p=.88;
""")
blok(" const n0=ARENA.rest()||1,skridt=()=>"," const d=document.createElement('canvas');",""" til(()=>{bund(st);ARENA.felt(-1)});yield 1;for(let i=0;;i++){let m;til(()=>{m=ARENA.felt(i)});if(!m)break;if(i%4==3){F.p=Math.min(.95,F.p+.01);yield 1}}til(()=>pitch(1));yield 1;
""")
one("F.fly=fl;F.ts=performance.now();yield 1;","")
one(" while(performance.now()-F.hel<930)yield 1;FLY=fl;"," FLY=fl;g.drawImage(FLY.c,0,0,8,8);")
one("{const F=FORB,t=performance.now();forbTrin(F&&(F.fly&&t-F.ts<650||F.hel&&t-F.hel<950)?12:27)}","forbTrin(arbOk()?8:24);")
blok("// set fra luften: først toner banen frem","function draw(){FIG.nyRamme();","")
# ---- holdopstillingen fylder hele skærmen, til stadion er klar
one("if(!FORB.kl&&S.intro>=230){forside();if(FORB.fly)luftBygges(FORB);opstilling(IT,0);return}","if(!FORB.kl&&S.intro>=230||IT>212){opstilling(IT,1);return}")
i=h.index("  if(al>0){g.save();g.globalAlpha=al;const y0=170,hh=296;");j=h.index("function forside(){",i)
h=h[:i]+"""  if(al>0){g.save();g.globalAlpha=al;forside(al);g.globalAlpha=al;
  const shirt=(x,y,t,k)=>{const c=TM[t][1],c2=TM[t][2]||c;g.save();g.translate(x,y);g.scale(k,k);g.beginPath();g.moveTo(-7,-12);g.lineTo(-18,-6);g.lineTo(-14,2);g.lineTo(-9,-1);g.lineTo(-9,12);g.lineTo(9,12);g.lineTo(9,-1);g.lineTo(14,2);g.lineTo(18,-6);g.lineTo(7,-12);g.quadraticCurveTo(0,-6,-7,-12);g.closePath();g.fillStyle=c;g.fill();g.strokeStyle='#fff';g.lineWidth=.9;g.stroke();g.fillStyle=c2;g.fillRect(-18,-6,5,4);g.fillRect(13,-6,5,4);g.restore()};
  const ind=(t0,l)=>gled((el-t0)/l),ty=VH*.125,rk=VH*.053,y1=VH*.3;
  for(const t of[0,1]){const cx2=t?VW*.75:VW*.25,L=P.filter(q=>q.t==t).sort((a,b)=>a.i-b.i),nm=String(TM[t][0]).toUpperCase(),u=ind(0,16),sx=(t?1:-1)*(1-u)*90;shirt(cx2+sx,ty,t,VH*.0031);txt(nm,cx2+sx,VH*.215,Math.min(24,215/nm.length*1.6),'#fff');if(RSTAT[TM[t][0]])txt(RSTAT[TM[t][0]],cx2+sx,VH*.24,9,'rgba(255,255,255,.8)');
   L.forEach((q,k)=>{const v=ind(8+k*4+t*2,14);if(v<=0)return;const x=cx2-100+(t?1:-1)*(1-v)*40,y=y1+k*rk;g.globalAlpha=al*v;g.textAlign='left';g.font='bold '+Math.min(20,rk*.46).toFixed(1)+'px monospace';g.fillStyle='#ffe27a';g.fillText(String(q.no||''),x,y);g.fillStyle='#fff';g.fillText(String(q.nm||'').slice(0,13),x+34,y);g.fillStyle='rgba(255,255,255,.1)';g.fillRect(x,y+rk*.27,200,1)});g.globalAlpha=al}
  txt('VS',VW/2,ty+8,22,'rgba(255,255,255,.85)');const sn9=String(st9.n||'').toUpperCase();txt(sn9,VW/2,VH*.915,Math.min(15,VW*.8/sn9.length*1.6),'rgba(255,255,255,.75)');g.restore()}}
}
// baggrunden: hjemmeholdets farve til venstre, udeholdets til højre
"""+h[j:]
one("function forside(){","function forside(al=1){")
one("g.globalAlpha=.45;r.addColorStop","g.globalAlpha=.55*al;r.addColorStop")
one("top:76%;height:6px;","bottom:calc(4.5% + env(safe-area-inset-bottom,0px));height:6px;")
one("requestAnimationFrame(loop);\n","setTimeout(arbStart,150);forHurtig();{const s9=show;show=function(id){s9(id);if(id=='pg-main')forHurtig()}}requestAnimationFrame(loop);\n") if h.count("requestAnimationFrame(loop);\n")==1 else print("LOOP?",h.count("requestAnimationFrame(loop)"))
one("al=clamp(Math.min(el/25,(IT-188)/22),0,1),st9","al=clamp((IT-188)/22,0,1),st9")
# bag menuen tegnes der ikke, så kræfterne går til stadion
one("if(PRE&&mn.style.display!='none')preTrin(11);","if(mn.style.display!='none')preTrin(11);")
open(sys.argv[2],'w').write(h)

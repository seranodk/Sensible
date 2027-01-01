# ---- 0.136: pause, slut og skilte i tv-stil
one("function txt(t,x,y,sz,c){",r"""const TVS="BC,'Arial Narrow',Arial,sans-serif",tvW=s=>(g.measureText(s)||{}).width||0;
function tvTxt(s,x,y,z,col,al,mw){g.textAlign=al||'left';g.fillStyle=col;do{g.font='800 '+z+'px '+TVS}while(mw&&tvW(s)>mw&&--z>10);g.fillText(s,x,y)}
function tvBag(st,x,y,w,h){const C=ARENA.TVT[st];if(st=='cl'){const q=g.createLinearGradient(x,0,x+w,0);q.addColorStop(0,'#0a1045');q.addColorStop(.5,'#1b2a9c');q.addColorStop(1,'#0a1045');g.fillStyle=q}else g.fillStyle=C.bg;g.fillRect(x,y,w,h)}
// skilt øverst: frispark, straffe, hjørne og forlænget spilletid
function tvSkilt(t,s,team,a){const st=ARENA.tvStil(),C=ARENA.TVT[st],w=Math.min(VW-28,340),h=s?66:44,x=(VW-w)/2,y=92,kf=team==null?C.ur:fanF(team)[0];g.save();g.globalAlpha=a==null?1:a;g.textBaseline='middle';g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.roundRect(x+2,y+4,w,h,C.r);g.fill();g.beginPath();g.roundRect(x,y,w,h,C.r);g.clip();tvBag(st,x,y,w,h);g.fillStyle=kf;g.fillRect(x,y,10,h);tvTxt(t,x+24,y+23,28,C.tx||'#ffffff','left',w-(team==null?40:100));if(team!=null)tvTxt(cdN(team),x+w-14,y+23,22,C.da||'rgba(255,255,255,.75)','right');if(s)tvTxt(s,x+24,y+50,16,C.da||'rgba(255,255,255,.85)','left',w-40);g.restore()}
const cdN=t=>CODE[TM[t][0]]||TM[t][0].slice(0,3).toUpperCase();
function tvStat(slut){const st=ARENA.tvStil(),C=ARENA.TVT[st],tx=C.tx||'#ffffff',da=C.da||'rgba(255,255,255,.72)',w=Math.min(VW-28,420),x=(VW-w)/2,y=70,s=S.st9||{},v=k=>s[k]||[0,0],G=S.goals||[],ng=Math.min(5,Math.max(G.filter(q=>q.t==0).length,G.filter(q=>q.t==1).length)),b=v('bs'),bt=b[0]+b[1]||1,b0=Math.round(100*b[0]/bt),rd=v('rd'),pm=[S.score[0]+rd[1],S.score[1]+rd[0]],sk=[Math.max(v('sk')[0],pm[0]),Math.max(v('sk')[1],pm[1])];
 const R=[['Skud',sk],['På mål',pm],['Boldbesiddelse',[b0,100-b0],'%'],['Redninger',rd],['Hjørnespark',v('hj')],['Frispark',v('fs')]],hg=ng?ng*22+12:0,h=46+70+hg+R.length*40+54;
 g.save();g.fillStyle='rgba(4,8,20,.5)';g.fillRect(0,0,VW,VH);g.textBaseline='middle';g.fillStyle='rgba(0,0,0,.4)';g.beginPath();g.roundRect(x+2,y+5,w,h,C.r+4);g.fill();g.beginPath();g.roundRect(x,y,w,h,C.r+4);g.clip();tvBag(st,x,y,w,h);
 g.fillStyle=C.ur;g.fillRect(x,y,w,46);tvTxt(slut?'SLUTRESULTAT':'PAUSE',x+w/2,y+24,26,C.ui,'center');
 const lum=n=>{const c=[1,3,5].map(i=>parseInt(String(n).substr(i,2),16)||0);return(c[0]*.3+c[1]*.59+c[2]*.11)/255},k=[0,1].map(t=>{const f=fanF(t);return lum(f[0])<.14&&st!='bl'&&lum(f[1])>.3?f[1]:f[0]}),y1=y+46;for(const t of[0,1]){g.fillStyle=k[t];g.fillRect(t?x+w-8:x,y1,8,70);tvTxt(TM[t][0],t?x+w-20:x+20,y1+35,25,tx,t?'right':'left',w/2-72)}
 g.fillStyle=C.sb||'#ffffff';g.fillRect(x+w/2-44,y1+12,88,46);tvTxt(S.score[0]+' - '+S.score[1],x+w/2,y1+36,34,C.sf||C.bg,'center',80);
 let yy=y1+70;for(const t of[0,1])G.filter(q=>q.t==t).slice(0,5).forEach((q,i)=>tvTxt((G.filter(z=>z.t==t).length>5&&i==4?'...':q.nm+' '+q.min+"'"),t?x+w-20:x+20,yy+10+i*22,18,da,t?'right':'left',w/2-30));yy+=hg;
 R.forEach(([n,a,e],i)=>{const Y=yy+i*40+14,m=a[0]+a[1],bw=w-40,u=m?a[0]/m:.5;tvTxt(n,x+w/2,Y,18,da,'center');for(const t of[0,1])tvTxt(a[t]+(e||''),t?x+w-20:x+20,Y,22,tx,t?'right':'left');g.fillStyle=st=='bl'?'rgba(0,0,0,.1)':'rgba(255,255,255,.16)';g.fillRect(x+20,Y+14,bw,5);const c=t=>{const l=k[t];return l};const mid=x+w/2,hw=bw/2-2,f=m?Math.max(a[0],a[1]):1;if(m)for(const t of[0,1]){const l=hw*(e?a[t]/100:a[t]/f);g.fillStyle=c(t);if(l>0){g.fillRect(t?mid+2:mid-2-l,Y+14,l,5);g.strokeStyle=st=='bl'?'rgba(0,0,0,.35)':'rgba(255,255,255,.45)';g.lineWidth=.8;g.strokeRect(t?mid+2:mid-2-l,Y+14,l,5)}}});
 const yb=y+h-46;g.fillStyle=C.ur;g.fillRect(x,yb,w,46);tvTxt(slut?'Tryk for at fortsætte':'Tryk for at starte 2. halvleg',x+w/2,yb+24,20,C.ui,'center',w-30);g.restore()}
function txt(t,x,y,sz,c){""")
i=h.index("if(S.mode=='half'){g.fillStyle='rgba(0,0,0,.78)'");j=h.index("\n",i);h=h[:i]+"if(S.mode=='half')tvStat(0);"+h[j:]
one("txt('HJØRNESPARK – sigt og tryk SKYD/PASS',VW/2,62,13,'#fff')","tvSkilt('HJØRNESPARK','Sigt, og tryk SKYD eller PASS',S.cor.taker.t)")
one("txt(S.fk.pen?'STRAFFESPARK':'FRISPARK',VW/2,290,32,'#ffe600')","tvSkilt(S.fk.pen?'STRAFFESPARK':'FRISPARK','',S.fk.team)")
one("{txt('FORLÆNGET SPILLETID',VW/2,300,25,'#ffe600');txt('NÆSTE MÅL VINDER',VW/2,332,18)}","tvSkilt('FORLÆNGET SPILLETID','Næste mål vinder')")
one("if(S.mode=='title'||S.mode=='end'){g.fillStyle='rgba(0,0,0,.66)'","if(S.mode=='end')tvStat(1);else if(S.mode=='title'){g.fillStyle='rgba(0,0,0,.66)'")
i=h.index("{const tx2=f.pen?'STRAFFE: sigt");j=h.index("txt(tx2,VW/2,79,12,'#fff')}",i)+len("txt(tx2,VW/2,79,12,'#fff')}");h=h[:i]+"tvSkilt(f.pen?'STRAFFESPARK':'FRISPARK',f.pen?'Sigt, hold SKYD og slip':'Sigt, PASS skruer, hold SKYD for kraft',f.team);"+h[j:]
# knapper og styrepind kun, når der spilles
one("if(!(S.intro>45)&&TOUCH){","if(!(S.intro>45)&&TOUCH&&S.mode=='play'){")
one("b9.classList.toggle('opst',mn.style.display=='none'&&S.intro>45)}","{b9.classList.toggle('opst',mn.style.display=='none'&&S.intro>45);b9.classList.toggle('hvil',mn.style.display=='none'&&S.mode!='play')}}")
one("pbn.style.display=(inMatch()&&!PAUSED&&S.intro<188)?","pbn.style.display=(inMatch()&&!PAUSED&&S.intro<188&&S.mode=='play')?")
one("\n.opst .stk{display:none!important}","\n.opst .stk,.hvil .stk{display:none!important}")
one("x0=VW/2-70,y0=VH-34;","x0=VW/2+20,y0=VH-140;")
one("txt(L[i],VW/2-84+i*42,y0-12,O[i]==f.cs?15:11,O[i]==f.cs?'#ffe600':'rgba(255,255,255,.5)')","{const V9=O[i]==f.cs,X9=VW/2-2+i*46;g.fillStyle=V9?'#ffe600':'rgba(0,0,0,.5)';g.beginPath();g.roundRect(X9-21,y0-42,42,28,6);g.fill();g.textBaseline='middle';tvTxt(L[i],X9,y0-27,V9?20:17,V9?'#101620':'rgba(255,255,255,.85)','center');g.textBaseline='alphabetic'}")

# ---- 0.134: tydeligt målskilt med klubfarver bag navnet
one("function txt(t,x,y,sz,c){","""function maalskilt(lg){const a=S.cf-(S.cel0||S.cf),t=1-S.kt,u=gled((a-4)/14)*(S.t<14?gled(S.t/14):1);if(u<=0)return;const f=fanF(t),L=n=>{const c=[1,3,5].map(i=>parseInt(n.substr(i,2),16));return(c[0]*.3+c[1]*.59+c[2]*.11)/255},hx=c=>/^#[0-9a-f]{6}$/i.test(c)?c:'#1b2a4a',c1=hx(f[0]),c2=hx(f[1]),ink=L(c1)>.58?'#101620':'#ffffff';
 const w=Math.min(VW-28,340),h=74,x=(VW-w)/2,y=92-26*(1-u),F="system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif",mt=q=>(g.measureText(q)||{}).width||0,nm=String(lg.fn||lg.nm||''),mi=lg.min+"'";
 g.save();g.globalAlpha=u;g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.roundRect(x+2,y+4,w,h,12);g.fill();g.beginPath();g.roundRect(x,y,w,h,12);g.clip();
 g.fillStyle=c1;g.fillRect(x,y,w,46);g.fillStyle='#0e1528';g.fillRect(x,y+46,w,h-46);g.fillStyle=c2==c1?'#ffffff':c2;g.fillRect(x,y+44,w,3);
 g.textBaseline='middle';g.textAlign='right';g.font='800 20px '+F;g.fillStyle=ink;const mw=mt(mi);g.fillText(mi,x+w-14,y+23);
 let sz=27;g.textAlign='left';do{g.font='800 '+sz+'px '+F}while(mt(nm)>w-42-mw&&--sz>14);g.fillText(nm,x+14,y+23);
 const s0=S.score[0]+' \\u2013 '+S.score[1];g.textAlign='center';g.font='800 17px '+F;g.fillStyle='#ffe600';g.fillText(s0,x+w/2,y+61);const sw=mt(s0)/2+12;
 for(const i of[0,1]){const n=TM[i][0];let z=14;g.textAlign=i?'left':'right';g.fillStyle=i==t?'#ffffff':'#aeb8cc';do{g.font='700 '+z+'px '+F}while(mt(n)>w/2-sw-10&&--z>9);g.fillText(n,x+w/2+(i?sw:-sw),y+61)}
 g.restore()}
function txt(t,x,y,sz,c){""")
one("if(lg)txt((lg.fn||lg.nm)+' '+lg.min+\"'\",VW/2,118,16,'#fff')}","if(lg)maalskilt(lg)}")

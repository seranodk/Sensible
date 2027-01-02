# ---- 0.133: bolden bliver i hænderne dér, hvor den blev grebet, til målmanden rejser sig
one("if(q.ty==3){if(p.dvT>0){const D=dykMaal(p),R=D.op>.5?0:D.r;m=D.op>.5?[p.x+D.u*3,p.y-13]:[p.x+Math.sin(D.an)*R,p.y-7-D.hg-Math.cos(D.an)*R]}else{const u=gled(1-(q.n-a)/11);m=[p.x+c*5*u,p.y-13-6*u]}}",
"""if(q.ty==3){const px=p.x,py=p.y-7;if(p.dvT>0){const D=dykMaal(p),w=D.op>.5?gled((D.op-.5)*2.4):0,an=D.op>.5?D.u*.74:D.an,sn=Math.sin(an),cs=-Math.cos(an),hy=D.op>.5?0:D.hg;
  // afvigelsen fra hænderne i grebsøjeblikket glider ud over få billeder
  if(!q.af){const vx=q.x-px,vy=q.y-5-q.z*1.1-(py-hy);q.af=[vx*sn+vy*cs-D.r,-vx*cs+vy*sn]}const f=1-gled(a/9),r=D.r+q.af[0]*f,s2=q.af[1]*f;
  const ax=px+sn*r-cs*s2,ay=py-hy+cs*r+sn*s2;m=[ax+(p.x+D.u*3-ax)*w,ay+(p.y-13-ay)*w]}else{const u=gled(1-(q.n-a)/11);m=[p.x+c*5*u+(p.dvx||0)*3*(1-u),p.y-13-6*u]}}""")
one("const k=gled((a+.6)/4);return[","{const b=ball,e=gled((a-q.n+7)/7);m=[m[0]+(b.x-m[0])*e,m[1]+(b.y-19.7-m[1])*e]}if(q.ty==3)return m;const k=gled((a+.6)/4);return[")
one("ind=ho?gled((ph-nf-3)/7):0;","i0=ho&&ho.i0||0,ind=ho?i0+(1-i0)*gled((15-dT)/10):0;")
one("if(q.ty==3)q.a=Math.atan2(p.t?1:-1,0);p.gr=q;p.grK=0}","if(q.ty==3){q.a=Math.atan2(p.t?1:-1,0);p.gr=q;const D=dykMaal(p),R=(q.x-p.x)*Math.sin(D.an)-(q.y-5-q.z*1.1-(p.y-7-D.hg))*Math.cos(D.an);q.i0=clamp((29-clamp(R,11,29))/(p.t?22:17),0,1)}p.gr=q;p.grK=0}")

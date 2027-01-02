# ---- 0.140: målmanden går ud mod en friløber, og løse bolde tæt på tages lettere
one("function gkAI(p,o){","""// fri er manden med bolden, når ingen forsvarer står mellem ham og målet
function friMand(p,o){if(!o||o.t==p.t||o.gk||o.th||S.fk||S.cor||S.freeze>0)return false;const gy=p.t?T:B,inw=p.t?1:-1,dd=inw*(o.y-gy);if(dd<20||dd>(p.ud9?430:360)||Math.abs(o.x-W/2)>PH+20+dd*.25)return false;const ux=W/2-o.x,uy=gy-o.y,l=Math.hypot(ux,uy)||1;
 for(const q of P){if(q.t!=p.t||q.gk||q.stun>10)continue;const a=((q.x-o.x)*ux+(q.y-o.y)*uy)/l,s=Math.abs((q.x-o.x)*uy-(q.y-o.y)*ux)/l;if(a>14&&a<l&&s<26+a*.14)return false}return true}
// målmanden mindsker vinklen: løber ud på linjen mellem bold og mål, bliver stor og går i fødderne, når der er tæt på
const UDM=112;
function gkUd(p,o){const b=ball,gy=p.t?T:B,inw=p.t?1:-1,L=Math.hypot(b.x-W/2,b.y-gy)||1,ux=(b.x-W/2)/L,uy=(b.y-gy)/L,d=dist(p,b);p.ud9=S.cf;
 if(d<42&&inw*(b.y-gy)<PD){p.st1=(p.st1||0)+1;go(p,b.x+b.vx*2,b.y+b.vy*2,.72);if(d<25&&o.prot<=26&&Math.random()<clamp((p.t&&!TWO?[.02,.035,.05][DIFF]:.045)*gkF(p),.012,.08)){o.cool=34;o.stun=8;ball.last=o.t;b.vx*=.4;b.vy*=.4;p.svT=S.cf;p.svx=b.x-p.x;p.svy=b.y-p.y;p.svz=b.z;st9('rd',p.t);setOwner(p);p.lbl=S.cf}return true}
 p.st1=0;const gap=clamp(L*.42,62,140),ud=clamp(L-gap,20,UDM),nu=(p.x-W/2)*ux+(p.y-gy)*uy,m=Math.max(ud,Math.min(nu,L-58,UDM));
 go(p,clamp(W/2+ux*m,W/2-PH+30,W/2+PH-30),gy+uy*m,1.12);if(p.ix==0&&p.iy==0||Math.hypot(W/2+ux*m-p.x,gy+uy*m-p.y)<5){const dl=Math.hypot(b.x-p.x,b.y-p.y)||1;p.dx=(b.x-p.x)/dl;p.dy=(b.y-p.y)/dl}return true}
function gkAI(p,o){""")
one("const yr=gy+inw*clamp(inw*(p.y-gy),0,30),","const yr=gy+inw*clamp(inw*(p.y-gy),0,S.cf-(p.ud9||-99)<50?172:30),")
one("&&S.cf-p.seen>=10){const f=","&&S.cf-p.seen>=(S.cf-(p.ud9||-99)<50?6:10)){const f=")
one(" const gcx=W/2,ddy=Math.max(40,"," if(S.mode=='play'&&friMand(p,o)&&gkUd(p,o))return;if(o&&o.t!=p.t&&S.cf-(p.ud9||-99)>12)p.ud9=0;\n // løs bold i feltet: målmanden henter den, hvis han er først\n if(!o&&S.mode=='play'&&!S.cor&&!S.fk&&b.z<12&&Math.hypot(b.vx,b.vy)<5.5&&Math.abs(b.x-W/2)<PH-10&&inw*(b.y-gy)>0&&inw*(b.y-gy)<PD-15&&p.cool<=0&&!(b.isPass&&b.last==p.t)){const lx=b.x+b.vx*9,ly=b.y+b.vy*9,mi=Math.hypot(lx-p.x,ly-p.y);let an=1e9;for(const q of P)if(q.t!=p.t&&q.stun<=0)an=Math.min(an,Math.hypot(lx-q.x,ly-q.y));if(mi<an*.92){go(p,lx,ly,1.12);return}}\n const gcx=W/2,ddy=Math.max(40,")
# tættere kontakt med løse bolde
one("return b.z<10?25:22}}return 12.5}","return b.z<10?25:22}}if(!b.owner&&!p.gk){const hu=p===ctl||p===ctl2,rel=Math.hypot(b.vx-p.vx,b.vy-p.vy),lo=clamp((7-rel)/5,0,1);return(hu?15:12.5)+lo*(hu?8.5:p.t&&!TWO?[1.5,4.5,5.5][DIFF]:3.5)}return 12.5}")
one("dq<(sl?26:14)&&Math.random()","dq<(sl?26:q===ctl||q===ctl2?17:14)&&Math.random()")
# slipper man styrepinden ved en løs bold lige ved siden af, tager spilleren selv det sidste skridt
one("if(c.pbT>0)c.pbT--}","if(m<=.1&&!ball.owner&&S.mode=='play'&&ball.z<9&&!c.gk&&!(c.cool>0)&&!(ball.isPass&&ball.last==c.t&&ball.tgt!==c)){const bx=ball.x+ball.vx*5-c.x,by=ball.y+ball.vy*5-c.y,bl=Math.hypot(bx,by);if(bl<62&&bl>4){c.ix=bx/bl*.9;c.iy=by/bl*.9;c.dx=bx/bl;c.dy=by/bl}}if(c.pbT>0)c.pbT--}")
# ude foran målet dækker han vinklen med kroppen, men har kortere tid til at reagere
one("const KGG=TWO?1:p.t==0?1.5:[1.05,1.38,1.42][DIFF];","const ud8=S.cf-(p.ud9||-99)<40&&Math.abs(p.y-(p.t?T:B))>70,KGG=ud8?UDK:TWO?1:p.t==0?1.5:[1.05,1.38,1.42][DIFF];")
one("p.react=Math.random()<Math.min(.94,","p.react=Math.random()<(S.cf-(p.ud9||-99)<40?UDR:1)*Math.min(.94,")
one("const UDM=112;","const UDM=95,UDK=.85,UDR=.5;")
# dobbelt så meget skru på frispark
one("const FKCV=[-.008,-.0045,0,.0045,.008]","const FKCV=[-.016,-.009,0,.009,.016]")

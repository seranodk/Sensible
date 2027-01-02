# ---- 0.138: længere boldbesiddelser
# 1. ro på bolden lige efter en modtagelse
one("p.prot=18;","p.prot=TWO?24:p.t?[2,4,5][DIFF]:32;")
one("!(o.prot>0&&(o.t==0||TWO))","!(o.prot>0)")
# 3. én medspiller kommer altid bolden i møde i et frit rum
one("function loeb9(){","""const ST9=[null,null];
function stoet9(){for(const t of[0,1]){const d=t?1:-1,o=ball.owner,L=P.filter(p=>p.t==t&&!p.gk);if(S.mode!='play'||S.cor||S.ob||S.fk||!o||o.t!=t||o.gk){ST9[t]=null;continue}
 const q=ST9[t];if(q&&q.p!==o&&!q.p.rn&&q.p!==ctl&&q.p!==ctl2&&S.cf<q.e&&dist(q.p,o)<230&&fri9(o,q.p.x,q.p.y)[0]>12)continue;ST9[t]=null;let be=null,bs=-1e9;
 for(const p of L){if(p===o||p===ctl||p===ctl2||p.rn||p.stun>0)continue;const dd=dist(p,o);if(dd<40||dd>300)continue;
  for(const w of[0,.55,-.55,1.1,-1.1]){const a=Math.atan2(p.y-o.y,p.x-o.x)+w,r=clamp(dd,85,135),x=clamp(o.x+Math.cos(a)*r,34,W-34),y=clamp(o.y+Math.sin(a)*r,T+50,B-50),f=fri9(o,x,y)[0],sp=plads9(t,x,y);if(f<14||sp<26)continue;const s=2*Math.min(f,30)+Math.min(sp,80)-.45*Math.hypot(x-p.x,y-p.y)+d*(y-o.y)*.06;if(s>bs){bs=s;be={p,x,y}}}}
 if(be)ST9[t]={p:be.p,x:be.x,y:be.y,e:S.cf+45}}}
function loeb9(){stoet9();""")
one("}else if(p.rn&&o&&o.t==p.t){","}else if(ST9[p.t]&&ST9[p.t].p===p&&o&&o.t==p.t){go(p,ST9[p.t].x,ST9[p.t].y,(p.t&&!TWO)?.95:1.03)}else if(p.rn&&o&&o.t==p.t){")
# 4. kun én presser, den næste dækker rummet bagved
one("o.y-inw*46,(p.t&&!TWO)?.75:.95)","o.y-inw*82,(p.t&&!TWO)?.8:.95)")
one("const mk=new Set();for(const p of P){if(p===ctl||p===ctl2)continue;p.ix=p.iy=0;","if(ch0&&o&&o.t==1&&ctl&&!ctl.gk&&ctl.stun<=0&&dist(ctl,ball)<110&&Math.abs(ball.y-B)>820)ch0=null;const mk=new Set();for(const p of P){if(p===ctl||p===ctl2)continue;p.ix=p.iy=0;")
# målmændene
one("DQ=[.26,.8,.95]","DQ=[.3,1.06,1.12]")
one("[1,1.14,1.2][DIFF]","[1.05,1.38,1.42][DIFF]")
one("[.65,.45,.35][DIFF]","[.76,.6,.5][DIFF]")
one("felt?.011:dg<430?.055:.022","felt?.035:dg<430?.36:.15")
one("(o.t?.05:.2)","(o.t?.07:.75)")
one("?(o.t?.07:.75):.02)","?(o.t?.07:.75):(o.t?.03:.12))")
# computeren afleverer, før den bliver taget
one("nd<(p.t&&!TWO?[38,48,55][DIFF]:38)&&p.aiT>(p.t&&!TWO?[30,16,10][DIFF]:30)&&Math.random()<(p.t&&!TWO?[.07,.1,.14][DIFF]:.07)","nd<(p.t&&!TWO?[40,56,62][DIFF]:38)&&p.aiT>(p.t&&!TWO?[26,12,8][DIFF]:30)&&Math.random()<(p.t&&!TWO?[.08,.15,.2][DIFF]:.07)")
one("((q.t&&!TWO)?.045:.065)","((q.t&&!TWO)?.045:.05)")
one(">.3?.6:.38)){foul(q,o);return}",">.3?(q.t&&!TWO?.85:.6):(q.t&&!TWO?.7:.38))){foul(q,o);return}")
one("S.cf-(S.pcT||-999)<170","S.cf-(S.pcT||-999)<120")
# pauseknap som tre diskrete streger øverst til højre, og spillernavnet i midten
i=h.index("#pb{position:fixed;");j=h.index("}",i)+1
h=h[:i]+"#pb{position:fixed;right:0;top:0;width:44px;height:44px;z-index:20;border:0;background:none;display:none;cursor:pointer;padding:0;-webkit-tap-highlight-color:transparent;touch-action:manipulation}#pb i{position:absolute;left:12px;width:20px;height:2.5px;border-radius:2px;background:#fff;opacity:.85;box-shadow:0 1px 2px rgba(0,0,0,.6)}#pb i:nth-child(1){top:14px}#pb i:nth-child(2){top:20.5px}#pb i:nth-child(3){top:27px}"+h[j:]
one("pbn.textContent='PAUSE';","pbn.innerHTML='<i></i><i></i><i></i>';")
one("function inMatch(){return mn","// knappen følger tavlens højde, også når banen ikke fylder hele skærmen\nfunction pbPos(){if(!cv.getBoundingClientRect)return;const r=cv.getBoundingClientRect(),s=r.width/VW;if(!(s>0))return;pbn.style.top=Math.max(0,r.top+23*s-22)+'px';pbn.style.right=Math.max(0,innerWidth-r.right+4*s)+'px'}\naddEventListener('resize',()=>setTimeout(pbPos,60));\nfunction inMatch(){return mn")
one("g.font='800 19px '+TVF;const w=Math.min(150,tvM(nm))+46,x=VW-8-w,","const lo=X+BR+8,hi=VW-50,mx=Math.min(150,hi-lo-46);g.font='800 19px '+TVF;const w=Math.min(mx,tvM(nm))+46,x=clamp(VW/2-w/2,lo,hi-w),")
one("F(nm,x+38,y9,19,tx,'left',150)","F(nm,x+38,y9,19,tx,'left',mx)")
one("pbn.style.display=(inMatch()&&!PAUSED&&S.intro<188&&S.mode=='play')?'block':'none';","{const v=(inMatch()&&!PAUSED&&S.intro<188&&S.mode=='play')?'block':'none';if(pbn.style.display!=v){pbn.style.display=v;if(v=='block')pbPos()}}")

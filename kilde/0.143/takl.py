# ---- 0.142: computerens tacklinger er mindre sikre, og dens målmand er lidt svagere
one("function foul(q,o){","""// en glidende tackling får ét forsøg, og driblestærke spillere slipper oftere fri
function glid9(q,o){if(q.sfw||dist(q,o)>20)return 0;q.sfw=1;const a=q.st&&q.st.fo||75,b=o.st&&!o.st.gk?(o.st.af+o.st.fa)/2:75;return clamp(GLV[DIFF]+(a-b)/250,.08,.5)}
const GLV=[.14,.22,.36],STV=[.014,.02,.034],GLP=[300,220,150];
function foul(q,o){""")
one("(sl?(q.t&&!TWO?.1:.3):Math.min(.14,((q.t&&!TWO)?.045:.05)","(sl?(q.t&&!TWO?glid9(q,o):.3):Math.min(.14,((q.t&&!TWO)?STV[DIFF]:.05)")
one("if(p.slide<=0)p.sfd=0;","if(p.slide<=0)p.sfd=p.sfw=0;")
one("S.cf-(S.pcT||-999)<120)return false;","S.cf-(S.pcT||-999)<GLP[DIFF])return false;")
one("DQ=[.3,1.06,1.12]","DQ=[.28,.96,1.06]")
one("[1.05,1.38,1.42][DIFF]","[1,1.22,1.34][DIFF]")
# computerens målmand når ikke helt alle skud i siden: bolden smutter forbi fingerspidserne
one("if(Math.random()<lg9*((1-gq(p))","if(p.t==1&&!TWO&&sp>5&&!cen&&Math.random()<lg9*GKS[DIFF]){p.cool=10;return}if(Math.random()<lg9*((1-gq(p))")
one("const GLV=","const GKS=[.2,.2,.08],GLV=")
# reaktionstid i billeder, før computerens målmand flytter sig mod et skud
one("S.cf-p.seen>=(S.cf-(p.ud9||-99)<50?6:10)","S.cf-p.seen>=(S.cf-(p.ud9||-99)<50?6:10)+(p.t&&!TWO?GKR[DIFF]:0)")
one("const GKS=","const GKR=[3,2,1],GKS=")

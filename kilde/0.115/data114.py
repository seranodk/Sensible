# Stadions i kompasretninger. left = den side, hvor udskiftningsbænkene er
# (navn, stadion, pladser, left, dybde N/E/S/W, ringe, tag 0-1, hjørner, sæder, udeafsnit, fans, ekstra)
W='W';E='E';S='S';N='N'
ALLE=[
('Arsenal','Emirates Stadium',60704,W,(1.8,1.86,1.8,1.86),(3,3,3,3),(.62,)*4,2,['#d7141f'],[(S,E,.28,'n')],(N,'C',.8,'NORTH BANK'),dict(om='by',rf='#dfe4ea',sp=58,bc='#9c1018',gl=(.45,.45,.45,.45),tx=dict(N='ARSENAL',E='ARSENAL',S='CLOCK END',W='ARSENAL'),lys='r')),
('Aston Villa','Villa Park',36887,W,(.4,1.3,1.85,1.5),(1,2,2,2),(0,.7,.62,.72),0,['#7b003c','#95bfe5'],[(E,N,.32)],(S,'C',.9,'HOLTE END'),dict(om='by',rf='#6f7480',sp=52,bc='#7b003c',lys='s',by='byggeplads')),
('Bournemouth','Vitality Stadium',12357,W,(.66,.62,.6,.76),(1,1,1,1),(.7,.62,.6,.75),0,['#c5161d','#1b1b1e'],[(E,S,.3)],(N,'C',.8,'NORTH STAND'),dict(om='skov',rf='#a4acb7',sp=34,lys='mt')),
('Brentford','Gtech Community Stadium',17250,S,(.92,.8,.9,1.1),(1,1,1,1),(.8,.75,.76,.85),1,[['#d3202a','#f3c51d','#8d939c','#e9ebee','#23262d']],[(E,N,.4)],(W,'C',.85,'WEST STAND'),dict(om='by',rf='#2f343d',sp=40,rail='right',lys='r')),
('Brighton','American Express Stadium',32176,W,(1.05,1.35,1.05,1.7),(1,2,1,3),(.66,.74,.66,.8),2,['#0057b8','#0057b8'],[(S,E,.62)],(N,'C',.8,'NORTH STAND'),dict(om='skov',rf='#f0f3f6',sp=36,bc='#0057b8',lys='r')),
('Chelsea','Stamford Bridge',40044,E,(1.4,1.75,1.25,1.6),(2,3,2,2),(.7,.62,.7,.72),0,['#034694'],[(S,E,.36)],(N,'C',.85,'MATTHEW HARDING STAND'),dict(om='by',rf='#59616d',sp=62,bc='#034694',gl=(0,.6,0,.62),by='hotel',lys='r')),
('Coventry City','Coventry Building Society Arena',32609,W,(1.12,1.12,1.12,1.5),(1,1,1,2),(.66,.66,.66,.76),2,['#6cb4ee'],[(S,W,.46)],(N,'C',.7,'SKY BLUES'),dict(om='park',rf='#d6dce4',sp=46,gl=(0,0,0,.52),lys='r')),
('Crystal Palace','Selhurst Park',25194,W,(.52,1.05,1.55,1.05),(1,1,2,1),(.4,.85,.6,.8),0,['#1b458f','#c4122e'],[(E,N,.34)],(S,'C',.9,'HOLMESDALE'),dict(om='by',rf='#8b8f98',sp=40,bc='#1b458f',gl=(.4,0,0,0),lys='m')),
('Everton','Hill Dickinson Stadium',52769,W,(1.45,1.65,1.95,1.75),(2,2,1,3),(.7,.74,.66,.78),1,['#1a3f97'],[(N,E,.3,'n')],(S,'C',.94,'SOUTH STAND'),dict(om='by',rf='#79828f',sp=30,bc='#003399',vand='left',lys='r')),
('Fulham','Craven Cottage',28107,E,(1.02,.78,1.02,1.45),(1,1,1,2),(.6,.95,.6,.6),0,['#23262d','#e9ebee'],[(S,W,.5)],(N,'C',.8,'HAMMERSMITH END'),dict(om='by',rf='#5e656f',sp=44,vand='right',by='cottage',lys='m')),
('Hull City','MKM Stadium',24983,W,(.98,.98,.98,1.45),(1,1,1,2),(.6,.6,.6,.74),2,['#f5a12d','#1b1b1e'],[(N,E,.26),(E,N,.12)],(S,'C',.7,'THE TIGERS'),dict(om='park',rf='#e7ebef',sp=38,lys='r')),
('Ipswich Town','Portman Road',30056,W,(1.3,1.3,1.22,1.5),(2,2,2,2),(.62,.7,.62,.8),0,['#1f4fa6'],[(E,S,.36)],(N,'C',.85,'SIR BOBBY ROBSON STAND'),dict(om='by',rf='#737c8a',sp=48,bc='#0044aa',lys='m')),
('Leeds United','Elland Road',37633,W,(1.3,1.95,1.12,1.42),(1,2,1,2),(.68,.56,.68,.86),1,['#1d428a','#e9ebee'],[(W,S,.3)],(N,'C',.9,'THE KOP'),dict(om='park',rf='#d9dee5',sp=60,bc='#1d428a',lys='r')),
('Liverpool','Anfield',61276,W,(1.72,1.5,1.92,2.2),(2,2,1,3),(.66,.8,.7,.6),1,['#c8102e'],[(N,E,.42,'n')],(S,'C',.94,'THE KOP'),dict(om='by',rf='#575e68',sp=66,bc='#8a0f1e',gl=(0,0,0,.5),tx=dict(N='ANFIELD ROAD',E="YOU'LL NEVER WALK ALONE",W='LIVERPOOL'),lys='s')),
('Manchester City','Etihad Stadium',61038,W,(2.0,1.85,1.8,1.85),(3,3,3,3),(.6,.64,.62,.64),2,['#6cabdd'],[(S,E,.36)],(S,W,.58,'SOUTH STAND'),dict(om='park',rf='#eef1f5',sp=50,bc='#1c2c5b',kab='#ffffff',lys='r')),
('Manchester United','Old Trafford',74158,S,(2.45,1.9,1.2,1.9),(3,2,1,2),(.68,.74,.86,.74),1,['#c4161f'],[(S,E,.2),(E,S,.3)],(W,'C',.9,'STRETFORD END'),dict(om='by',rf='#e3e6ea',sp=56,bc='#a30d17',rail='left',tx=dict(N='SIR ALEX FERGUSON STAND',E='MANCHESTER UNITED',W='STRETFORD END'),lys='s')),
('Newcastle United',"St James' Park",52729,W,(2.2,1.02,1.45,2.2),(3,1,2,3),(.6,.8,.72,.6),1,['#5b616b','#23262d'],[(N,W,.42,'o')],(S,'C',.92,'GALLOWGATE'),dict(om='by',rf='#f1f4f7',sp=36,bc='#111111',lys='s')),
('Nottingham Forest','City Ground',31212,W,(1.42,1.32,1.12,1.02),(2,2,2,1),(.7,.66,.66,.9),0,['#d31a22'],[(S,E,.5,'n')],(N,'C',.9,'TRENT END'),dict(om='skov',rf='#7d838d',sp=50,vand='top',bc='#a8101a',lys='m')),
('Sunderland','Stadium of Light',48095,W,(1.75,1.35,1.35,1.8),(2,1,1,2),(.66,.72,.72,.68),1,['#e0202b','#e0202b'],[(N,'C',.62,'o')],(S,'C',.9,'ROKER END'),dict(om='park',rf='#d4dae2',sp=44,bc='#111111',gl=(0,0,0,.46),lys='r')),
('Tottenham Hotspur','Tottenham Hotspur Stadium',62850,W,(1.8,1.9,2.3,1.9),(3,3,1,3),(.66,.66,.55,.66),2,['#1d2a5c','#5b6478'],[(N,E,.3,'n')],(S,'C',.94,'SOUTH STAND'),dict(om='by',rf='#c9d0d9',sp=28,bc='#132257',gl=(.4,.4,0,.4),by='hane',lys='u')),
# Champions League
('Paris Saint-Germain','Parc des Princes',48229,W,(1.5,1.6,1.5,1.6),(2,2,2,2),(.95,.95,.95,.95),2,['#123a75','#c8102e'],[(N,W,.24)],(N,E,.7,'VIRAGE AUTEUIL'),dict(om='by',rf='#c8c3b8',sp=30,bc='#0d2a57',ribben='#aaa394',lys='r')),
('Barcelona','Spotify Camp Nou',62652,W,(2.35,2.35,2.35,2.35),(3,3,3,3),(0,0,0,.35),2,[['#a50044','#004d98']],[(N,E,.26)],(S,'C',.6,'GRADA D ANIMACIÓ'),dict(om='by',rf='#b7bdc6',sp=48,bc='#004d98',tom=.7,gitter='#aeb5bf',by='kraner',lys='ms')),
('Bayern München','Allianz Arena',75000,W,(2.05,2.05,2.05,2.05),(3,3,3,3),(.64,)*4,2,['#b9121f','#8f959e'],[(N,E,.4,'o')],(S,'C',.94,'SÜDKURVE'),dict(om='park',rf='#eef1f5',sp=26,bc='#dc052d',pude=1,lys='r')),
('Real Madrid','Santiago Bernabéu',83186,E,(2.3,2.2,2.3,2.35),(3,3,3,3),(.7,)*4,1,['#1f3f8f'],[(N,W,.45,'o')],(S,'C',.7,'GRADA FANS'),dict(om='by',rf='#c4cad3',sp=22,bc='#1b2a5b',lys='u')),
('Inter Milan','San Siro',75817,W,(2.25,1.5,2.25,2.25),(3,2,3,3),(.72,.8,.72,.72),1,dict(N='#1f8a43',E='#e8791c',S='#1f4fb0',W='#c3202c'),[(S,'C',.7,'o')],(N,'C',.94,'CURVA NORD'),dict(om='park',rf='#d8dce2',sp=150,dr='#c9252d',bc='#0b1a3f',by='sansiro',lys='r')),
('Napoli','Stadio Diego Armando Maradona',54732,W,(1.8,1.7,1.8,1.7),(2,2,2,2),(.66,)*4,2,['#1f7fd0'],[(N,E,.17),(E,N,.08)],(S,'C',.92,'CURVA B'),dict(om='by',rf='#a7b0bb',sp=24,bc='#0f5fa8',ribben='#8f98a4',lys='r')),
('Atlético Madrid','Riyadh Air Metropolitano',70692,W,(1.95,2.0,1.95,2.15),(3,3,3,3),(.72,)*4,2,[['#c8102e','#c8102e','#ffffff','#1f3f8f']],[(S,E,.36,'o')],(S,'C',.9,'FONDO SUR'),dict(om='park',rf='#fbfcfd',sp=30,bc='#1f2f6b',pude=1,kab='#d9dee5',lys='r')),
('Borussia Dortmund','Signal Iduna Park',81365,W,(1.9,1.9,2.45,1.9),(2,2,1,2),(.78,.78,.62,.78),1,['#f6d700','#23262d'],[(N,'C',.46,'n')],(S,'C',.97,'GELBE WAND'),dict(om='park',rf='#8a919c',sp=44,bc='#111111',st='S',by='pyloner',lys='r')),
('RB Leipzig','Red Bull Arena',47800,W,(1.55,1.7,1.55,1.7),(2,2,2,2),(.74,)*4,2,['#d8dce2','#c8102e'],[(S,E,.24),(E,S,.1)],(N,'C',.9,'SEKTOR B'),dict(om='skov',rf='#dfe4ea',sp=40,bc='#c8102e',st='N',lys='r')),
('Sporting CP','Estádio José Alvalade',52095,W,(1.62,1.7,1.62,1.7),(2,2,2,2),(.68,)*4,2,[['#0b7a45','#0b7a45','#f2d024','#ffffff','#23262d']],[(N,W,.28)],(S,'C',.9,'CURVA SUL'),dict(om='by',rf='#e9edf1',sp=42,bc='#006a3a',kab='#f2d024',lys='r')),
('Villarreal','Estadio de la Cerámica',23008,W,(.92,1.3,.95,1.12),(1,2,1,2),(.7,.62,.72,.8),1,['#ffe14d'],[(N,E,.18)],(S,'C',.6,'GROGUETS'),dict(om='by',rf='#f4d73a',sp=36,bc='#0b3d91',lys='r')),
('Roma','Stadio Olimpico',70634,W,(1.95,2.0,1.95,2.05),(1,2,1,2),(.72,)*4,2,['#1f5fae'],[(N,W,.26)],(S,'C',.92,'CURVA SUD'),dict(om='skov',rf='#f4f6f8',sp=30,bc='#8e1f2f',pude=1,ribben='#c9ced6',lys='r')),
('Real Betis','Estadio La Cartuja',70000,W,(1.95,2.0,1.95,2.05),(2,2,2,2),(.5,.62,.5,.72),2,['#1f8a4c','#e9ebee'],[(N,E,.2)],(S,'C',.85,'GRADA FANS'),dict(om='park',rf='#d6dbe2',sp=36,bc='#0b7a3b',lys='r')),
('VfB Stuttgart','MHPArena',60058,W,(1.75,1.7,1.8,1.95),(2,2,2,3),(.7,)*4,2,['#c8142a','#d8dce2'],[(S,E,.36)],(N,'C',.94,'CANNSTATTER KURVE'),dict(om='park',rf='#f7f5ee',sp=40,bc='#c8142a',pude=1,st='N',lys='r')),
('Porto','Estádio do Dragão',50033,W,(1.35,1.8,1.35,1.9),(1,2,1,3),(.66,.74,.66,.74),1,['#1f4fb0'],[(N,E,.3)],(S,'C',.9,'TRIBUNA SUL'),dict(om='by',rf='#eef2f6',sp=34,bc='#003893',pude=1,lys='r')),
]
UR='NESW'
def vend(left):   # kompas -> skærmside
    i=UR.index(left);return{UR[i]:'left',UR[(i+1)%4]:'top',UR[(i+2)%4]:'right',UR[(i+3)%4]:'bottom'}
def js(v):
    if isinstance(v,str):return"'"+v.replace("'","\\'")+"'"
    if isinstance(v,(list,tuple)):return'['+','.join(js(x) for x in v)+']'
    return repr(v)
BYG={'hane':"[{t:'hane',f:D=>[W/2,BY1+D[3]*.84]}]",'byggeplads':"[D=>[BX0+60,BY0-D[2]-42,W-40,26,'#8a7f6d']]",
'hotel':"[D=>[BX0+90,BY0-D[2]-54,300,40,'#a9785c','HOTEL']]",
'cottage':"[{t:'hytte',f:D=>[BX0-D[0]+4,BY0-Math.min(96,D[2]),D[0]-10,Math.min(88,D[2]-8)]}]",
'kraner':"[{t:'kran',f:D=>[BX0-D[0]*.55,BY0-D[2]*.55,120]},{t:'kran',f:D=>[BX1+D[1]*.6,BY1+D[3]*.55,120]},{t:'kran',f:D=>[BX1+D[1]*.6,BY0-D[2]*.5,120]}]",
'sansiro':"[...[[0,0],[1,0],[0,1],[1,1]].map(([a,b])=>({t:'taarn',r:34,c:'#c9252d',f:D=>[a?BX1+D[1]*.8:BX0-D[0]*.8,b?BY1+D[3]*.86:BY0-D[2]*.86]})),...[.3,.7].flatMap(u=>[{t:'taarn',r:19,f:D=>[BX0+(BX1-BX0)*u,BY0-D[2]-6]},{t:'taarn',r:19,f:D=>[BX0+(BX1-BX0)*u,BY1+D[3]+6]}]),...[.25,.5,.75].map(u=>({t:'taarn',r:19,f:D=>[BX0-D[0]-6,BY0+(BY1-BY0)*u]}))]",
'pyloner':"[...[[0,0],[1,0],[0,1],[1,1]].flatMap(([a,b])=>[{t:'pylon',f:D=>[a?BX1+D[1]*.5:BX0-D[0]*.5,b?BY1+D[3]+16:BY0-D[2]-16,0,b?-1:1]},{t:'pylon',f:D=>[a?BX1+D[1]+16:BX0-D[0]-16,b?BY1+D[3]*.45:BY0-D[2]*.45,a?-1:1,0]}])]"}
LYSD={'r':lambda d:"{k:'r',L:%d,R:%d,T:%d,B:%d}"%(max(8,d[0]*7),max(8,d[1]*7),max(4,d[2]*4),max(4,d[3]*4)),'u':lambda d:"{k:'u',L:16,R:16,T:9,B:9,kr:1}",'s':lambda d:"{k:'s',L:6,R:6,T:4,B:4,rk:2,sj:4}",'m':lambda d:"{k:'m',h:112,rk:4,sj:4}",'mt':lambda d:"{k:'m',h:92,rk:3,sj:3,tynd:1}",'ms':lambda d:"{k:'r',L:9,R:9,T:5,B:5}"}
TN=[20,18,16,22,20,24,20,18,22,16,20,18,20,20,22,24,20,18,20,26,22,20,24,24,20,18,22,20,24,22,18,20,20,24,18]
SPJ=[];SLJ=[];LYJ=[]
for n,(navn,sta,cap,left,dyb,tr,rc,hj,sd,ude,fan,x) in enumerate(ALLE):
    v=vend(left);inv={s:k for k,s in v.items()};R=['left','right','top','bottom'];o=lambda t:[t[UR.index(inv[r])] for r in R]
    def zone(z):
        sd_=v[z[0]];l=z[2]
        if z[1]=='C':a,b=(1-l)/2,(1+l)/2
        elif v[z[1]] in('left','top'):a,b=0,l
        else:a,b=1-l,1
        return[sd_,round(a,3),round(b,3)]
    if isinstance(sd,dict):sd=[sd[inv[r]] for r in R]
    elif isinstance(sd[0],list):sd=[sd[0]]
    elif len(sd)==2:sd=[[sd[0]]*5+[sd[1]]]   # få sæder i anden farve
    fz=zone(fan)+[fan[3]]
    A=[zone(z)+([z[3]] if len(z)>3 else []) for z in ude];d=o(dyb);T4=[4 if t==3 else t for t in o(tr)]
    f=["d:"+js(d),"cn:"+js([hj]*4),"tr:"+js(T4),"rc:"+js(o(rc)),"sd:"+js(sd),"fan:"+js(fz),"fs:1"]
    tx=x.get('tx',{});f.append("tx:"+js([tx.get(inv[r],0) for r in R]))
    if x.get('gl'):f.append("gl:"+js([0 if not q else .42 if t==4 else .3 if t==2 else q for q,t in zip(o(x['gl']),T4)]))
    if x.get('st'):f.append("st:"+js([1 if inv[r]==x['st'] else 0 for r in R]))
    for k in('om','rf','sp','bc','vand','rail','kab','tom','gitter','pude','ribben','dr'):
        if k in x:f.append(k+":"+js(x[k]))
    if x.get('by'):f.append("by:"+BYG[x['by']])
    SPJ.append(js(navn)+":{"+",".join(f)+"}")
    SLJ.append(js([navn,sta,TN[n],cap,A]))
    LYJ.append(js(navn)+":"+LYSD[x['lys']](d))

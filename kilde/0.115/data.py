# Stadions 0.115: større, flere kendetegn og ti nye Champions League-hold
src=open(__file__.replace('data.py','data114.py')).read()
exec(src[:src.index("UR='NESW'")])
W,E,S,N='WESN'
NYE=[
('Galatasaray','RAMS Park',53978,W,(2.7,2.7,2.7,2.9),(3,3,3,3),(.66,)*4,2,['#b01217','#f7b500'],[(S,E,.3,'o')],(N,'C',.9,'ULTRASLAN'),dict(om='by',rf='#e9edf1',sp=40,bc='#a90432',lys='r')),
('Feyenoord','De Kuip',47500,W,(2.5,2.5,2.5,2.5),(2,2,2,2),(.78,.8,.78,.8),3,['#c8142a','#23262d'],[(S,'C',.32,'o')],(N,'C',.8,'HET LEGIOEN'),dict(om='park',rf='#c3c8cf',sp=26,bc='#111111',lys='m')),
('PSV','Philips Stadion',35119,S,(1.9,1.9,2.1,1.9),(2,2,2,2),(.74,)*4,1,['#d3202a','#e9ebee'],[(W,N,.26,'o')],(E,'C',.9,'LIGHTTOWN MADNESS'),dict(om='by',rf='#eceff3',sp=44,bc='#d3202a',lys='r')),
('Fenerbahçe','Şükrü Saracoğlu',47430,W,(2.5,2.5,2.5,2.6),(2,2,2,2),(.74,)*4,1,['#1c2c6b','#ffe500'],[(N,E,.36,'n')],(S,'C',.9,'GENÇ FENERBAHÇELİLER'),dict(om='by',rf='#d5dae2',sp=40,bc='#14204f',lys='r')),
('Club Brugge','Jan Breydelstadion',29062,W,(1.5,1.6,1.5,1.7),(2,2,2,2),(.5,.8,.5,.85),0,['#1b5fae','#1b1b1e'],[(S,E,.28,'n')],(N,'C',.9,'NOORDTRIBUNE'),dict(om='skov',rf='#aab1bc',sp=40,bc='#0d57a5',lys='m')),
('Lens','Stade Bollaert-Delelis',38223,S,(2.1,2.0,2.2,2.1),(2,2,2,3),(.8,.8,.78,.8),0,['#d3202a','#f7c600'],[(W,S,.36,'n')],(N,'C',.9,'KOP MAREK'),dict(om='by',rf='#dfe3e9',sp=46,bc='#c4161f',lys='s')),
('Como','Stadio Giuseppe Sinigaglia',12379,S,(.55,.8,.95,.8),(1,1,1,1),(0,0,.9,0),0,['#1c4fa0','#e9ebee'],[(E,N,.4)],(W,'C',.9,'CURVA COMO'),dict(om='by',rf='#d2c6ae',sp=36,vand='right',lys='mt')),
('Lille','Stade Pierre-Mauroy',50186,W,(2.6,2.7,2.6,2.7),(3,3,3,3),(.8,.8,.8,.8),2,[['#8d939c','#c8142a','#e9ebee','#5b616b']],[(S,E,.3,'n')],(N,'C',.9,'LES DOGUES'),dict(om='park',rf='#d9dee6',sp=54,bc='#c8142a',lys='r')),
('Slavia Praha','Fortuna Arena',19370,W,(1.05,1.15,1.05,1.3),(1,2,1,2),(.72,)*4,2,['#c8142a','#e9ebee'],[(E,S,.24,'n')],(N,'C',.94,'TRIBUNA SEVER'),dict(om='by',rf='#eef1f4',sp=34,bc='#c8142a',kab='#c8142a',lys='r')),
('Bodø/Glimt','Aspmyra Stadion',8270,W,(.5,.62,.5,.72),(1,1,1,1),(.7,.8,.7,.85),0,['#ffd900','#23262d'],[(E,N,.26)],(E,S,.62,'DEN GULE HORDE'),dict(om='by',rf='#7d858f',sp=34,vand='top',lys='mt')),
]
A={a[0]:a for a in ALLE+NYE};ALLE=ALLE+NYE
PKT=[(8,.62),(12.4,.82),(17,1.05),(25,1.4),(30,1.62),(38,2.15),(48,2.6),(53,2.8),(61,3.1),(70,3.4),(75,3.55),(83,3.75),(99,4)]
def dybde(cap):
    c=cap/1000
    for(a,x),(b,y)in zip(PKT,PKT[1:]):
        if c<=b:return x+(y-x)*max(0,c-a)/(b-a)
    return 4
# hjørneform 3 = oval skål. tt: tagtype. fagv: stor drager på siden. bog: bogstaver i tribunen (side, tekst, bund, skrift)
R,H,G='#c8102e','#ffffff','#f2c400'
KEND={
'Arsenal':dict(cn=3,ov=230,tt='glas',fagv='WE',fc='#f4f6f9'),
'Aston Villa':dict(bog=(E,'ASTON VILLA','#7b003c','#95bfe5')),
'Bournemouth':dict(bog=(E,'AFCB','#c5161d',H)),
'Brentford':dict(),
'Brighton':dict(cn=3,ov=120,tt='glas',fagv='WE',bog=(E,'ALBION','#0057b8',H)),
'Chelsea':dict(fagv='W',tt='glas',bog=(W,'CHELSEA FC','#034694',H)),
'Coventry City':dict(bog=(E,'SKY BLUES','#6cb4ee','#1c2c5b')),
'Crystal Palace':dict(bog=(E,'PALACE','#1b458f','#e0263c')),
'Everton':dict(tt='metal',bog=(E,'EVERTON','#003399',H)),
'Fulham':dict(bog=(W,'FULHAM FC','#1b1b1e',H)),
'Hull City':dict(bog=(E,'HULL CITY','#f5a12d','#1b1b1e')),
'Ipswich Town':dict(bog=(E,'IPSWICH','#1f4fa6',H)),
'Leeds United':dict(fagv='E',bog=(E,'LEEDS UNITED','#1d428a',H)),
'Liverpool':dict(fagv='W',fc='#c8102e',bog=(E,'LFC','#c8102e',H)),
'Manchester City':dict(cn=3,ov=210,tt='glas',bog=(E,'MAN CITY','#6cabdd',H)),
'Manchester United':dict(tt='glas',bog=(N,'MANCHESTER UNITED','#c4161f',H)),
'Newcastle United':dict(tt='glasalt',fagv='NW',bog=(E,'NEWCASTLE UNITED','#1b1b1e',H)),
'Nottingham Forest':dict(bog=(E,'FOREST','#d31a22',H)),
'Sunderland':dict(fagv='NW',bog=(E,'SUNDERLAND','#e0202b',H)),
'Tottenham Hotspur':dict(cn=3,ov=170,tt='metal'),
'Paris Saint-Germain':dict(cn=3,ov=190,tt='beton',bog=(E,'PARIS','#123a75',H)),
'Barcelona':dict(cn=3,ov=230,bog=(E,'MÉS QUE UN CLUB','#004d98','#f2c400')),
'Bayern München':dict(cn=3,ov=230,bog=(E,'FC BAYERN MÜNCHEN','#c8102e',H)),
'Real Madrid':dict(tt='metal'),
'Inter Milan':dict(),
'Napoli':dict(cn=3,ov=250,bane='#a8503a',ribber=1),
'Atlético Madrid':dict(cn=3,ov=250,tt='sejl',bog=(E,'ATLÉTICO DE MADRID','#c8102e',H)),
'Borussia Dortmund':dict(tt='glas',bog=(E,'BORUSSIA','#fde100','#111111')),
'RB Leipzig':dict(cn=3,ov=230,tt='glas',bog=(E,'RB LEIPZIG','#d8dce2',R)),
'Sporting CP':dict(cn=3,ov=170,bog=(E,'SPORTING','#0b7a45',H)),
'Villarreal':dict(bog=(E,'VILLARREAL','#ffe14d','#0b3d91')),
'Roma':dict(cn=3,ov=250,tt='sejl',bane='#2b62a8'),
'Real Betis':dict(cn=3,ov=250),
'VfB Stuttgart':dict(cn=3,ov=230,tt='sejl',bog=(E,'VFB STUTTGART','#e9ebee',R)),
'Porto':dict(cn=3,ov=130,tt='glas',bog=(E,'FC PORTO','#1f4fb0',H)),
'Galatasaray':dict(cn=3,ov=140,tt='glas',bog=(E,'GALATASARAY','#a90432','#f7b500')),
'Feyenoord':dict(cn=3,ov=240,ribben='#8f98a4',bog=(E,'FEYENOORD','#c8142a',H)),
'PSV':dict(tt='glas',fagv='SN',fc='#d3202a',bog=(N,'PSV EINDHOVEN','#d3202a',H)),
'Fenerbahçe':dict(tt='glas',fagv='NESW',fc='#f7d400',bog=(E,'FENERBAHÇE','#14204f','#ffe500')),
'Club Brugge':dict(bog=(E,'CLUB BRUGGE','#0d57a5',H)),
'Lens':dict(fagv='NESW',fc='#eef1f5',bog=(N,'RC LENS','#d3202a','#f7c600')),
'Como':dict(bog=(N,'COMO','#1c4fa0',H)),
'Lille':dict(tt='skyde',bog=(E,'LOSC LILLE','#c8142a',H)),
'Slavia Praha':dict(bog=(E,'SLAVIA',R,H)),
'Bodø/Glimt':dict(bog=(W,'GLIMT','#ffd900','#111111')),
}
src2=src[src.index("UR='NESW'"):]
src2=src2.replace("TN=[","TN=[16,20,20,18,20,22,18,20,18,18] and [",1)
src2=src2.replace("d=o(dyb)","mx=[q for q in dyb if q>.45];fk=dybde(cap)/(sum(mx)/len(mx));fk=max(1,fk);d=[min(4,round(q*fk,2)) if q>.45 else q for q in o(dyb)];K=KEND[navn];U={**x,**{k:v for k,v in K.items() if k in('tt','ov','bane','fc','ribben')}};hj=K.get('cn',hj)",1)
src2=src2.replace("'pude','ribben','dr'","'pude','ribben','dr','tt','ov','bane','fc'").replace("if k in x:f.append(k+\":\"+js(x[k]))","if k in U and not(k=='pude' and U.get('tt')):f.append(k+\":\"+js(U[k]))")
src2=src2.replace("    if x.get('by')","    if K.get('fagv'):f.append('fagv:'+js([1 if inv[r] in K['fagv'] else 0 for r in R]))\n    if K.get('bog'):b=K['bog'];f.append('bog:'+js([v[b[0]],b[1],b[2],b[3]]))\n    if navn in EKS:f.append(EKS[navn])\n    if x.get('by')")
EKS={'Fenerbahçe':"by:[[0,0],[1,0],[0,1],[1,1]].map(([a,b])=>({t:'taarn',r:26,c:'#f7d400',f:D=>[a?BX1+D[1]*.9:BX0-D[0]*.9,b?BY1+D[3]*.9:BY0-D[2]*.9]}))",
'PSV':"by:[[0,0],[1,0],[0,1],[1,1]].map(([a,b])=>({t:'taarn',r:20,c:'#d3202a',f:D=>[a?BX1+D[1]*.92:BX0-D[0]*.92,b?BY1+D[3]*.92:BY0-D[2]*.92]}))",
'Como':"by:[{t:'fly',f:D=>[BX1+D[1]+46,520]},{t:'fly',f:D=>[BX1+D[1]+44,760]},{t:'baad',f:D=>[BX1+D[1]+50,980]},{t:'baad',f:D=>[BX1+D[1]+46,240]}]",
'Bodø/Glimt':"by:[{t:'baad',v:1.57,f:D=>[300,BY0-D[2]-46]},{t:'baad',v:1.4,f:D=>[640,BY0-D[2]-48]}]",
'Fulham':"X:1"}
src2=src2.replace('TN[n]',"(TN114+TN)[n]").replace("TN=[16,","TN114=TNG;TN=[16,",1)
m=src[src.index('TN=['):];TNG=eval(m[3:m.index(']')+1])
EKS.pop('Fulham')
exec(src2)

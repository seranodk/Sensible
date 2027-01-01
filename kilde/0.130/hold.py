# Startopstillinger fra 18. spillerunde, 29.-30. december 2026 (vb, cb, cb, hb, vm, cm, cm, hm, an, an). Koden er spillerens udseende.
XI={
"Arsenal":"Raya1 k222,Hincapié5 k141,Magalhães6 f142,Saliba2 f161,Timber12 k151,Tzolis17 k221,Rice41 q311,Guimarães39 f141,Madueke20 d160,Ødegaard8 s410,Havertz29 q311",
"Aston Villa":"Suzuki1 c150,Maatsen22 d151,Mings5 n152,Torres14 k221,Cash2 f322,McGinn7 b312,Kamara8 f151,Harwood-Bellis4 k311,Mbaye19 f160,Manzambi44 d150,Jackson11 d161",
"Bournemouth":"Petrović1 k311,Soler6 k220,Silva14 k221,Hill5 k410,Cook4 f151,Kluivert19 f151,Adams12 b151,Christie10 s511,Rayan37 f150,Kroupi22 c240,Evanilson9 f141",
"Brentford":"Kelleher1 k211,Lewis-Potter23 k410,van den Berg4 s510,Ajer20 n412,Kayode33 f160,Schade7 k510,Yarmolyuk6 k410,Janelt27 k311,Anthony11 f151,Damsgaard24 s510,Thiago9 f151",
"Brighton":"Verbruggen1 c510,Hadjam3 c131,Struijk4 k311,Vušković44 k311,Kadıoğlu24 q221,De Cuyper29 k410,Groß13 s311,Andrés14 k220,Gómez25 k131,Hinshelwood8 k410,Kostoulas19 k221",
"Chelsea":"Martínez1 k222,Chavarría29 k221,Colwill6 c141,Lacroix5 d161,Gusto27 c151,Neto7 k221,Lavia45 f150,Caicedo25 b161,Palmer10 b230,Rogers17 f151,João Pedro9 f141",
"Coventry City":"Rushworth19 k311,Mfuni12 f160,Pinnock2 f152,Thomas4 k310,van Ewijk27 f151,Gboho34 d161,Grimes6 k411,Onyeka16 f161,Sakamoto7 k120,Rudoni5 l311,Thomas-Asante23 f161",
"Crystal Palace":"Henderson1 q511,Mitchell3 f161,Canvot6 f160,Disasi5 f161,Richards26 f151,Pino10 q221,Wharton20 s310,Kamada18 k121,Khalaili25 k131,Osorio23 k130,Strand Larsen22 s511",
"Everton":"Pickford1 q511,Mykolenko16 k411,Branthwaite4 q510,Tarkowski6 b312,O'Brien15 k311,George19 k140,Armstrong45 k410,Garner37 k311,Johnson22 c231,Dewsbury-Hall8 q411,Alcaraz24 k221",
"Fulham":"Leno1 q311,Robinson33 c141,Bassey3 d161,Affengruber22 s411,Tete2 f151,Iwobi17 d162,Berge16 n411,Charles19 c140,Castagne21 k311,Cairney10 k312,Muniz9 f141",
"Hull City":"Tzolakis19 k222,Giles3 k411,McNair17 k312,Egan15 k410,Ajayi6 f161,Thomas7 d151,Crooks25 k312,Slater27 k310,Belloumi10 k131,Gelhardt11 k410,Ansah28 d150",
"Ipswich Town":"Walton28 k311,Davis3 q410,O'Shea26 k211,Diop6 f151,Ouattara42 f161,Clarke47 k410,Matusiwa5 f160,Lukić23 k311,Maeda38 z120,Enciso10 k131,Akpom29 f161",
"Leeds United":"Trafford1 k310,Justin24 f151,Muharemović5 k311,Elvedi30 k311,Rodon6 q312,Okafor19 f150,Ampadu4 n150,Tanaka22 k120,Bogle2 f151,Longstaff8 s511,Calvert-Lewin9 f231",
"Liverpool":"Becker1 q223,Tsimikas21 k222,Jacquet5 f150,Araújo33 f151,Szoboszlai8 q312,Barcola29 d151,Nyoni42 f160,Mac Allister10 k411,Frimpong30 f160,Wirtz7 s311,Isak9 f151",
"Manchester City":"Rulli28 k222,O'Reilly33 c141,Guéhi6 f161,Dias3 k222,Nunes27 c141,Doku11 f161,Bouaddi32 c131,Anderson5 q411,Semenyo42 f161,Cherki10 k231,Haaland9 n510",
"Manchester United":"Lammens1 k411,Dorgu13 f150,Shaw23 b312,Maguire5 k311,Mazraoui3 k131,Tielemans18 f151,Mainoo37 c150,Santos17 f141,Mbeumo19 f152,Fernandes8 k222,Rashford9 f151",
"Newcastle United":"Horníček21 k311,Hall3 c310,Burn33 k312,Thiaw12 c151,Miley67 k410,Barnes11 k311,González6 k221,Ramsey41 f151,Murphy23 k411,Willock28 d161,Fernandez-Pardo20 c231",
"Nottingham Forest":"Sels26 b412,Netz25 s410,Murillo5 f151,Milenković31 k212,Cunha23 f151,Ndoye14 f161,McAtee24 s411,Sangaré6 b161,Williams3 k311,Gibbs-White10 f241,Delap19 s410",
"Sunderland":"Roefs22 q410,Reinildo17 f161,Danso4 d161,O'Nien13 l411,Mukiele20 f161,Tutierov57 k210,Sadiki27 d160,Ahoka29 f160,Hume32 k310,Ta Bi37 f160,Isidor18 d161",
"Tottenham Hotspur":"Kinský31 s410,Robertson3 k311,van de Ven37 q511,van Hecke6 l411,Porro23 k221,Tel11 f160,Gallagher8 k511,Fernandes18 k221,Gray14 k410,Bergvall15 s510,Marmoush22 c131"}
import re
def _ros():
    global h
    i=h.index('ROSTER={"Arsenal":')
    for n,L in XI.items():
        L=[x.strip() for x in L.split(',')];assert len(L)==11,(n,len(L))
        P=[x.rsplit(' ',1) for x in L];nr=[re.search(r'\d+$',p[0]).group() for p in P];assert len(set(nr))==11,n
        a=h.index('"'+n+'":"',i)+len(n)+4;b=h.index('"',a);assert h[a:b].count(',')==10;h=h[:a]+','.join(p[0] for p in P)+h[b:]
        u=h.index('const UDS={');a=h.index('"'+n+'":',u);a=h.index('"',a+len(n)+3)+1;b=h.index('"',a);assert len(h[a:b].split(' '))==11,(n,h[a:b]);h=h[:a]+' '.join(p[1] for p in P)+h[b:]
_ros()
one("flag(q[0],q[1],TM[q[2]][1],TM[q[2]][2]==TM[q[2]][1]?'#ffffff':TM[q[2]][2],","flag(q[0],q[1],(FL9[q[2]]=FL9[q[2]]||fanF(q[2]))[0],FL9[q[2]][1]==FL9[q[2]][0]?'#ffffff':FL9[q[2]][1],")
one("let FL=[],TIL=new Map()","let FL9=[],FL=[],TIL=new Map()")
one("KEY=key;ARB.id++;","KEY=key;FL9=[];ARB.id++;")
one("H=hj(),C=[TM[H][1],TM[H][2],'#2a2f3a','#4a4f58',TM[H][1],TM[1-H][1]]","H=hj(),F8=fanF(H),C=[F8[0],F8[1],'#2a2f3a','#4a4f58',F8[0],fanF(1-H)[0]]")

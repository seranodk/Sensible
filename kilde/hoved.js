// Hoveder i rigtig 3D (afstandsfelt), tegnet til små billeder og gemt pr. person og vinkel
var FOLK=[
 {sk:[232,178,138],hr:[58,38,24],st:'kort',be:.35,jw:1,no:1,br:1,ey:[78,58,38]},
 {sk:[112,70,46],hr:[22,17,15],st:'fade',be:.6,jw:1.06,no:1.18,br:1.1,ey:[40,26,18]},
 {sk:[244,200,168],hr:[214,170,92],st:'side',be:0,jw:.94,no:.92,br:.8,ey:[70,110,140]},
 {sk:[190,130,88],hr:[30,22,18],st:'kroel',be:.15,jw:.97,no:1.08,br:1.15,ey:[52,34,22]},
 {sk:[238,188,152],hr:[150,72,34],st:'knold',be:.95,jw:1.03,no:1.05,br:1,ey:[80,100,70]},
 {sk:[84,52,36],hr:[16,13,12],st:'karse',be:0,jw:1,no:1.15,br:1,ey:[34,22,16]},
 {sk:[214,158,112],hr:[26,20,18],st:'lang',be:.5,jw:.98,no:1.1,br:1.2,ey:[58,38,24]},
 {sk:[226,172,134],hr:[88,60,38],st:'quiff',be:.75,jw:1.04,no:1,br:1.05,ey:[90,120,140]}];
var HCACHE={};
function hoved(pi,yaw,N){const key=pi+'|'+yaw+'|'+N;if(HCACHE[key])return HCACHE[key];const F=FOLK[pi],c=document.createElement('canvas');c.width=c.height=N;const x2=c.getContext('2d'),im=x2.createImageData(N,N),D=im.data;
 const E=.36,cE=Math.cos(E),sE=Math.sin(E),a=yaw*Math.PI/180,ct=Math.cos(a),st=Math.sin(a),R=[ct,-st,0],U=[-st*sE,-ct*sE,cE],V=[st*cE,ct*cE,sE],Lx=-.16,Ly=.6,Lz=.78,L=[0,1,2].map(i=>R[i]*Lx+U[i]*Ly+V[i]*Lz);
 const sq=Math.sqrt,ab=Math.abs,mn=Math.min,mx=Math.max,ell=(x,y,z,a,b,c)=>{const k0=sq(x*x/a/a+y*y/b/b+z*z/c/c),k1=sq(x*x/a/a/a/a+y*y/b/b/b/b+z*z/c/c/c/c)||1e-6;return k0*(k0-1)/k1},smin=(a,b,k)=>{const h=mx(k-ab(a-b),0)/k;return mn(a,b)-h*h*k*.25},smax=(a,b,k)=>-smin(-a,-b,k),ss=(a,b,x)=>{x=mn(1,mx(0,(x-a)/(b-a)));return x*x*(3-2*x)},cap=(x,y,z,ax,az,bx,bz,r1,r2)=>{const dx=bx-ax,dz=bz-az,t=mn(1,mx(0,((x-ax)*dx+(z-az)*dz)/(dx*dx+dz*dz))),X=x-ax-dx*t,Z=z-az-dz*t;return sq(X*X+y*y+Z*Z)-(r1+(r2-r1)*t)};
 const jw=F.jw,no=F.no,S=F.st;
 const skin=(x,y,z)=>{const Y=ab(y);let d=ell(x+.08,y,z-.3,.82,.655,.7);d=smin(d,ell(x-.17,y,z+.24,.56,.545*jw,.6),.22);d=smin(d,ell(x-.46,y,z+.68,.2,.25*jw,.15),.22);
  d=smin(d,ell(x-.5,Y-.3,z+.12,.17,.14,.12),.16); // kindben
  d=smin(d,ell(x-.63,Y-.2,z-.24,.12,.2,.07),.1); // pandebryn
  d=smax(d,-(sq((x-.86)*(x-.86)+(Y-.245)*(Y-.245)*.7+(z-.09)*(z-.09)*1.7)-.115),.12);
  d=smin(d,cap(x,y,z,.7,.14,.76+.075*no,-.14,.055,.095*no),.1);d=smin(d,ell(x-.75,Y-.085*no,z+.17,.09,.065*no,.055),.06);
  d=smin(d,ell(x-.69,y,z+.405,.085,.16,.04),.07);d=smin(d,ell(x-.675,y,z+.485,.085,.14,.05),.07);d=smax(d,-ell(x-.8,y,z+.446-.25*y*y,.075,.15,.008),.03);
  d=smin(d,mx(ell(x+.06,Y-.67,z+.0,.17,.075,.25),-ell(x+.0,Y-.75,z-.0,.08,.05,.14)),.04);return F.fb?d-.045*ss(-.22,-.45,z+.16*ss(.62,.2,x))*ss(-.1,.1,x)*(1-ss(.34,.22,sq(y*y*1.1+(z+.42)*(z+.42)*2.4))):d};
 const hsh3=(x,y,z)=>{const s=Math.sin(x*127.1+y*311.7+z*74.7)*43758.5453;return s-Math.floor(s)},ns=(x,y,z)=>{const X=Math.floor(x),Y=Math.floor(y),Z=Math.floor(z),f=x-X,g2=y-Y,h=z-Z,u=f*f*(3-2*f),v=g2*g2*(3-2*g2),w=h*h*(3-2*h),l=(a,b,t)=>a+(b-a)*t;return l(l(l(hsh3(X,Y,Z),hsh3(X+1,Y,Z),u),l(hsh3(X,Y+1,Z),hsh3(X+1,Y+1,Z),u),v),l(l(hsh3(X,Y,Z+1),hsh3(X+1,Y,Z+1),u),l(hsh3(X,Y+1,Z+1),hsh3(X+1,Y+1,Z+1),u),v),w)};
 // hårgrænse: højt i panden, ned foran øret, ned i nakken
 const line=(x,y)=>{const Y=ab(y);const f=ss(.05,.5,x),b=ss(-.12,-.45,x);return .1+f*(.6+.1*Y*(S=='kort'||S=='side'?1:.3))-b*(S=='lang'?1.15:.52)};
 const tyk=(x,y,z)=>{const q=tyk0(x,y,z);return S=='karse'?q:q*(.12+.88*ss(-.02,S=='kroel'||S=='twists'?.2:.34,z-line(x,y)))};
 const tyk0=(x,y,z)=>{const t=ss(.25,.85,z);if(S=='karse')return .02;if(S=='twists'){const v=sq(Math.pow(Math.sin(x*15+z*3),2)+Math.pow(Math.sin(y*15),2));return .08+.09*t+.055*mn(1,v)+.03*ns(x*9,y*9,z*9)};if(S=='fade')return .014+.1*ss(.3,.85,z)+.012*ns(x*16,y*16,z*16);if(S=='kort')return .045+.09*t+.03*ns(x*7,y*16,z*5);if(S=='side')return .06+.12*t+.06*ss(-.3,.4,y)*t+.035*ns(x*4,y*18,z*6);if(S=='quiff')return .035+.09*t+.2*t*ss(.0,.55,x)+.045*ns(x*4,y*17,z*5);if(S=='kroel')return .13+.12*t+.15*(ns(x*7,y*7,z*7)-.4);if(S=='knold')return .035+.04*t+.012*Math.sin(y*46);return .08+.05*t+.03*ns(x*5,y*18,z*2)};
 const hair=(x,y,z)=>{let d=ell(x+.08,y,z-.3,.82,.655,.7)-tyk(x,y,z);d=smax(d,(line(x,y)-z)*.8,S=='karse'||S=='fade'?.02:.07);if(S=='knold')d=smin(d,sq((x+.72)*(x+.72)+y*y+(z-.82)*(z-.82))-.27+.02*Math.sin(z*40+y*25),.07);if(S=='lang'){const l=ell(x+.42,y,z+.34,.42,.6+.03*Math.sin(z*9),.86)-.03*ns(x*4,y*17,z*2);d=smin(d,smax(smax(l,-(z+.86+.03*Math.sin(y*22)),.08),x+.12+.25*(ab(y)<.45?1:0),.08),.12)}return d};
 const map=(x,y,z)=>mn(skin(x,y,z),hair(x,y,z)),eye=(x,y,z)=>{const Y=ab(y)-.245;return sq((x-.635)*(x-.635)+Y*Y+(z-.08)*(z-.08))-.118};
 const M=1.62;for(let j=0;j<N;j++)for(let i=0;i<N;i++){const px=((i+.5)/N*2-1)*M/(F.fl||1),py=(1-(j+.5)/N*2)*M+.02;if(px*px/1.75+(py-.05)*(py-.05)/2.3>1)continue;let t=-1.6,hit=0,X,Y,Z,md=9;for(let s=0;s<64&&t<1.6;s++){X=R[0]*px+U[0]*py-V[0]*t;Y=R[1]*px+U[1]*py-V[1]*t;Z=R[2]*px+U[2]*py-V[2]*t;const d=mn(map(X,Y,Z),eye(X,Y,Z));if(d<md)md=d;if(d<.004){hit=1;break}t+=mx(.004,d*.72)}
  const pxw=2*M/N,al=hit?1:mx(0,1-md/pxw*1.1);if(al<=.02)continue;
  if(!hit){t=0;let bd=9;for(let q=-1.2;q<1.2;q+=.05){const A=R[0]*px+U[0]*py-V[0]*q,B2=R[1]*px+U[1]*py-V[1]*q,C2=R[2]*px+U[2]*py-V[2]*q,d=map(A,B2,C2);if(d<bd){bd=d;X=A;Y=B2;Z=C2}}}
  const ds=skin(X,Y,Z),dh=hair(X,Y,Z),de=eye(X,Y,Z),isE=de<ds&&de<dh,isH=!isE&&dh<ds,fn=isE?eye:map,e=.012;let nx=fn(X+e,Y,Z)-fn(X-e,Y,Z),ny=fn(X,Y+e,Z)-fn(X,Y-e,Z),nz=fn(X,Y,Z+e)-fn(X,Y,Z-e);const nl=sq(nx*nx+ny*ny+nz*nz)||1;nx/=nl;ny/=nl;nz/=nl;
  let col,sp=0,Ya=ab(Y);if(isE){const fy=Ya-.25,fz=Z-.085,q=sq(fy*fy+fz*fz),in2=Ya<.25?1:-1,op=.05*(1-Math.pow(mn(1,ab(fy)/.1),2.2)),lo=-.036*(1-Math.pow(mn(1,ab(fy)/.1),2));
   if(X>.45&&ab(fy)<.1&&fz<op&&fz>lo){col=q<.021?[14,11,10]:q<.05?F.ey.map(v=>v*(q<.043?1:.62)):[226,220,212];const sh=ss(-.012,.014,op-fz);col=col.map(v=>v*(.5+.5*sh));sp=q<.05?.45:.08}
   else{const ls=X>.45&&ab(fy)<.105?ss(.02,.004,ab(fz-op)):0,ll=X>.45&&ab(fy)<.1?ss(.012,.003,ab(fz-lo)):0;col=F.sk.map(v=>v*.93*(1-.74*ls)*(1-.25*ll))}}
  else if(isH){const n=ns(X*6,Y*26,Z*6)*.5+ns(X*14,Y*50,Z*12)*.5;col=F.hr.map(v=>v*(.72+.6*n)+4);sp=.09;if(S=='karse'||(S=='fade'&&Z<.6)){const q=S=='karse'?.72:mx(.25,ss(-.05,.6,Z)*.96);col=F.hr.map((v,i)=>v*q+F.sk[i]*(1-q)*.9)}}
  else{col=F.sk.slice();const warm=ss(.3,.0,sq((X-.5)*(X-.5)+(Ya-.33)*(Ya-.33)+(Z+.14)*(Z+.14)));col=[col[0]+10*warm,col[1]-7*warm,col[2]-6*warm];
   if(X>.55&&Z<-.35&&Z>-.55&&Ya<.21){const m=ss(1.15,.35,(Ya/.17)*(Ya/.17)+((Z+.447)/.075)*((Z+.447)/.075));col=[col[0]*(1-.08*m)+4*m,col[1]*(1-.24*m),col[2]*(1-.2*m)]}{const ml=X>.55&&Ya<.165?ss(.02,.004,ab(Z+.446-.25*Ya*Ya))*ss(.165,.13,Ya):0;col=col.map(v=>v*(1-.5*ml))}
   const bz=.3+.03*ss(.08,.26,Ya)-.05*ss(.3,.46,Ya),bm=ss(.05*F.br,.022*F.br,ab(Z-bz))*ss(.07,.12,Ya)*ss(.47,.4,Ya)*(X>.35?1:0);col=col.map((v,i)=>v*(1-bm*.88)+F.hr[i]*.75*bm*.88);
   if(F.be){let m=ss(-.2,-.38,Z+ .16*ss(.62,.2,X))*ss(-.12,.08,X);m*=1-ss(.0,.06,.2-mx(Ya,ab(Z+.44)*2.2));const ms=X>.6&&Z<-.24&&Z>-.36&&Ya<.24?1:0;m=mx(m,ms*.9)*(.55+.6*ns(X*30,Y*30,Z*30));m=mn(1,m)*F.be;col=col.map((v,i)=>v*(1-m*.85)+F.hr[i]*m*.85)}
   if(X>.6&&Z<-.15&&Z>-.2&&ab(Ya-.055*no)<.03)col=col.map(v=>v*.55);sp=.1}
  const df=mx(0,nx*L[0]+ny*L[1]+nz*L[2]),ao=mn(1,mx(.35,.4+map(X+nx*.16,Y+ny*.16,Z+nz*.16)/.16*.6)),hz=nx*V[0]+ny*V[1]+nz*V[2],rf=mx(0,hz),sky=.5+.5*(nx*U[0]+ny*U[1]+nz*U[2]),lt=(.5+.24*sky)*ao+.56*ss(-.05,.95,df)*(.6+.4*ao),h2=mx(0,nx*(L[0]+V[0])/1.75+ny*(L[1]+V[1])/1.75+nz*(L[2]+V[2])/1.75),spc=Math.pow(h2,isE?40:22)*sp*190;const o=(j*N+i)*4;D[o]=mn(255,col[0]*lt+spc);D[o+1]=mn(255,col[1]*(lt*.97)+spc*.97);D[o+2]=mn(255,col[2]*lt*(.93)+spc*.9);D[o+3]=255*al}
 x2.putImageData(im,0,0);return HCACHE[key]=c}

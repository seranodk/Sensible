// Græs: farvekort + fine strå og tuer, bagt i telefonens opløsning. Kanten på 26 uden for banen er med.
const GKANT=26;let GFL=null;
function graesFlise(){const N=512,c=document.createElement('canvas');c.width=c.height=N;const x=c.getContext('2d'),im=x.createImageData(N,N);if(!im||!im.data)return null;const D=im.data;let q=20261;const rn=()=>(q=(q*16807)%2147483647)/2147483647;
 const lag=(nx,ny)=>{const G=new Float32Array(nx*ny);for(let i=0;i<G.length;i++)G[i]=rn();return(u,v)=>{const a=u/N*nx,b=v/N*ny,i=a|0,j=b|0,f=a-i,h=b-j,s=f*f*(3-2*f),t=h*h*(3-2*h),i1=(i+1)%nx,j1=(j+1)%ny;return(G[j*nx+i]*(1-s)+G[j*nx+i1]*s)*(1-t)+(G[j1*nx+i]*(1-s)+G[j1*nx+i1]*s)*t-.5}};
 const tue=lag(74,62),tu2=lag(150,118),str=lag(330,120),fin=lag(512,300),far=lag(26,24),H=new Float32Array(N*N);
 for(let y=0;y<N;y++)for(let i=0;i<N;i++)H[y*N+i]=tue(i,y)*.75+tu2(i,y)*.8+str(i,y)*1.05+fin(i,y)*.75;
 // enkelte strå, der fanger lyset eller ligger i skygge
 for(let n=0;n<5200;n++){let a=rn()*N,b=rn()*N;const dx=(rn()-.5)*.9,l=3+rn()*5,v=rn()<.55?.42:-.4;for(let k=0;k<l;k++){H[((b|0)&511)*N+((a|0)&511)]+=v*(1-k/l*.5);a+=dx+512;a%=512;b=(b-1+512)%512}}
 for(let y=0;y<N;y++)for(let i=0;i<N;i++){const h=H[y*N+i],lys=h-H[((y+1)&511)*N+((i+1)&511)],v=h*34+lys*24,w=far(i,y)*16,o=(y*N+i)*4;D[o]=128+v*1.06+w*1.1;D[o+1]=128+v+w*.25;D[o+2]=128+v*.8-w*.9;D[o+3]=255}
 x.putImageData(im,0,0);return c}
function mkTurf(){const K=clamp(RS*ZM0,1.4,2.15),M=GKANT,w=W+2*M,h2=LEN+2*M,c=document.createElement('canvas');c.width=Math.round(w*K);c.height=Math.round(h2*K);const x=c.getContext('2d'),st=STAD[SI]||STAD[0],n=st.tn||20,h=LEN/n,R=Math.random;
 // stadionets egne nuancer trækkes mod rigtigt fodboldgræs
 const bl=(a,b,q)=>{const p=hx(a);return p.map((v,i)=>Math.round(v*(1-q)+b[i]*q))},gc=st.g||['#2b8832','#36a23e'],G0=bl(gc[0],[62,112,40],.68),G1=bl(gc[1],[92,146,58],.68),rg=(v,a)=>'rgba('+v[0]+','+v[1]+','+v[2]+','+(a==null?1:a)+')';
 x.scale(K,K);x.translate(M,M);x.fillStyle=rg(G0.map(v=>v*.86));x.fillRect(-M,-M,w,h2);
 // klippestriber med bløde kanter: græsset er lagt hver sin vej
 const nx=st.chk?8:1,cw=W/nx;for(let i=0;i<n;i++)for(let j=0;j<nx;j++){const lys=st.chk?(i+j)%2:i%2,y=i*h,px=j*cw,C=lys?G1:G0;x.fillStyle=rg(C);x.fillRect(px,y,cw+.6,h+.6)}
 for(let i=1;i<n;i++){const y=i*h,a=(st.chk||i%2)?G1:G0,b=(st.chk||i%2)?G0:G1;if(st.chk)continue;const gr=x.createLinearGradient(0,y-2.6,0,y+2.6);gr.addColorStop(0,rg(b));gr.addColorStop(1,rg(a));x.fillStyle=gr;x.fillRect(0,y-2.6,W,5.2)}
 // hver stribe er klippet i to spor
 for(let i=0;i<n;i++){const y=(i+.5)*h;x.fillStyle='rgba(20,50,10,.07)';x.fillRect(0,y-.8,W,1.6);x.fillStyle='rgba(235,255,190,.035)';x.fillRect(0,y+.8,W,1.4)}
 // store, rolige farveforskelle
 const blok=(nn,m,al,mode)=>{const d=document.createElement('canvas');d.width=nn;d.height=m;const y=d.getContext('2d'),im=y.createImageData(nn,m);if(!im||!im.data)return;for(let i=0;i<nn*m;i++){const v=R(),u=(R()-.5)*26;im.data[i*4]=70+v*116+u;im.data[i*4+1]=70+v*116;im.data[i*4+2]=70+v*116-u;im.data[i*4+3]=255}y.putImageData(im,0,0);x.save();x.globalCompositeOperation=mode;x.globalAlpha=al;x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.drawImage(d,1,1,nn-2,m-2,-M,-M,w,h2);x.restore()};
 blok(11,14,.3,'soft-light');blok(30,40,.3,'soft-light');blok(90,118,.24,'soft-light');
 // meget let slid foran målene
 const slid=(px,py,rx,ry,al)=>{x.save();x.translate(px,py);x.scale(1,ry/rx);const gr=x.createRadialGradient(0,0,0,0,0,rx);gr.addColorStop(0,'rgba(132,122,66,'+al+')');gr.addColorStop(.6,'rgba(126,124,62,'+al*.5+')');gr.addColorStop(1,'rgba(120,120,60,0)');x.fillStyle=gr;x.beginPath();x.arc(0,0,rx,0,7);x.fill();x.restore()};
 slid(W/2,22,72,24,.2);slid(W/2,LEN-22,72,24,.2);slid(W/2,PS,10,7,.2);slid(W/2,LEN-PS,10,7,.2);slid(W/2,LEN/2,16,11,.14);
 // kridtstreger: maling på strå, let ujævn
 const streg=(col,lw)=>{x.strokeStyle=x.fillStyle=col;x.lineWidth=lw;x.lineCap='butt';const L=(f)=>{x.beginPath();f();x.stroke()},m=LEN/2;x.strokeRect(3,0,W-6,LEN);L(()=>{x.moveTo(3,m);x.lineTo(W-3,m)});L(()=>x.arc(W/2,m,94,0,7));for(const s of[0,1]){const y=v=>s?LEN-v:0,H2=(a,b)=>x.strokeRect(W/2-a,s?LEN-b:0,2*a,b);H2(PH,PD);H2(88,69);L(()=>x.arc(W/2,s?LEN-PS:PS,75,(s?1.31:.31)*Math.PI,(s?1.69:.69)*Math.PI))}for(const[cx0,cy0,a]of[[3,0,0],[W-3,0,.5],[3,LEN,1.5],[W-3,LEN,1]])L(()=>x.arc(cx0,cy0,14,a*Math.PI,(a+.5)*Math.PI));for(const y of[PS,LEN-PS,m]){x.beginPath();x.arc(W/2,y,2.7,0,7);x.fill()}};
 streg('rgba(240,250,225,.28)',4.4);streg('rgba(246,250,240,.94)',2.9);
 // strå og tuer lægges over det hele, også stregerne
 GFL=GFL||graesFlise();if(GFL){x.save();x.setTransform(1,0,0,1,0,0);const pt=x.createPattern(GFL,'repeat');x.globalCompositeOperation='overlay';x.fillStyle=pt;x.globalAlpha=.8;x.fillRect(0,0,c.width,c.height);x.globalCompositeOperation='soft-light';x.globalAlpha=.55;x.setTransform(1.37,.21,-.21,1.37,137,59);x.fillRect(-600,-600,c.width*1.2+900,c.height*1.2+900);x.restore();
  // de lyse striber får lidt mere glans
  if(!st.chk){x.save();x.globalCompositeOperation='soft-light';for(let i=1;i<n;i+=2){const gr=x.createLinearGradient(0,i*h,0,i*h+h);gr.addColorStop(0,'rgba(255,255,215,.0)');gr.addColorStop(.5,'rgba(255,255,215,.16)');gr.addColorStop(1,'rgba(255,255,215,.0)');x.fillStyle=gr;x.fillRect(0,i*h,W,h)}x.restore()}}
 return c}

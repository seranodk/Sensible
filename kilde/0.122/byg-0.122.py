import sys
h=open(sys.argv[1]).read()
def one(a,b,n=1):
    global h
    c=h.count(a);assert c==n,(c,a[:110]);h=h.replace(a,b)
one("Sensible 0.121","Sensible 0.122",h.count("Sensible 0.121"))
# efter mål og pause: kameraet er på midten på et halvt sekund, og spillet venter på det
one("tk.fp=1;S.freeze=(t==1&&!TWO)?26:(RESP?42:70)}","tk.fp=1;S.freeze=RESP||t==1&&!TWO?44:70;if(FX!=null&&!(S.intro>0)&&S.cf>3){KPAN={t:0,x:cx+VW/ZM/2,y:cam+VH/ZM/2,z:ZM};FX=ball.x;FY=ball.y;FVX=FVY=0}}\nlet KPAN=null;const KPT=500;")
one("else ZM=S.intro===0&&S.mode!='title'?zoomTil():ZM0;","else ZM=S.intro===0&&S.mode!='title'?zoomTil():ZM0;if(FM||S.mode!='play')KPAN=null;let kp=1;if(KPAN){KPAN.t+=FDT*16.67;kp=gled(KPAN.t/KPT);ZT=ZM=KPAN.z+(ZM0-KPAN.z)*kp}")
one("else{const fd=RESP?FDT:1,kc=1-Math.pow(1-.13,fd),mx=9*fd;","else if(KPAN){cx=KPAN.x+(tx+vw/2-KPAN.x)*kp-vw/2;cam=KPAN.y+(tg+vh/2-KPAN.y)*kp-vh/2;if(kp>=1)KPAN=null}else{const fd=RESP?FDT:1,kc=1-Math.pow(1-.13,fd),mx=9*fd;")
open(sys.argv[2],'w').write(h)

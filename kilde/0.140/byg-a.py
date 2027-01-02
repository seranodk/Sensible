import sys
h=open('gl.html').read()
def one(a,b,n=1):
    global h
    c=h.count(a);assert c==n,(c,a[:90]);h=h.replace(a,b)

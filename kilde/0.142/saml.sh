python3 - <<'P'
t=open('troejer2.js').read()
i=t.index('let TNR=0');t=t[:i]+open('tegn.js').read()
a="for(const n in U26)if(KITS[n])";j=t.index('\n',t.index(a));t=t[:j+1]+open('pl26.js').read()+open('cl26.js').read()+t[j+1:]
open('troejer3.js','w').write(t)
P
python3 byg-0.142.py && node --check /tmp/s.js 2>&1|cut -c1-200|head -4

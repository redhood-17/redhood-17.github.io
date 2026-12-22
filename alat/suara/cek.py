import re,difflib,numpy as np,json,sys
from eng import asr;R=asr();Z=np.load('clip/all.npz');SR=22050
ks=[k for k in Z.files if not k.startswith('huruf')];B=[];c=[];d=0
for k in ks:
    l=len(Z[k])/SR+.8
    if d+l>24:B.append(c);c=[];d=0
    c.append(k);d+=l
B.append(c);N=lambda s:re.sub('[^a-z]','',s.lower());bad=[]
for b in B:
    x=np.concatenate([np.concatenate([Z[k],np.zeros(int(.8*SR),np.float32)]) for k in b]);h=N(R(x,SR));r=''.join(map(N,b));m=[0]*len(r)
    for a,_,n in difflib.SequenceMatcher(None,r,h,False).get_matching_blocks():
        for i in range(a,a+n):m[i]=1
    i=0
    for k in b:
        n=len(N(k));q=sum(m[i:i+n])/n;i+=n
        if q<.95:bad.append(k)
print(len(B),'jendela;',len(bad),'diperiksa ulang satu-satu',flush=True);o=[]
for k in bad:
    h=R(Z[k],SR);q=difflib.SequenceMatcher(None,N(k),N(h)).ratio()
    if q<.99:o.append((round(q,2),k,h))
for t in sorted(o):print(*t,sep=' | ')

import numpy as np,soundfile as sf,re,difflib,json,sys,librosa
from manifest import *;from lex import *;from pi import *;from eng import asr
from scipy.signal import resample_poly
R=1.1
A={key(s) if not re.fullmatch(r'[A-Z]\.\.\.',s) else 'huruf-'+s[0].lower():s for v in T.values() for s in v}
if len(sys.argv)>1:
    o=set(sys.argv[1:]);A={k:v for k,v in A.items() if k in o}
def trim(x):
    e=np.sqrt(np.convolve(x**2,np.ones(220)/220,'same'));i=np.where(e>e.max()*.018)[0];a=max(0,i[0]-330);b=min(len(x),i[-1]+900);x=x[a:b].copy()
    f=np.linspace(0,1,160);x[:160]*=f;g=np.linspace(1,0,700);x[-700:]*=g;return x
def norm(x):
    e=np.sqrt(np.convolve(x**2,np.ones(1100)/1100,'same'));l=np.percentile(e[e>e.max()*.2],60);x=x*(.13/l);p=np.abs(x).max();return np.tanh(x/p*1.02)*.93*min(1,p/.93)/np.tanh(1.02) if p>.93 else x
def mk(s,n=1):
    p=ph(s);short=len(p)<11;x=syn(p,ls=1.32 if short else 1.24,ns=.45,nw=.5)
    return norm(trim(resample_poly(x,10,11).astype(np.float32)))
def glide(x):
    o=track(x,6000);k=len(o)-1
    while k>0 and o[k,0]-o[k-1,0]<.015:k-=1
    v=o[k:];n=len(v)
    if n<10:return 9e3,0
    f=lambda a,b,c:np.nanmedian(v[int(a*n):int(b*n)+1,c]);return abs(f(.75,.95,3)-f(.35,.55,3))+2*max(0,f(.35,.55,2)-f(.75,.95,2)),f(.4,.8,3)
ES=set('BCDEGJPTVWY')
np.random.seed(7);O={}
for k,s in A.items():
    m=re.fullmatch(r'(?:Huruf )?([A-Z])\.+',s)
    if m and m[1] in ES:
        c=[mk(s) for _ in range(24)];g=[glide(x) for x in c];i=min(range(24),key=lambda i:g[i][0] if len(c[i])>.22*SR else 1e9);O[k]=c[i];print(k,'geser',round(g[i][0]),'F2',round(g[i][1]),'| rata',round(np.mean([a[0] for a in g])))
    else:O[k]=mk(s)
np.savez('clip/all.npz',**O) if len(sys.argv)==1 else np.savez('clip/part.npz',**O)
print(len(O),sum(map(len,O.values()))/SR)

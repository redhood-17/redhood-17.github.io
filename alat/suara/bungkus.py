import numpy as np,json,re,subprocess,soundfile as sf
from manifest import *;SR=22050
Z=dict(np.load('clip/all2.npz'))
def pak(g,it):
    o=[np.zeros(int(.12*SR),np.float32)];t=.12;K={}
    for k,x in it:
        K[k]=[round(t,3),round(len(x)/SR,3)];o+=[x,np.zeros(int(.12*SR),np.float32)];t+=(len(x)+int(.12*SR))/SR
    sf.write('/tmp/p.wav',np.concatenate(o),SR);subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/p.wav','-ac','1','-ar','22050','-c:a','libmp3lame','-b:a','48k',G+g+'/suara.mp3'],check=True);return K,t
if __name__=='__main__':
    for g,v in T.items():
        ks=[];[ks.append(k) for s in v if (k:=('huruf-'+s[0].lower() if re.fullmatch(r'[A-Z]\.\.\.',s) else key(s))) not in ks]
        K,t=pak(g,[(k,Z[k]) for k in ks]);f=G+g+'/index.html';s=open(f).read()
        s=re.sub(r'const KLIP=(__KLIP__|\{[^\n]*\});',lambda m:'const KLIP='+json.dumps(K,separators=(',',':'))+';',s,count=1);open(f,'w').write(s);print(g,len(K),round(t),'s')
    # Bus Baca: suku kata tetap, kata dan kalimat diganti
    f=G+'bus-baca/index.html';s=open(f).read();K0=json.loads(re.search(r'const KLIP=(\{.*?\});',subprocess.run(['git','-C',G,'show','c5dae35:game-abang-hafiz/bus-baca/index.html'],capture_output=True,text=True).stdout)[1]);x,_=sf.read('bb.wav',dtype='float32')
    it=[];ex={}
    for k,c in K0.items():
        if k in BB:it.append((k,Z['bb:'+k]))
        else:it.append((k,x[int((c[0]-.02)*SR):int((c[0]+c[1]+.04)*SR)]));ex[k]=c
    K,t=pak('bus-baca',it)
    for k,c in ex.items():K[k]=[round(K[k][0]+.02,3)]+c[1:]
    print('bus-baca baru',len(BB),'tetap',len(ex),list(ex)[-35:],round(t));s=s.replace(re.search(r'const KLIP=\{.*?\};',s)[0],'const KLIP='+json.dumps(K,separators=(',',':'))+';');open(f,'w').write(s)

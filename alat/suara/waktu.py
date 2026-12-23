# Suara halaman istirahat (waktu.js). Jalankan: python3 waktu.py
# Hasilnya satu mp3 yang ditanam ke baris SUARA dan KLIP di alat/waktu/waktu.js.
import re,json,base64,subprocess,sys,numpy as np,soundfile as sf
from scipy.signal import resample_poly
sys.argv=sys.argv[:1]
from lex import ph
from pi import syn,SR
AKAR='/home/claude/redhood-17.github.io/'
K={'mulai':'Waktunya istirahat dulu, ya!','dulu':'Istirahat dulu, ya!','ayo':'Ayo, main lagi!','habis':'Hari ini mainnya sudah cukup. Besok kita main lagi, ya!','besok':'Besok kita main lagi, ya!'}
def trim(x):
    e=np.sqrt(np.convolve(x**2,np.ones(220)/220,'same'));i=np.where(e>e.max()*.018)[0];x=x[max(0,i[0]-330):i[-1]+900].copy()
    x[:160]*=np.linspace(0,1,160);x[-700:]*=np.linspace(1,0,700);return x
def norm(x):
    e=np.sqrt(np.convolve(x**2,np.ones(1100)/1100,'same'));l=np.percentile(e[e>e.max()*.2],60);x=x*(.13/l);p=np.abs(x).max();return x*min(1,.93/p)
np.random.seed(7);t=.1;o=[np.zeros(int(t*SR),np.float32)];klip={}
for k,s in K.items():
    x=norm(trim(resample_poly(syn(ph(s),ls=1.24,ns=.45,nw=.5),10,11).astype(np.float32)))
    klip[k]=[round(t,3),round(len(x)/SR,3)];o+=[x,np.zeros(int(.12*SR),np.float32)];t+=(len(x)+int(.12*SR))/SR
sf.write('/tmp/waktu.wav',np.concatenate(o),SR)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/waktu.wav','-ac','1','-ar','22050','-c:a','libmp3lame','-b:a','40k','/tmp/waktu.mp3'],check=True)
b=base64.b64encode(open('/tmp/waktu.mp3','rb').read()).decode()
f=AKAR+'alat/waktu/waktu.js';s=open(f).read()
s=re.sub(r'const KLIP=[^\n]*',lambda m:'const KLIP='+json.dumps(klip,separators=(',',':'))+';',s,count=1)
s=re.sub(r'const SUARA=[^\n]*',lambda m:"const SUARA='"+b+"';",s,count=1);open(f,'w').write(s);print(klip,len(b))

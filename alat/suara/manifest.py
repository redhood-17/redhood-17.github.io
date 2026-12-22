import re
G='/home/claude/redhood-17.github.io/game-abang-hafiz/'
H='Abang Hafiz'
KATA='satu dua tiga empat lima'.split();K10=KATA+'enam tujuh delapan sembilan sepuluh'.split()
VEH=['pemadam kebakaran','bus','mobil polisi','kereta api','pesawat','kapal laut','ekskavator','helikopter']
HEW='kucing gajah ayam ikan singa sapi kelinci bebek'.split();FRU='apel pisang jeruk semangka stroberi anggur nanas mangga'.split()
def rd(g):return open(G+g+'/index.html').read()
T={}
j=['apel','bebek','bintang','mobil']
T['hitung-bersama']=[f'Ayo hitung {x}nya!' for x in j]+['Petik apelnya!','Ajak bebek berenang!','Terbangkan bintangnya!','Parkirkan mobilnya!']+[f'Ada berapa {x}?' for x in j]+['Pilih angkanya!','Hmm, ayo kita hitung lagi.','Betul!',f'Hebat, {H}!',f'Halo, {H}!','Hore!',f'{H} pintar berhitung!']+[k+'!' for k in KATA]+[k+'?' for k in KATA]+[f'Ada {k} {x}!' for k in KATA for x in j]
VF={'pemadam kebakaran':'pemadam kebakarannya'}
T['kereta-angka']=[f'Halo, {H}!','Cocokkan angka yang sama!','Cocokkan hewannya!','Cocokkan kendaraannya!','Cocokkan buahnya!','Lihat, di sini tempatnya!','Bukan di situ.','Cari gambar yang sama!','Hore!',f'{H} pintar sekali!','Ayo, pasang gerbong yang ini!','Tut tut!']+[x+'!' for x in KATA+HEW+FRU+[v for v in VEH if v!='kereta api']]
COL=['merah','kuning','biru','hijau','oranye','ungu','merah muda','cokelat','hitam','putih']
T['pesawat-warna']=[f'Halo, {H}!','Ayo terbang lagi!','Hebat!','Hore!',f'{H} mengambil semua balon!']+[f'Ambil balon {c}!' for c in COL]+[f'Itu balon {c}.' for c in COL]+[f'Balon {c}!' for c in COL]
SH=['lingkaran','kotak','segitiga','bintang','hati']
def monster(SH):
    w=[f'kue {s}' for s in SH]+['kue yang besar','kue yang kecil']+[f'kue {s} yang {z}' for s in SH for z in('besar','kecil')]
    nm=SH+['kue besar','kue kecil']+[f'{s} {z}' for s in SH for z in('besar','kecil')]
    return [f'Halo, {H}!','Aku lapar!',f'{H}, aku lapar!','Aaah, kenyang!',f'Terima kasih, {H}!','Kamu dapat stiker!',f'{H} dapat stiker!','Nyam nyam, enak!',f'Hore, {H} pintar!','Betul sekali!',f'Hebat, {H}!','Mmm, lezat!']+[f'Mau {x}!' for x in w]+[f'Aku mau {x}!' for x in w]+[f'{x}!' for x in nm]+[f'Itu {x}.' for x in nm]
PW='roket bebek balon mobil ikan apel bintang bunga donat lebah'.split()
def puzzle(PW):
    s=[]
    for v,snd in re.findall(r"n:'([^']+)',v:'([^']+)'",rd('puzzle-gambar')):
        if v in FRU:s+=[f'Ayo susun gambar buah {v}!',f'Kita susun buah {v}!',f'Ini buah {v}!',f'{v}nya {snd}!',v+'!']
        else:s+=[f'Ayo susun gambar {v}!',f'Kita susun {v}!',f'Ini {v}!',v+'!']+re.findall(r'[^.!?]+[.!?]',snd)
    for i,k in enumerate(K10):s+=[f'Ayo susun angka {k}!',f'Kita susun angka {k}!',f'Ini angka {k}!',f'Angka {k}!',k+'!',f'{k} {PW[i]}!']
    return s+[f'Halo, {H}!',f'Ayo, {H}!','Taruh di sini.','Coba potongan yang ini!','Lihat, di sini tempatnya!','Hmm, coba kotak yang lain.','Pas!','Cocok!','Hebat!','Betul!','Pintar!','Wah, bagus!','Ayo hitung!','Nyam nyam!','Hore!',f'{H} hebat!',f'{H} pintar!','Hore, puzzlenya jadi!']
HG={}
for ch,w in re.findall(r"ch:'(.)',col:'[^']+',words:(\[.*?\])\}",rd('huruf-gambar')):HG[ch]=re.findall(r"w:'([^']+)'",w)
for ch,w in re.findall(r"\['([A-Z])','([^']+)',\w+\]",rd('huruf-gambar')):HG[ch]=[w]
WG=[w.lower() for v in HG.values() for w in v]
T['huruf-gambar']=[f'Huruf {c}.' for c in HG]+[f'{c}...' for c in HG]+[w+'!' for w in WG]+[f'Mana {w}?' for w in WG]+[f'Itu {w}.' for w in WG]+['Ayo cari...',f'Halo, {H}!','Hebat!','Ayo, huruf berikutnya!','Hore!']+[f'Kamu sudah kenal huruf {", ".join(s)}!' for s in('AIUEO','BCDFG','HJKLM','NPQRS','TVWXYZ')]
REN={'x':'x','Speedboat':'Kapal cepat','Monster truk':'Truk monster','Rover Mars':'Penjelajah Mars','Tosca':'Toska','Pink pucat':'Merah muda pucat'}
mw=rd('mewarnai');nm=[x for x in sorted(set(re.findall(r"n:'([^']{2,30})'",mw))) if x[0] not in '0u']
cl=re.findall(r"\['#\w{6}','([^']+)'\]",mw)
T['mewarnai']=[x+'!' for x in ['Mobil','Mobil balap','Truk','Pesawat','Pesawat kecil','Polisi','Motor','Sepeda','Kapal laut']]+[REN.get(x,x)+'!' for x in nm+cl]+[f'Hebat, {H}!','Gambarnya bagus sekali!']
T['parkiran-macet']=['Hebat!','Bagus sekali!','Pintar!','Keren!','Mantap!']
T['sirkuit-balap']=['Hebat!','Juara satu!','Juara dua!','Juara tiga!']
T['jalan-senja']=[k+'!' for k in K10[:7]]
SHN=re.search(r'const SH=\{(.*?)\n\};',rd('monster-lapar'),re.S)
T['monster-lapar']=monster(SH);T['puzzle-gambar']=puzzle(PW)
BB={}
for w in 'balon cabai mawar tangan radio jagung sapu pisang roket daun botol layangan bulan kucing tomat pesawat hujan baca mata raja sapi roda bola buku topi kuda perahu'.split():BB['k_'+w]=w+'!'
for w in 'baca mata raja sapi roda bola buku topi kuda perahu'.split():BB['s_'+w]=f'Ayo susun kata {w}!';BB['h_'+w]=f'Hebat! Kamu bisa membaca {w}!'
for k,v in re.findall(r"(\w+):'([^']+)'",re.search(r'const UCAP=\{(.*?)\};',rd('bus-baca'))[1]):BB[k]=v
def key(s):
    q=s.strip().endswith('?');return re.sub(r'\s+',' ',re.sub(r'[^a-z\- ]','',s.lower())).strip()+('?' if q else '')

import re
from piper import PiperVoice
from pi import V
L='''apel ˈapəl|apelnya apəlɲˈa|bebek bˈɛbɛk|bebeknya bɛbˈɛkɲa|berapa bərˈapa|berenang bərənˈaŋ|berhitung bərhˈituŋ|berikutnya bərikˈutɲa|berlayar bərlˈajar|besar bəsˈar
betul bətˈul|buldoser buldˈosər|cepat tʃəpˈat|ceri tʃˈɛri|cokelat tʃokəlˈat|crane krˈɛn|delapan dəlˈapan|derek dˈɛrɛk|drone drˈon|ekskavator ɛkskavˈator|ember ˈɛmbɛr|empat əmpˈat|enak ˈɛnak|enam ənˈam|es ˈɛs
feri fˈɛri|gerbong ɡərbˈoŋ|hebat hˈɛbat|helikopter hɛlikˈoptər|hewannya hɛwˈanɲa|hore horˈe|hovercraft hˈofərkrɛf|jeruk dʒərˈuk|jeruknya dʒərˈukɲa|jes dʒˈɛs|jet dʒˈɛt|kebakaran kəbakˈaran|kebakarannya kəbakarˈanɲa|kecil kətʃˈil
kelinci kəlˈintʃi|kemping kˈɛmpiŋ|kenal kənˈal|kendaraannya kəndaraˈanɲa|kenyang kəɲˈaŋ|keren kərˈɛn|kereta kərˈɛta|krem krˈɛm|kue kˈue|kwek kwˈɛk|lebah ləbˈah|lezat ləzˈat|mengambil məŋˈambil|menggali məŋɡˈali|meong mˈɛoŋ
merah mˈɛrah|molen mˈolən|monster mˈonstər|nelayan nəlˈajan|ngeng ŋˈɛŋ|oranye orˈaɲe|pemadam pəmˈadam|pendarat pəndˈarat|pendorong pəndˈoroŋ|penjelajah pəndʒəlˈadʒah|perahu pərˈahu|pesawat pəsˈawat|pesiar pəsˈiar|petik pətˈik|petok pətˈok
puzzlenya pazəlɲˈa|roket rˈokɛt|satelit satəlˈit|sedan sˈɛdan|segar səɡˈar|segitiga səɡitˈiɡa|sekali səkˈali|selam səlˈam|semangka səmˈaŋka|semangkanya səmaŋkˈaɲa|sembilan səmbˈilan|semua səmˈua|sepuluh səpˈuluh|skuter skˈutər|stiker stˈikər
stroberi strobˈɛri|stroberinya strobɛrˈiɲa|tempatnya təmpˈatɲa|tempur təmpˈur|terbang tərbˈaŋ|terbangkan tərbˈaŋkan|terima tərˈima|trailer trˈɛilər|wortel wˈortəl|zebra zˈɛbra|zeppelin zˈɛpəlin
suv ˌɛsˌufˈe|ufo ˈufo|quran kurʔˈan|xilofon silofˈon|vas fˈas|xilofon silˈofon|sport spˈor|jumbo dʒˈumbo|hafiz hˈafis|hmm həmm|mmm mmm|aaah ˈaːh|auuum ˈaʊːm|moo mˈoː|truuut trˈuːt|tuuut tˈuːt|boks bˈoks|forklift forklˈif|bak bˈak|abu-abu ˈabu ˈabu|kupu-kupu kˈupu kˈupu|ulang-alik ˈulaŋ ˈalik|toska tˈoska|saja sˈadʒa|yang jaŋ|roti rˈoti|kenalan kənˈalan|dengar dəŋˈar|sekarang səkˈaraŋ|bernyanyi bərɲˈaɲi|ketuk kətˈuk|membaca məmbˈatʃa|berangkat bəraŋkˈat|di di|kapal kˈapal|donat dˈonat|wiu wˈiu|wug wˈuɡ|blub blˈub|gruk ɡrˈuk|tut tˈut|bajaj bˈadʒai|lain lˈain|daun dˈaun|laut lˈaut|harimau harimˈaʊ|hijau hˈidʒaʊ|mau mˈaʊ|kita kˈita|besok bˈɛsok'''
D={}
for e in re.split(r'[|\n]',L):
    w,p=e.split(' ',1);D[w]=p
HUR=dict(A='ˈa',B='bˈe',C='tʃˈe',D='dˈe',E='ˈe',F='ˈɛf',G='ɡˈe',H='hˈa',I='ˈi',J='dʒˈe',K='kˈa',L='ˈɛl',M='ˈɛm',N='ˈɛn',O='ˈo',P='pˈe',Q='kˈi',R='ˈɛr',S='ˈɛs',T='tˈe',U='ˈu',V='fˈe',W='wˈe',X='ˈɛks',Y='jˈe',Z='zˈɛt')
C={}
def wp(w):
    if w in D:return D[w]
    if w not in C:C[w]=''.join(V.phonemize(w)[0]).strip(' .')
    return C[w]
def ph(s):
    s=s.strip()
    if m:=re.fullmatch(r'([A-Z])\.\.\.',s):return HUR[m[1]]+'.'
    if m:=re.fullmatch(r'Huruf ([A-Z])\.',s):return 'hˈuruf '+HUR[m[1]]+'.'
    if m:=re.search(r'huruf ((?:[A-Z], )+[A-Z])!',s):return ' '.join(wp(w) for w in s[:m.start()].lower().split())+' hˈuruf '+', '.join(HUR[c] for c in m[1].split(', '))+'!'
    s=s.replace('...',',')
    return ' '.join((wp(m[1])+m[2]) for w in s.lower().split() if (m:=re.fullmatch(r"([a-z\-]+)([.,!?]*)",w)))

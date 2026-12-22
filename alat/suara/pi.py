import numpy as np, parselmouth
from piper import PiperVoice
from piper.config import SynthesisConfig
P='/home/claude/tts/dl_vits-piper-id_ID-news_tts-medium/vits-piper-id_ID-news_tts-medium/id_ID-news_tts-medium.onnx'
V=PiperVoice.load(P);SR=22050
import unicodedata
def syn(ph,ls=1.15,ns=.5,nw=.6):
    ids=V.phonemes_to_ids(list(unicodedata.normalize('NFD',ph)))
    r=V.phoneme_ids_to_audio(ids,SynthesisConfig(length_scale=ls,noise_scale=ns,noise_w_scale=nw))
    return np.asarray(r[0] if isinstance(r,tuple) else r,dtype=np.float32).ravel()
def track(x,fmax=5500):
    s=parselmouth.Sound(x.astype(float),SR);f=s.to_formant_burg(time_step=.01,maximum_formant=fmax);i=s.to_intensity(time_step=.01);p=s.to_pitch(time_step=.01,pitch_floor=75,pitch_ceiling=500)
    o=[]
    for t in np.arange(.02,len(x)/SR-.02,.01):
        if p.get_value_at_time(t)>0 and (i.get_value(t) or 0)>55:o.append((t,p.get_value_at_time(t),f.get_value_at_time(1,t),f.get_value_at_time(2,t)))
    return np.array(o)

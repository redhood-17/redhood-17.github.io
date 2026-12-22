import sherpa_onnx as so, numpy as np, soundfile as sf, librosa
S='dl_sherpa-onnx-supertonic-3-tts-int8-2026-05-11/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
W='dl_sherpa-onnx-whisper-turbo/sherpa-onnx-whisper-turbo/turbo-'
def sup():
    c=so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=S+'duration_predictor.int8.onnx',text_encoder=S+'text_encoder.int8.onnx',vector_estimator=S+'vector_estimator.int8.onnx',vocoder=S+'vocoder.int8.onnx',tts_json=S+'tts.json',unicode_indexer=S+'unicode_indexer.bin',voice_style=S+'voice.bin'),num_threads=2))
    return so.OfflineTts(c)
def gen(t,text,sid=6,lang='id',speed=1.0,steps=12):
    g=so.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=steps;g.extra={'lang':lang}
    a=t.generate(text,g);return np.array(a.samples,dtype=np.float32),a.sample_rate
def asr(lang='id'):
    r=so.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language=lang,num_threads=2)
    def f(x,sr):
        s=r.create_stream();y=librosa.resample(x,orig_sr=sr,target_sr=16000);y=np.concatenate([np.zeros(4800,np.float32),y,np.zeros(8000,np.float32)]);s.accept_waveform(16000,y);r.decode_stream(s);return s.result.text.strip()
    return f

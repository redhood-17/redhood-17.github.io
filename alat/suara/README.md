Alat pembuat rekaman suara (`suara.mp3`) untuk semua game.

- Mesin: Piper `id_ID-news_tts-medium` (arsip `vits-piper-id_ID-news_tts-medium` di rilis `tts-models` k2-fsa/sherpa-onnx). Pemeriksa: Whisper turbo dari rilis `asr-models`.
- `manifest.py`: semua kalimat tiap game. `lex.py`: kamus pelafalan (e taling dan e pepet, nama huruf).
- `build.py` merekam, `cek.py` memeriksa, `bungkus.py` menulis `suara.mp3` dan daftar `KLIP` di tiap game (membaca `clip/all2.npz`).
- Jalur folder di dalam skrip ditulis untuk `/home/claude`; sesuaikan bila perlu.
- Menambah kalimat: tulis di `manifest.py`, tambah kata berhuruf e ke `lex.py`, lalu rekam dan bungkus ulang.

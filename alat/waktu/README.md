Pengatur waktu bermain untuk semua game (halaman istirahat).

- Aturan: main 20 menit, istirahat 20 detik, paling lama 1 jam sehari. Angkanya di tiga baris pertama `waktu.js`: `MAIN`, `ISTIRAHAT`, `SEHARI`.
- Waktunya satu untuk semua game, disimpan di localStorage `redhood-waktu-1`. Ganti hari, hitungan mulai dari nol.
- `waktu.js` di sini berkas utama. Setelah mengubahnya, salin ke semua folder game dari akar repo:
  `for d in game-*/*/; do cp alat/waktu/waktu.js "$d"; done`
- Game baru: salin `waktu.js` ke foldernya dan pasang `<script src="waktu.js"></script>` di `<head>`, sebelum skrip game.
- Suaranya dibuat `alat/suara/waktu.py` dan tertanam di `waktu.js`.

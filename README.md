# LiveTalking (host live realistis, MuseTalk 1.5) — app adaLOCAL

Host live berwajah manusia yang bibirnya bergerak mengikuti suara secara real-time, berjalan di GPU komputermu.
Dibangun di atas [LiveTalking](https://github.com/lipku/LiveTalking) (Apache-2.0) + [MuseTalk 1.5](https://github.com/TMElyralab/MuseTalk)
(kode MIT), dengan tambalan adaCODE agar real-time di GPU kelas menengah.

## Isi repo
| Berkas | Fungsi |
|---|---|
| `adacode.json` | manifes yang dibaca pemasang adaCODE App — **dibangun** oleh `bangun_manifes.py`, jangan disunting manual |
| `tambalan.py` | 3 tambalan pada LiveTalking @`6bdf4ddb`: cudnn.benchmark, dekoder TAESD, antrean WebRTC tanpa polling |
| `unduh_model.py` | unduh model dari sumber resmi (±3,8 GB), bisa dilanjutkan bila terputus |
| `kebutuhan.txt` | versi paket terpatok (dipasang `--no-deps`) — hasil venv yang terbukti jalan 30 Des 2026 |

## Angka uji (RTX 2060 SUPER 8 GB · Ryzen 5 2600 · Windows 11, 30 Des 2026)
| | Tanpa tambalan | Dengan tambalan |
|---|---|---|
| fps saat bicara (live WebRTC) | ±14,5 (suara tersendat) | 25–31 |
| Kemampuan GPU (UNet + dekoder) | 17 fps | 58 fps |
| Jendela 10 dtk tersendat > 0,7 dtk | 12% (uji 1 jam) | 2% (uji bersih) |
| VRAM | — | ±3,5 GB |

## Cara pakai
1. Pasang dari katalog adaLOCAL di adaCODE App, tekan **JALANKAN** (server di `http://127.0.0.1:8010`).
2. Uji cepat: buka `http://127.0.0.1:8010/webrtcapi.html` → Start → ketik kalimat → Send.
3. Siaran: Mode Live adaGENTIC → 🖥 Mode Panggung → pilih **Host realistis (adaLOCAL)** → tangkap jendela panggung di OBS.

## Batasan yang diketahui
- Jangan jalankan bersamaan dengan *Suara Klon Lokal* (VoxCPM2) di GPU 8 GB — terbukti live membeku (0,7 fps).
- Encoder NVENC sengaja TIDAK dipakai: diuji, tersendat naik ke 21%.
- **Lisensi bobot**: README MuseTalk menyatakan model boleh dipakai untuk apa pun termasuk komersial, tetapi FAQ-nya meminta
  konfirmasi pemakaian komersial ke pemilik dataset HDTF. Bobot pemisah wajah (BiSeNet) dilatih CelebAMask-HQ yang diklaim
  khusus riset — hanya dipakai saat membuat wajah. Pastikan sendiri sebelum dipakai komersial.
- Wajah orang nyata wajib dengan izin tertulis orangnya; tampilkan label "Host AI" saat siaran.

"""Bangun adacode.json dari berkas di repo ini (skrip disematkan lewat aksi `tulis`). Jalankan sesudah mengubah skrip:
    python bangun_manifes.py
"""
import json
from pathlib import Path

D = Path(__file__).parent
LT_SHA = '6bdf4ddb889e2667508541f2515a756537fc901b'   # LiveTalking 17 Des 2026 — tambalan.py diuji pada commit ini
PY = 'env\\Scripts\\python.exe'
UV = f'uv pip install --python {PY}'

def tulis(nama):
    return {'aksi': 'tulis', 'buat': nama, 'teks': (D / nama).read_text(encoding='utf-8')}

manifes = {
    'id': 'host-live',
    'nama': 'Host Live Realistis',
    'deskripsi': 'Host live berwajah manusia yang bibirnya bergerak mengikuti suara secara real-time — dijalankan di GPU komputermu '
                 '(MuseTalk 1.5 + LiveTalking). Wajah dibuat dari video 10–20 detik; tampil di Mode Panggung adaGENTIC untuk OBS / TikTok Live Studio.',
    'kategori': 'Video',
    'tag': 'Video Related',
    'sumber': 'https://github.com/lipku/LiveTalking',
    'lisensi': 'Apache-2.0 (LiveTalking) · MIT (kode MuseTalk) — bobot MuseTalk: lihat catatan HDTF di README',
    'sorot': [
        'Real-time di RTX 2060 SUPER 8 GB: 25–31 fps saat bicara (dekoder TAESD, uji 30 Des 2026).',
        'Wajah dibuat dari video pendek — tanpa studio, tanpa langganan wajah per menit.',
        'Stabil 1 jam nonstop: VRAM ±3,5 GB, GPU maks 75°C.',
        'Suara dari adaVOICE (kredit) — wajah Rp 0 karena berjalan di komputermu.',
    ],
    'perkiraan': {
        'disk_mb': 9000,
        'ram_mb': 4500,
        'catatan': 'PyTorch CUDA ±3 GB + paket ±1,5 GB + model ±3,8 GB. Butuh GPU NVIDIA ≥ 8 GB (pakai ±3,5 GB VRAM). '
                   'Jangan jalankan bersamaan dgn Suara Klon Lokal di GPU 8 GB (terbukti live membeku). CPU ≥ 6 inti disarankan.',
    },
    'ikon': 'host-live.png',
    'versi_manifes': 1,
    'butuh_gpu': True,
    'bisa_pindah_vps': False,
    'os_didukung': ['win32'],
    'app_minimal': '0.3.59',
    'prasyarat': [{'alat': 'git'}, {'alat': 'uv'}],
    'pasang': [
        {'aksi': 'log', 'pesan': 'Mengunduh LiveTalking (dipatok versi teruji)…'},
        {'aksi': 'shell', 'perintah_windows': f'cmd /C "git clone https://github.com/lipku/LiveTalking LiveTalking && git -C LiveTalking checkout {LT_SHA}"'},
        {'aksi': 'log', 'pesan': 'Menyiapkan Python 3.12…'},
        {'aksi': 'venv', 'buat': 'env', 'python': '3.12'},
        {'aksi': 'log', 'pesan': 'Memasang PyTorch CUDA 12.8 (±3 GB, sekali saja)…'},
        {'aksi': 'shell', 'perintah_windows': f'{UV} torch==2.9.1 torchvision==0.24.1 torchaudio==2.9.1 --index-url https://download.pytorch.org/whl/cu128'},
        {'aksi': 'log', 'pesan': 'Memasang paket pendukung (versi terpatok)…'},
        tulis('kebutuhan.txt'),
        {'aksi': 'shell', 'perintah_windows': f'{UV} --no-deps -r kebutuhan.txt'},
        tulis('tambalan.py'),
        tulis('unduh_model.py'),
        {'aksi': 'log', 'pesan': 'Menerapkan tambalan adaCODE (TAESD, cudnn, antrean WebRTC)…'},
        {'aksi': 'shell', 'perintah_windows': f'{PY} tambalan.py LiveTalking'},
        {'aksi': 'log', 'pesan': 'Mengunduh model dari sumber resmi (±3,8 GB)…'},
        {'aksi': 'shell', 'perintah_windows': f'{PY} unduh_model.py LiveTalking'},
        {'aksi': 'log', 'pesan': 'Membuat wajah contoh (±2 menit)…'},
        {'aksi': 'shell', 'perintah_windows': 'cmd /C "if not exist contoh mkdir contoh && curl.exe -sL --retry 3 -o contoh\\yongen.mp4 '
                                              'https://github.com/TMElyralab/MuseTalk/raw/main/data/video/yongen.mp4 && cd LiveTalking && set PYTHONPATH=. '
                                              '&& set PYTHONIOENCODING=utf-8 && ..\\env\\Scripts\\python.exe avatars\\musetalk\\genavatar.py '
                                              '--file ..\\contoh\\yongen.mp4 --avatar_id musetalk_contoh --version v15"'},
        {'aksi': 'log', 'pesan': 'Host Live terpasang. Tekan JALANKAN, lalu sambungkan dari Mode Panggung adaGENTIC.'},
    ],
    'jalan': {
        'perintah_windows': 'cmd /C "cd LiveTalking && ..\\env\\Scripts\\python.exe app.py --model musetalk --avatar_id musetalk_contoh '
                            '--batch_size 8 --tts edgetts --REF_FILE id-ID-ArdiNeural --transport webrtc --listenport 8010"',
        'env': {'PYTHONPATH': '.', 'MUSETALK_TAESD': '1', 'PYTHONIOENCODING': 'utf-8'},
        'tanda_siap': 'start http server',
        'url_cadangan': 'http://127.0.0.1:8010/webrtcapi.html',
        'batas_tunggu_detik': 300,
    },
}

(D / 'adacode.json').write_text(json.dumps(manifes, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print('adacode.json ditulis,', len(manifes['pasang']), 'langkah pasang')

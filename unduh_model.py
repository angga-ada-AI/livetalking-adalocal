"""Unduh model Host Live (sekali saat pasang) ke LiveTalking/models — ±3,8 GB. Dilewati bila berkas sudah utuh.

Sumber resmi (pengguna mengunduh langsung dari pemiliknya; adaCODE tidak menyebarkan ulang bobot):
  MuseTalk 1.5 (TMElyralab), sd-vae-ft-mse (Stability AI, MIT), whisper-tiny (OpenAI, Apache-2.0),
  TAESD (madebyollin, MIT), BiSeNet face-parsing (zllrunning) + resnet18 (torchvision).
"""
import sys
import time
import urllib.request
from pathlib import Path

HF = 'https://huggingface.co'
AKAR = Path(sys.argv[1] if len(sys.argv) > 1 else 'LiveTalking') / 'models'
# (url relatif HF, tujuan relatif models/, ukuran minimal byte)
DAFTAR = [
    ('TMElyralab/MuseTalk/resolve/main/musetalkV15/unet.pth', 'musetalkV15/unet.pth', 3_000_000_000),
    ('TMElyralab/MuseTalk/resolve/main/musetalkV15/musetalk.json', 'musetalkV15/musetalk.json', 500),
    ('stabilityai/sd-vae-ft-mse/resolve/main/config.json', 'sd-vae/config.json', 300),
    ('stabilityai/sd-vae-ft-mse/resolve/main/diffusion_pytorch_model.safetensors', 'sd-vae/diffusion_pytorch_model.safetensors', 300_000_000),
    ('openai/whisper-tiny/resolve/main/config.json', 'whisper/config.json', 500),
    ('openai/whisper-tiny/resolve/main/pytorch_model.bin', 'whisper/pytorch_model.bin', 140_000_000),
    ('openai/whisper-tiny/resolve/main/preprocessor_config.json', 'whisper/preprocessor_config.json', 1000),
    ('madebyollin/taesd/resolve/main/config.json', 'taesd/config.json', 300),
    ('madebyollin/taesd/resolve/main/diffusion_pytorch_model.safetensors', 'taesd/diffusion_pytorch_model.safetensors', 9_000_000),
    ('ManyOtherFunctions/face-parse-bisent/resolve/main/79999_iter.pth', 'face-parse-bisent/79999_iter.pth', 50_000_000),
    ('ManyOtherFunctions/face-parse-bisent/resolve/main/resnet18-5c106cde.pth', 'face-parse-bisent/resnet18-5c106cde.pth', 40_000_000),
]


def unduh(url, tujuan, minimal):
    if tujuan.exists() and tujuan.stat().st_size >= minimal:
        print(f'sudah ada: {tujuan.relative_to(AKAR)}')
        return
    tujuan.parent.mkdir(parents=True, exist_ok=True)
    sementara = tujuan.with_suffix(tujuan.suffix + '.sebagian')
    for coba in range(1, 6):
        try:
            awal = sementara.stat().st_size if sementara.exists() else 0
            req = urllib.request.Request(url, headers={'User-Agent': 'adaLOCAL-hostlive', **({'Range': f'bytes={awal}-'} if awal else {})})
            with urllib.request.urlopen(req, timeout=60) as r, open(sementara, 'ab' if awal and r.status == 206 else 'wb') as f:
                total = int(r.headers.get('Content-Length') or 0) + (awal if r.status == 206 else 0)
                n, cetak = (awal if r.status == 206 else 0), time.time()
                while blok := r.read(1 << 20):
                    f.write(blok); n += len(blok)
                    if time.time() - cetak > 5:
                        print(f'  {tujuan.name}: {n / 1e6:.0f}/{total / 1e6:.0f} MB', flush=True); cetak = time.time()
            if sementara.stat().st_size < minimal:
                raise IOError(f'ukuran {sementara.stat().st_size} < {minimal}')
            sementara.replace(tujuan)
            print(f'ok: {tujuan.relative_to(AKAR)} ({tujuan.stat().st_size / 1e6:.0f} MB)')
            return
        except Exception as e:
            print(f'  coba {coba}/5 gagal ({e}); ulang…', flush=True)
            time.sleep(3 * coba)
    sys.exit(f'GAGAL mengunduh {url}')


def main():
    for rel, tujuan, minimal in DAFTAR:
        unduh(f'{HF}/{rel}', AKAR / tujuan, minimal)
    print('semua model siap')


if __name__ == '__main__':
    main()

"""Tambalan adaCODE untuk LiveTalking (dipatok commit 6bdf4ddb, 17 Des 2026) — dijalankan sekali saat pasang.

Semua angka dari uji 30 Des 2026 di RTX 2060 SUPER 8 GB + Ryzen 5 2600 (docs/host-live-ai-evaluasi-pdf-stack.md):
  1. cudnn.benchmark      : tanpa ini MuseTalk 3,9 fps; dengan ini 15,7 fps.
  2. dekoder TAESD        : VAE asli ±22 fps = leher botol; TAESD ±220 fps → 58 fps total (live 25–31 fps). PSNR ±31 dB.
                            Mati dgn env MUSETALK_TAESD=0.
  3. antrean WebRTC       : polling get_nowait + sleep(0.005) (±200×/dtk per track) → tersendat 12% jendela 10 dtk;
                            diganti penantian di executor → 2% (uji bersih).
Idempoten: menjalankan ulang tidak menambal dua kali. Gagal keras bila jangkar upstream berubah.
"""
import sys
from pathlib import Path

AKAR = Path(sys.argv[1] if len(sys.argv) > 1 else 'LiveTalking')
PENANDA = '# [adaCODE]'

TAMBALAN = [
    ('avatars/musetalk_avatar.py',
     '    vae, unet, pe = load_all_model()\n',
     '    vae, unet, pe = load_all_model()\n'
     '    torch.backends.cudnn.benchmark = True  # [adaCODE] 3,9 -> 15,7 fps di RTX 2060S\n'),
    ('avatars/musetalk_avatar.py',
     '    unet.model = unet.model.half().to(device)\n',
     '    unet.model = unet.model.half().to(device)\n'
     '    if os.environ.get(\'MUSETALK_TAESD\', \'1\') == \'1\':  # [adaCODE] dekoder mini TAESD (VAE asli = leher botol)\n'
     '        from diffusers import AutoencoderTiny\n'
     '        tae = AutoencoderTiny.from_pretrained(\'./models/taesd\', torch_dtype=torch.half).to(device).eval()\n'
     '        def decode_tae(latents):\n'
     '            img = tae.decode(latents.to(torch.half)).sample\n'
     '            img = (img / 2 + 0.5).clamp(0, 1).detach().cpu().permute(0, 2, 3, 1).float().numpy()\n'
     '            return (img * 255).round().astype(\'uint8\')[..., ::-1]\n'
     '        vae.decode_latents = decode_tae\n'
     '        logger.info(\'MuseTalk memakai dekoder TAESD\')\n'),
    ('server/webrtc.py',
     '        while True:\n'
     '            try:\n'
     '                frame, eventpoint = self._queue.get_nowait()\n'
     '                break\n'
     '            except queue.Empty:\n'
     '                await asyncio.sleep(0.005)\n',
     '        # [adaCODE] tunggu di executor, bukan polling 5 ms (tersendat 12% -> 2%)\n'
     '        try:\n'
     '            frame, eventpoint = self._queue.get_nowait()\n'
     '        except queue.Empty:\n'
     '            loop = asyncio.get_running_loop()\n'
     '            while True:\n'
     '                try:\n'
     '                    frame, eventpoint = await loop.run_in_executor(None, self._queue.get, True, 0.2)\n'
     '                    break\n'
     '                except queue.Empty:\n'
     '                    if self.readyState != "live":\n'
     '                        raise Exception("track stopped")\n'),
]


def main():
    for rel, lama, baru in TAMBALAN:
        f = AKAR / rel
        s = f.read_text(encoding='utf-8')
        kunci = baru.split('[adaCODE]')[1].splitlines()[0]
        if kunci in s:
            print(f'sudah ditambal: {rel}')
            continue
        if s.count(lama) != 1:
            sys.exit(f'GAGAL: jangkar tidak ditemukan tepat sekali di {rel} — LiveTalking upstream berubah?')
        f.write_text(s.replace(lama, baru), encoding='utf-8')
        print(f'ditambal: {rel}')
    print('tambalan adaCODE selesai')


if __name__ == '__main__':
    main()

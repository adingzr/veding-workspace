# RESTORE CHECKLIST

## Saat pindah ke VPS/device baru

1. Install OpenClaw
2. Clone repo workspace
3. Clone repo secrets
4. Copy isi repo secrets ke `~/.openclaw/`
5. Pastikan permission file aman
6. Jalankan / restart OpenClaw
7. Tes:
   - chat masuk
   - memory kebaca
   - posting Telegram jalan
   - skill lokal kebaca

## Yang harus dicek setelah restore

- `IDENTITY.md` masih benar
- `USER.md` masih benar
- `MEMORY.md` ada
- folder `memory/` ikut terbawa
- `openclaw.json` sudah kembali
- token Telegram aktif
- channel target masih benar: `@newsglobalri`
- chat ID target: `-1003194878726`

## Tes cepat setelah restore

- Kirim pesan: `halo`
- Minta: `riset keuangan`
- Pilih satu angle
- Reply `posting`
- Pastikan post masuk ke channel

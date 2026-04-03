# VPS STRUCTURE PLAN

## Tujuan

Membuat struktur folder yang manusiawi di VPS supaya:
- file kerja Veding tidak campur aduk
- script automasi/custom punya rumah yang jelas
- backup lebih gampang
- Tuan tidak pusing membedakan file OpenClaw vs file custom
- pemikiran, workflow, dan perkembangan Veding tidak tertinggal

---

## Prinsip Besar

Pisahkan 3 wilayah:

1. **OpenClaw system area** → untuk file sistem OpenClaw
2. **Workspace area** → untuk identitas, memori, skill, dan catatan kerja Veding
3. **Automation area** → untuk script custom buatan Tuan/Veding

Jangan jadikan semua file numpuk di satu tempat campur aduk.

---

## Struktur yang disarankan

```text
/home/captunading/
├── openclaw/
│   ├── docker/
│   ├── backups/
│   └── notes/
├── automations/
│   ├── reward-hunter/
│   │   ├── reward_watch.sh
│   │   ├── logs/
│   │   ├── state/
│   │   └── README.md
│   ├── telegram-tools/
│   └── misc/
├── scripts/
│   └── README.md
└── restore/
    └── README.md
```

---

## Penjelasan Tiap Folder

### `/home/captunading/openclaw/`
Rumah utama deployment OpenClaw level VPS.

Isi yang cocok:
- docker compose
- file deployment
- catatan setup VPS
- backup arsip manual

### `/home/captunading/automations/`
Tempat semua script automasi custom.

Ini penting karena semua script tambahan sebaiknya **tidak ditaruh campur** di folder internal OpenClaw yang ownership-nya kadang beda.

### `/home/captunading/automations/reward-hunter/`
Rumah khusus reward hunter.

Isi:
- script utama
- log
- state anti-duplikat
- catatan sumber dan filter

### `/home/captunading/scripts/`
Tempat script kecil/manual yang bukan automasi periodik.

### `/home/captunading/restore/`
Tempat catatan restore, helper file, dan panduan recovery kalau pindah VPS/device.

---

## Aturan Penempatan File

### Taruh di Workspace OpenClaw jika file itu adalah:
- memory
- identity
- soul
- user context
- skill
- tool internal Veding
- catatan riset
- backup plan
- restore checklist

### Taruh di Automation area jika file itu adalah:
- script cron
- watcher
- scraper
- helper custom VPS
- log custom automation
- state file custom

### Taruh di Secrets repo jika file itu adalah:
- token
- credentials
- identity auth
- device auth
- `openclaw.json`

---

## Backup Strategy yang Dipakai

### Repo 1 — Workspace
Backup untuk:
- identitas Veding
- memori
- skill
- tools
- catatan kerja
- dokumentasi struktur VPS

### Repo 2 — Secrets
Backup untuk:
- config sensitif
- credentials
- identity/device auth

### Backup automation custom
Script custom yang penting sebaiknya juga ikut masuk repo workspace **atau** repo automation terpisah.
Untuk sekarang, paling sederhana: dokumentasi dan pemikiran tetap ada di workspace, sedangkan script yang benar-benar dipakai di VPS bisa diduplikasi ke area `automations/`.

---

## Prinsip Penting Supaya Tidak Ada Pemikiran Hilang

- Semua keputusan penting harus ditulis ke file
- Semua perubahan penting harus di-commit
- Semua workflow penting harus punya catatan restore
- Jangan andalkan ingatan session/chat saja
- Jangan biarkan automasi penting hidup tanpa dokumentasi lokasi dan fungsi

---

## Langkah Implementasi Bertahap

1. Buat struktur folder manusiawi di `/home/captunading/`
2. Pindahkan script custom ke `automations/`
3. Simpan log dan state script custom di foldernya sendiri
4. Dokumentasikan tiap automasi dalam README kecil
5. Commit catatan struktur ke repo workspace
6. Jika perlu, backup script final ke repo juga

---

## Hasil yang Diinginkan

Setelah struktur ini dipakai:
- Tuan tahu file OpenClaw ada di mana
- Tuan tahu script custom ada di mana
- Tuan tahu secrets ada di mana
- Tuan tahu backup ada di mana
- migrasi VPS jadi lebih gampang
- reward hunter dan automasi lain tidak bikin pusing lagi

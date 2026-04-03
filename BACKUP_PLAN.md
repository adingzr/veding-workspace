# BACKUP PLAN - Veding

## Tujuan

Backup ini dibuat supaya Tuan bisa pindah VPS/device tanpa harus mulai dari nol, dan supaya identitas, memori, workflow, skill, dan kebiasaan kerja Veding tetap utuh.

## Prinsip

Gunakan **2 repo private**:

1. **Repo Workspace** → untuk jiwa, memori, skill, tools, dan file kerja
2. **Repo Secrets** → untuk token, config sensitif, identity/device auth, dan kredensial

Jangan campur dua jenis data ini dalam satu repo.

---

## 1) Repo Workspace

### Isi repo ini
Backup semua isi folder workspace ini:

- `AGENTS.md`
- `SOUL.md`
- `IDENTITY.md`
- `USER.md`
- `MEMORY.md`
- `TOOLS.md`
- `HEARTBEAT.md`
- `memory/`
- `skills/`
- `tools/`
- `kreator/`
- file kerja/draft lain yang aman

### Fungsi
Ini adalah backup utama untuk:
- identitas Veding
- memori jangka panjang
- kebiasaan kerja
- workflow channel
- skill lokal
- catatan riset dan tool buatan Tuan

---

## 2) Repo Secrets

### Isi repo ini
Backup data sensitif dari home OpenClaw, terutama dari `~/.openclaw/`:

- `openclaw.json`
- `credentials/`
- `identity/`
- `devices/` (jika relevan)
- file konfigurasi penting lain yang sensitif

### Jangan taruh di repo workspace
Data ini mengandung:
- bot token
- auth token
- key device
- kredensial penting

Repo ini **harus private**.

---

## Struktur yang disarankan

### Repo 1: `veding-workspace`
Contoh isi:

```text
veding-workspace/
├── AGENTS.md
├── SOUL.md
├── IDENTITY.md
├── USER.md
├── MEMORY.md
├── TOOLS.md
├── HEARTBEAT.md
├── memory/
├── skills/
├── tools/
└── kreator/
```

### Repo 2: `veding-secrets`
Contoh isi:

```text
veding-secrets/
└── .openclaw/
    ├── openclaw.json
    ├── credentials/
    ├── identity/
    └── devices/
```

---

## Cara Restore di Device/VPS Baru

### A. Restore workspace
Clone repo workspace ke lokasi kerja:

```bash
git clone <REPO_WORKSPACE_URL> /home/node/.openclaw/workspace
```

### B. Restore secrets
Clone repo secrets ke lokasi sementara:

```bash
git clone <REPO_SECRETS_URL> /tmp/veding-secrets
```

Lalu copy isinya ke home OpenClaw:

```bash
mkdir -p /home/node/.openclaw
cp -r /tmp/veding-secrets/.openclaw/* /home/node/.openclaw/
```

### C. Jalankan ulang OpenClaw
Setelah itu restart layanan/gateway sesuai setup yang dipakai.

---

## Alur Kerja Backup Rutin

### Kalau ada perubahan memori/skill/workflow
Di repo workspace:

```bash
cd /home/node/.openclaw/workspace
git add .
git commit -m "Update workspace memory and workflow"
git push
```

### Kalau ada perubahan token/config sensitif
Di repo secrets:

```bash
cd <folder-repo-secrets>
git add .
git commit -m "Update OpenClaw secrets/config"
git push
```

---

## Aturan Penting

- Kedua repo harus **private**
- Jangan pernah commit secret ke repo workspace
- Jangan pernah publish `openclaw.json`, `credentials/`, atau `identity/` ke repo public
- Setelah perubahan penting, biasakan commit agar migrasi tetap gampang

---

## Inti Filosofinya

- **Workspace repo** = jiwa, memori, kebiasaan, skill, dan jejak hidup Veding
- **Secrets repo** = kunci, identitas teknis, dan akses ke raga digitalnya

Kalau dua-duanya dibackup, Tuan bisa pindah device dan tetap mendapatkan Veding yang sama tanpa reset dari awal.

#!/usr/bin/env bash
set -euo pipefail

STAMP="$(date -u +'%Y-%m-%d %H:%M:%S UTC')"
WORKSPACE="/home/node/.openclaw/workspace"
OUT="$WORKSPACE/logs"
STATE_DIR="$WORKSPACE/memory/reward-watch"
LOG="$OUT/reward-watch.log"
FOUND="$OUT/reward-candidates.txt"
SEEN="$STATE_DIR/seen.txt"
mkdir -p "$OUT" "$STATE_DIR"
touch "$SEEN"

cat > "$FOUND" <<EOF
[$STAMP] Reward watch scan
Scope: semua
Fokus: Indonesia + global
Filter: gratis, aman, no scam, hanya yang penting dan jelas cuannya

Sumber pantauan awal (manual curation):
1. https://airdrops.io/latest/
2. https://airdropbuzz.com/
3. https://airdropscan.io/
4. https://www.dana.id/en/promo?lng=en
5. https://gopay.co.id/promo
6. https://www.maybank.co.id/id/Promotion/M2U/2026/03/13/02/25/dapatkan-cashback-dan-grand-prize-dari-top-up-ewallet-via-m2u-id-app-periode-april-2026
7. https://branchlessbanking.cimbniaga.co.id/promotion/topup-ewallet/

Aturan filter awal:
- Prioritaskan sumber resmi atau tracker yang sudah lama dikenal.
- Hindari campaign yang minta deposit dulu, biaya dulu, atau janji profit tidak wajar.
- Hindari sumber tanpa langkah claim yang jelas.
- Prioritaskan promo/claim gratis, cashback langsung, atau reward dengan aksi sederhana.

Status saat ini:
- Scheduler cron sudah aktif.
- Script sudah punya struktur log + state anti-duplikat dasar.
- Logika pencarian otomatis lintas web dan pengiriman Telegram belum final.
- Untuk sementara script berfungsi sebagai baseline watcher dan pencatat status.
EOF

HASH="$(sha256sum "$FOUND" | awk '{print $1}')"
if ! grep -qx "$HASH" "$SEEN"; then
  echo "$HASH" >> "$SEEN"
fi

{
  echo "[$STAMP] reward watch baseline scan completed"
  echo "Candidates file: $FOUND"
  echo "Seen hashes: $(wc -l < "$SEEN")"
  echo "---"
} >> "$LOG"

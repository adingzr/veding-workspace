import os
from datetime import datetime

# Fungsi untuk menyimpan koreksi
def save_correction(text):
    log_dir = "logs"
    log_file = os.path.join(log_dir, "knowledge_base.txt")
    
    # Buat folder kalau belum ada
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a") as f:
        f.write(f"[{timestamp}] Koreksi: {text}\n")
    return "Koreksi berhasil dicatat, Tuan."

if __name__ == '__main__':
    print("Fungsi siap digunakan untuk mencatat koreksi.")
import os
import csv
import json
import logging

# --- 1) Setup logging sederhana ---
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# --- 2) Membuat folder data ---
folder = "data"
if not os.path.exists(folder):
    os.makedirs(folder)
    logging.info("Folder 'data' berhasil dibuat.")
else:
    logging.info("Folder 'data' sudah ada, lanjut...")

# --- 3) Menulis file CSV ---
csv_path = os.path.join(folder, "presensi.csv")

try:
    with open(csv_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["nim", "nama", "hadir_uts"])
        writer.writerow(["230101", "Mulyadi", 1])
        writer.writerow(["230102", "Budi ", 0])
        writer.writerow(["230103", "Citra Lestari", 1])
    logging.info("File presensi.csv berhasil dibuat dan ditulis.")
except Exception as e:
    logging.error(f"Gagal menulis CSV: {e}")
    print("Terjadi kesalahan saat menulis file CSV.")

# --- 4) Membaca kembali CSV dan menghitung ringkasan ---
json_path = os.path.join(folder, "ringkasan.json")

try:
    total = hadir = 0
    with open(csv_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            total += 1
            if row["hadir_uts"] == "1":
                hadir += 1

    # Hitung persentase
    persentase = (hadir / total) * 100 if total > 0 else 0

    # Simpan hasil ke JSON
    ringkasan = {
        "total_mahasiswa": total,
        "hadir": hadir,
        "persentase_hadir": f"{persentase:.2f}%"
    }

    with open(json_path, mode="w", encoding="utf-8") as file:
        json.dump(ringkasan, file, indent=4)

    logging.info("File ringkasan.json berhasil dibuat.")
    print("Proses selesai. Data ringkasan tersimpan di data/ringkasan.json.")

except Exception as e:
    logging.error(f"Gagal membaca atau menulis data: {e}")
    print("Terjadi kesalahan saat membaca/menulis file.")

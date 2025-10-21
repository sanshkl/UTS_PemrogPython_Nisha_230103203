import os
import csv
import json
import logging

# --- 1) Buat folder data dulu SEBELUM logging ---
if not os.path.exists("data"):
    os.makedirs("data")

# --- 2) Baru setup logging ---
logging.basicConfig(
    filename='data/log_presensi.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def main():
    # --- 3) Menulis file CSV ---
    data_csv = [
        ["nim", "nama", "hadir_uts"],
        ["230103001", "Nisha Salsabilla", 1],
        ["230103209", "Diva Sari", 0],
        ["230103188", "Desti Sari", 1]
    ]

    try:
        with open("data/presensi.csv", mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(data_csv)
        logging.info("Berhasil menulis file presensi.csv")
    except Exception as e:
        logging.error(f"Gagal menulis CSV: {e}")
        print("❌ Terjadi kesalahan saat menulis file CSV.")
        return

    # --- 4) Membaca CSV & membuat ringkasan JSON ---
    try:
        with open("data/presensi.csv", mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            data = list(reader)

        total = len(data)
        hadir = sum(int(row["hadir_uts"]) for row in data)
        persentase = (hadir / total) * 100 if total > 0 else 0

        ringkasan = {
            "total_mahasiswa": total,
            "jumlah_hadir": hadir,
            "persentase_hadir": round(persentase, 2)
        }

        with open("data/ringkasan.json", mode="w", encoding="utf-8") as f:
            json.dump(ringkasan, f, indent=4)

        logging.info("Berhasil membaca CSV dan menyimpan ringkasan.json")
        print("✅ Proses selesai. File ringkasan.json berhasil dibuat.")

    except Exception as e:
        logging.error(f"Gagal membaca / menulis file JSON: {e}")
        print("❌ Terjadi kesalahan saat membaca CSV atau menulis JSON.")

if __name__ == "__main__":
    logging.info("Program dimulai.")
    main()
    logging.info("Program selesai dijalankan.")

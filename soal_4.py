# Program: Jadwal Kuliah per Hari (input dari terminal)

def jadwal_hari(hari):
    """
    Menampilkan jadwal kuliah berdasarkan hari yang dimasukkan.
    """
    # Data jadwal (list of dict)
    jadwal = [
        {"hari": "Senin", "mata_kuliah": "Algoritma & Pemrograman", "jam": "08.00 - 09.40"},
        {"hari": "Selasa", "mata_kuliah": "Basis Data", "jam": "10.00 - 11.40"},
        {"hari": "Rabu", "mata_kuliah": "Pemrograman Visual", "jam": "13.00 - 14.40"},
        {"hari": "Kamis", "mata_kuliah": "Statistik", "jam": "08.00 - 09.40"},
        {"hari": "Jumat", "mata_kuliah": "Sistem Operasi", "jam": "09.00 - 10.40"}
    ]

    # Pencarian jadwal berdasarkan hari
    for j in jadwal:
        if j["hari"].lower() == hari.lower():
            return f"{j['hari']}: {j['mata_kuliah']} ({j['jam']})"

    return "Jadwal tidak ditemukan."


# --- Bagian utama program ---
print("=== CEK JADWAL KULIAH ===")
hari_input = input("Masukkan nama hari: ")

hasil = jadwal_hari(hari_input)
print(hasil)

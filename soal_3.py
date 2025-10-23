# Program: Fungsi Perhitungan Ongkir RapidSend

def hitung_ongkir(berat_kg, kota, asuransi=False):
    """
    Menghitung ongkos kirim berdasarkan kota tujuan, berat barang, dan opsi asuransi.
    """
    # Tarif dasar per kota
    tarif_dasar = {
        "Jakarta": 10000,
        "Bandung": 12000,
        "Surabaya": 15000,
        "Yogyakarta": 13000
    }

    # Pastikan kota tersedia
    if kota not in tarif_dasar:
        return "Kota tidak tersedia dalam daftar."

    # Rumus perhitungan
    total = tarif_dasar[kota] + 2000 * berat_kg
    if asuransi:
        total += 3000

    return total


#  Contoh pemanggilan fungsi
print("1. Ongkir ke Surabaya tanpa asuransi:", hitung_ongkir(3, "Surabaya"))
print("2. Ongkir ke Surabaya dengan asuransi:", hitung_ongkir(3, "Surabaya", asuransi=True))

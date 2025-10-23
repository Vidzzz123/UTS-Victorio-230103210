# 1) Meminta tiga angka satu per satu
setoran1 = int(input("Masukkan setoran minggu ke-1: "))
setoran2 = int(input("Masukkan setoran minggu ke-2: "))
setoran3 = int(input("Masukkan setoran minggu ke-3: "))

# 2) Cek validitas input
if setoran1 <= 0 or setoran2 <= 0 or setoran3 <= 0:
    print("Input tidak valid.")
else:
    # 3) Hitung total setoran
    total = setoran1 + setoran2 + setoran3

    # 4) Klasifikasi total
    if total < 300000:
        print("Kategori: Rendah")
    elif total < 600000:
        print("Kategori: Sedang")
    else:
        print("Kategori: Tinggi")

    # Tampilkan total
    print(f"Total setoran: Rp{total}")

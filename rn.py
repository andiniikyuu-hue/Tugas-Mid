
# NIM: 22615040
# Nama: Andini
# Soal 3 - Rekap Nilai Praktikum

# Membuat list berisi tiga tuple (nama, tugas, kuis)
data = [
    ("Ayu", 80, 90),
    ("Budi", 75, 85),
    ("Citra", 90, 88)
]

# Menyiapkan total nilai akhir
total = 0

# Menampilkan judul tabel
print("\n========== REKAP NILAI PRAKTIKUM ==========")
print(f"{'Nama':<10} {'Tugas':>8} {'Kuis':>8} {'Nilai Akhir':>12}")
print("-" * 42)

# Memproses data menggunakan satu loop
for nama, tugas, kuis in data:
    akhir = 0.60 * tugas + 0.40 * kuis
    total = total + akhir

    print(f"{nama:<10} {tugas:>8} {kuis:>8} {akhir:>12.2f}")

# Menghitung rata-rata nilai akhir kelas
rata = total / len(data)

# Menampilkan rata-rata
print("-" * 42)
print(f"{'Rata-rata Nilai Akhir':<27} {rata:>12.2f}")
print("============================================")


# NIM: 22615040
# Nama: Andini
# Soal 2 - Nota Pembelian Paket Praktikum

# Menyimpan nama dan harga produk dalam tuple
produk = ("Paket Kabel", 25000)

# Memasukkan jumlah pembelian
jumlah = int(input("Masukkan jumlah pembelian: "))

# Mengambil nama dan harga dari tuple
nama_paket = produk[0]
harga = produk[1]

# Menghitung subtotal
subtotal = harga * jumlah

# Menghitung diskon menggunakan if-else
if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

# Menghitung total pembayaran
bayar = subtotal - diskon

# Menampilkan nota pembelian
print("\n========== NOTA PEMBELIAN ==========")
print(f"{'Nama Paket':<15}: {nama_paket}")
print(f"{'Jumlah':<15}: {jumlah:>10}")
print(f"{'Harga':<15}: Rp{harga:>12,.2f}")
print(f"{'Subtotal':<15}: Rp{subtotal:>12,.2f}")
print(f"{'Diskon':<15}: Rp{diskon:>12,.2f}")
print(f"{'Bayar':<15}: Rp{bayar:>12,.2f}")
print("====================================")

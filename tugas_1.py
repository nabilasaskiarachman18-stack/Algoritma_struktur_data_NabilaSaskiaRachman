# Input jumlah hari
x = int(input("Masukkan jumlah hari: "))

# Hitung tahun
tahun = x // 365
sisa_hari = x % 365

# Hitung bulan
bulan = sisa_hari // 30
hari = sisa_hari % 30

# Output hasil
print("Hasil konversi:")
print("Tahun :", tahun)
print("Bulan :", bulan)
print("Hari  :", hari)
HARI_PER_TAHUN = 365
HARI_PER_BULAN = 30

jumlah_hari = int(input("Masukkan Jumlah Hari Proyek : "))

tahun = int(jumlah_hari / HARI_PER_TAHUN)
sisa_hari = jumlah_hari - (tahun * HARI_PER_TAHUN)

bulan = int(sisa_hari / HARI_PER_BULAN)
hari = sisa_hari - (bulan * HARI_PER_BULAN)

print("Hasil Konversi : ")
print("Tahun : ", tahun)
print("Bulan : ", bulan)
print("Hari : ", hari)
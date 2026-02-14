print ("Perhitungan pendapat budi selama liburan")
# input
Gaji_per_jam = float (input("masukkin gaji per jam (Rp) : "))
jam_per_minggu = float(input("masukkan jumlah kerja jam per minggu : "))

pendapatan_kotor = Gaji_per_jam * jam_per_minggu * 5
pajak = pendapatan_kotor * 0.14
Pendapatan_bersih = pendapatan_kotor - pajak
pakaian_aksesoris = Pendapatan_bersih * 0.10
alat_tulis = Pendapatan_bersih * 0.01
sisa_uang = Pendapatan_bersih - pakaian_aksesoris - alat_tulis
sedekah = sisa_uang * 0.25
anak_yatim = sedekah * 0.30
kaum_dhuafa = sedekah - anak_yatim

print("HASIL PERHITUNGAN")
print("Pendapatan kotor budi sebelum pajak : Rp", round (pendapatan_kotor, 2 ))
print("pendapatan besih budi setelah pajak: Rp", round (Pendapatan_bersih, 2 ))
print("pakaian dan akesoris (10% : Rp", round ( pakaian_aksesoris, 2))
print("alat tulis (1%): Rp", round ( alat_tulis, 2))
print("jumlah yang sedekahkan (25% sisa uang): Rp", round (sedekah,2))
print("jumlah uang untuk anak yatim (30% dari sedekah): Rp", round (anak_yatim, 2))
print("jumlah uang untuk kaum dhuafa: Rp", round (kaum_dhuafa, 2))

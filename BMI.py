# Menghitung Berat Badan dari BMI

print("Hitung Berat BMI")

tinggi = float(input("Masukkan tinggi badan (meter): "))
bmi_target = float(input("Masukkan BMI yang diperlukan: "))

berat_diperlukan = bmi_target * (tinggi ** 2)

print("BMI yang diperlukan adalah:", round(berat_diperlukan, 2), "kg")
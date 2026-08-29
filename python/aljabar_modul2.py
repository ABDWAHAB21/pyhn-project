# # matriks Teraugmentasi [A|B]
# M = [
#     [2.0, 1.0, 5.0], 
#     [4.0, -1.0, 1.0]
# ]
# print("1. Matriks Awal:")
# for b in M:
#     print(b)

# # =======================================
# # TAHAP 1: ELIMINASI GAUSS
# # =======================================

# # Langkah A: Membuat diagonal utama baris pertama (M[0][0]) menjadi 1 
# pembagi0 = M[0][0]
# for j in range(len(M[0])):
#     M[0][j] = M[0][j] / pembagi0

# # Langkah B: membuat elemen di bawahnya (M[1][0]) menjadi 0
# faktor = M[1][0]
# for j in range(len(M[1])):
#     M[1][j] = M[1][j] - (faktor * M[0][j])

# # Langkah C: membuat digonal utama baris kedua (M[1][1]) menjadi 1
# pembagi1 = M[1][1]
# for j in range(len(M[1])):
#     M[1][j] = M[1][j] / pembagi1

# # =======================================
# # TAHAP 2: ELIMINASI GAUSS-JORDAN
# # =======================================

# # Langkah D: Membuat elemen di atas diagonal (M[0][1]) menjadi 0
# faktor_atas = M[0][1]
# for j in range(len(M[0])):
#     M[0][j] = M[0][j] - (faktor_atas * M[1][j])
# print("\n3. Hasil Gauss-Jordan (Eselon Baris Terduksi): ")
# for b in M:
#     print(b)

# # inisialisasi variabel dan parameter
# x = 0.0   #tebakan awal x
# y = 0.0   #tebakan awal y
# jumlah_iterasi = 10

# print("\nHasil Iterasi Metode Jacobi:")
# print("Iterasi |    x    |    y    ")
# print("-" * 28)

# for i in range(1, jumlah_iterasi + 1):
#     # menghitung nilai baru dengan merujuk pada nilai lama (x dan y)
#     x_baru = (5-y) / 4
#     y_baru = (7-x) / 3

#     #  melakukan pembaruan nilai secara serempak
#     x = x_baru
#     y = y_baru

#     print(f"   {i:2d}   | {x:.5f} | {y:.5f}")


# # inisialisasi variabel dan parameter
# x = 0.0   #tebakan awal x
# y = 0.0   #tebakan awal y
# jumlah_iterasi = 10

# print("\nHasil Iterasi Metode Gauss-Seidel:")
# print("Iterasi |    x    |    y    ")
# print("-" * 28)

# for i in range(1, jumlah_iterasi + 1):
#     # menghitung x baru dan langsung memperbarui variabel x
#     x = (5-y) / 4

#     #  menghitung y baru dengan menggunakan nilai x yang sudah diperbarui
#     y = (7-x) / 3
#     print(f"   {i:2d}   | {x:.5f} | {y:.5f}")
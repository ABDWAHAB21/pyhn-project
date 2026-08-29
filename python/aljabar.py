# 1. definisi matriks
# program 1

matriks_A = [
    [10, 20],
    [30, 40]
]
# 2. akses elemen
print("Elemen baris 1, kolom 1:", matriks_A[0][0])
print("Elemen baris 2, kolom 2:", matriks_A[1][1])
# 3. menghitung jumlah baris dan kolom
jumlah_baris = len(matriks_A)
jumlah_kolom = len(matriks_A[0])
print("Ukuran matriks:", jumlah_baris, "x", jumlah_kolom)



# prgram 2
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]
# siapkan matriks kosonguntuk hasil (2x2)
hasil_tambah = [[0, 0], [0, 0]]
# proses penjumlahan
for i in range(len(A)):             #mengulangi setiap baris
    for j in range(len(A[0])):      #mengulangi setiap kolom
        hasil_tambah[i][j] = A[i][j] + B[i][j]
print("Hasil penjumlahan:")
for baris in hasil_tambah:
    print(baris)


#program 3
#matriks A (2x3)
A = [
    [1, 2, 3],
    [4, 5, 6]
]

# matriks A (3x2)
B = [
    [7, 8],
    [9, 1],
    [2, 3]
]

# 1. siapkan wadah untuk hasil (2x2) berisi nol
hasil = [
    [0, 0],
    [0, 0]
]
# 2. proes perkalian (3 lapis perulangan)
for i in range(len(A)):                             # i = indeks baris A (0 sampai 1)
    for j in range(len(B[0])):                      # j = indeks baris B (0 sampai 1)
        for k in range(len(B)):                     # k = indeks pemghubung (0 sampai 2)
            #rumus: baris A ke-i dikali kolom B ke-j
            hasil[i][j] += A[j][k] * B[k][j]
# 3. cetak hasil
print("Hasil perkalian A X B:")
for baris in hasil:
    print(baris)

program 4
M = [[1, 2, 3],
     [4, 5, 6]]
# matriks M adalah 2x3, maka transposenya adalah 3x2
# siapkan wadah kosong 3x2
M_T = [[0, 0],
       [0, 0],
       [0, 0]]
for i in range(2):
    for j in range(3):
        M_T[j][i] = M[i][j]
print("Matriks Asli (2x3):", M)
print("Hasil Transpose (3x2):", M_T)



#1
# Transformasi Titik
# Titik Awal
P = [2, 3, 1]

# Matriks Translasi
T = [
    [1, 0, 4],
    [0, 1, 5],
    [0, 0, 1]
]

hasil = [0, 0, 0]

for i in range(3):
    for j in range(3):
        hasil[i] += T[i][j] * P[j]

print("Titik hasl transformasi:", hasil)


#2
#Transformasi Garis
A = [1, 2, 1]
B =[4, 5, 1]

T = [
    [1, 0, 3],
    [0, 1, 2],
    [0, 0, 1]
]

def transform(p):
    hasil = [0, 0, 0]
    for i in range(3):
        for j in range(3):
            hasil[i] += T[i][j] * p[j]
    return hasil
print("A baru: ", transform(A))
print("B baru: ", transform(B))




#3
#rotasi
import math
theta = math.radians(90)

R = [
    [math.cos(theta), -math.sin(theta), 0],
    [math.sin(theta), math.cos(theta), 0],
    [0, 0, 1]
]

P = [2, 1, 1]

hasil = [0, 0, 0]

for i in range(3):
    for j in range(3):
        hasil[i] += R[i][j] * P[j]

print("Titik hasil rotasi: ", hasil)



#4
#dilatasi
k = 2

D = [
    [k, 0, 0],
    [0, k, 0],
    [0, 0, 1]
]

p = [2, 3, 1]

hasil = [0, 0, 0]

for i in range(3):
    for j in range(3):
        hasil[i] += D[i][j] * p[j]
print("Hasil dilatasi: ", hasil)




#5
#Kompoisi Transformasi
T1 = [
    [1, 0, 2],
    [0, 1, 3],
    [0, 0, 1]
]

T2 = [
    [2, 0, 0],
    [0, 2, 0],
    [0, 0, 1]
]

T = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

for i in range(3):
    for j in range(3):
        for k in range(3):
            T[i][j] += T1[i][k] * T2[k][j]
print("matriks komposisi: ")
for row in T:
    print(row)



#6
#Transformasi Luas Bangunan
T = [
    [3, 0],
    [0, 2]
]

det = T[0][0] * T[1][1] - T[0][1] * T[1][0]

luas_awal = 120
luas_baru = abs(det) * luas_awal

print("Determinan: ", det)
print("Luas baru: ", luas_baru)


#7
#Program gabungan Transformasi matriks
import math
theta = math.radians(90)

R = [
    [math.cos(theta), -math.sin(theta), 0],
    [math.sin(theta), math.cos(theta), 0],
    [0, 0, 1]

]

T = [
    [1, 0, 4],
    [0, 1, 2],
    [0, 0, 1]
]

TR = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

for i in range(3):
    for j in range(3):
        for k in range(3):
            TR[i][j] += R[i][k] * T[k][j]
hasil = [0, 0, 0]

P = [2, 1, 1]

for i in range(3):
    for j in range(3):
        hasil[i] += TR[i][j] * P[j]

print("Titik setelah transformasi gabungan: ", hasil)



#tugas 1
import math

# Titik awal
x = 3
y = 4

# Sudut (derajat ke radian)
theta = math.radians(45)

# Rumus rotasi
x_baru = x * math.cos(theta) - y * math.sin(theta)
y_baru = x * math.sin(theta) + y * math.cos(theta)

print("Hasil rotasi:")
print("x' =", x_baru)
print("y' =", y_baru)


#tugas 2
# Matriks rotasi 90°
# Matriks Rotasi 90°
R = [
    [0, -1],
    [1, 0]
]

# Matriks Dilatasi skala 2
D = [
    [2, 0],
    [0, 2]
]

# Fungsi perkalian matriks 2x2
def perkalian_matriks(A, B):
    hasil = [
        [0, 0],
        [0, 0]
    ]
    
    for i in range(2):
        for j in range(2):
            hasil[i][j] = A[i][0] * B[0][j] + A[i][1] * B[1][j]
    
    return hasil

# Komposisi (D × R)
hasil = perkalian_matriks(D, R)

# Menampilkan hasil
print("Hasil Komposisi Matriks:")
for baris in hasil:
    print(baris)

#tugas 3
# Luas awal
luas_awal = 120

# Matriks transformasi
A = [
    [3, 0],
    [0, 2]
]

# Determinan matriks
det = A[0][0] * A[1][1]

# Luas baru
luas_baru = det * luas_awal

# Output
print("Determinan:", det)
print("Luas setelah transformasi:", luas_baru, "m^2")
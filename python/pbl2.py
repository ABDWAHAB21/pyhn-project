#Matriks augmented
A = [
    [12.0, 18.0, 24.0, 1560.0],
    [15.0, 21.0, 27.0, 1890.0],
    [14.0, 20.0, 22.0, 1320.0]
]

n = 3

# Proses Eliminasi Gauss
for i in range(n):
    pivot = A[i][i]
    for k in range(n+1):
        A[i][k] = A[i][k]/pivot


    for j in range(n):
        if i != j:
            faktor_atas = A[j][i]
            for k in range(n+1):
                A[j][k] = A[j][k] - (faktor_atas * A[i][k])
# Output hasil
print("Hasil penyelesaian SPL")
print("x =", A[0][3])
print("y =", A[1][3])
print("z =", A[2][3])




#eliminasi kolom pertama



# #Matriks koefisien
a11,a12,a13 = 12,18,24
a21,a22,a23 = 15,21,27
a31,a32,a33 = 14,20,22

# Nilai konstanta
b1,b2,b3 = 1560,1890,1320
# Tebakan awal
x1 = 0
x2 = 0
x3 = 0
# Maksimum iterasi
maks_iterasi = 10
# Toleransi error 10^-5
toleransi = 0.00001
print("Iterasi Gauss-Seidel\n")
for i in range(maks_iterasi):
    x1_lama = x1
    x2_lama = x2
    x3_lama = x3
    # Rumus Gauss-Seidel
    x1 = (b1 - a12*x2 - a13*x3) / a11
    x2 = (b2 - a21*x1 - a23*x3) / a22
    x3 = (b3 - a31*x1 - a32*x2) / a33
    print("Iterasi",i+1)
    print("x1 =",x1)
    print("x2 =",x2)
    print("x3 =",x3)
    print()
    # Hitung error
    error = max(abs(x1-x1_lama),abs(x2-x2_lama),abs(x3-x3_lama))

    if error < toleransi:
        print("Konvergen pada iterasi",i+1)
        break

print("Hasil akhir:")
print("x1 =",x1)
print("x2 =",x2)
print("x3 =",x3)
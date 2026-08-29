#METODE GAUSSJORDAN
# Matriks augmented
A = [
    [12.0, 18.0, 24.0, 1560.0],
    [15.0, 21.0, 27.0, 1890.0],
    [14.0, 20.0, 22.0, 1320.0]
]

n = 3

# Metode Gauss-Jordan
for i in range(n):

    # Membuat elemen diagonal menjadi 1
    pivot = A[i][i]
    for k in range(n+1):
        A[i][k] = A[i][k] / pivot

    # Membuat elemen lain menjadi 0
    for j in range(n):
        if i != j:
            faktor_atas = A[j][i]
            for k in range(n+1):
                A[j][k] = A[j][k] - (faktor_atas * A[i][k])

# Menampilkan hasil
print("Hasil penyelesaian:")
print("x =", A[0][3])
print("y =", A[1][3])
print("z =", A[2][3])


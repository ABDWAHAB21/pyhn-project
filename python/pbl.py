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


#METODE JACOBI


#tebakan awal
x1 = 0.0
x2 = 0.0
x3 = 0.0
toleransi = 0.00001
iterasi = 0
max_iterasi = 10
konvergen = False

print("Hasil iterasi jacobi:")
print(f"{'iterasi':^9}|{'x1':^12}|{'x2':^12}|{'x3':^12}|{'Error':^12}")
print("-:" * 25)
while True:
    iterasi += 1
    #rumus jacobi
    x1_new = (1560-18*x2-24*x3)/12
    x2_new = (1890-15*x1-27*x3)/21
    x3_new = (1320-14*x1-20*x2)/22

    error = max(
        abs(x1_new - x1),
        abs(x2_new - x2),
        abs(x3_new - x3)
    )
    x1 = x1_new
    x2 = x2_new
    x3 = x3_new
    print(f"{'iterasi':^9}|{x1:^12.5f}|{x2:^12.5f}|{x3:^12.5f}|{error:^12.6f}")

    if error < toleransi:
        konvergen = True
        break
    if iterasi >= max_iterasi:
        break

print("-" * 25)

if konvergen:
    print(f"Hasil konvergen pada iterasi ke-{iterasi}")
    print(f"Solusi x1={x1:.2f}, x2={x2:.2f}, x3={x3:.2f}")
else:
    print("hasil tidak konvergen")
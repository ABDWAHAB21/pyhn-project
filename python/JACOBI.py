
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
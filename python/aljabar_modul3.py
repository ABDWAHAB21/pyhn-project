# # PROGRAM 1
# # 1. PENGECEKAN DETERMINAN

# #  DEFINISI MATRIKS A (3X3)
# A = [
#     [1, 2, 3],
#     [0, 1, 4],
#     [5, 6, 0]
# ]

# # FUNGSI MENGHITUNG DETERMINAN 2X2 (HELPER)
# def det2x2(m):
#     return m[0][0] * m[1][1] - m[0][1] * m[1][0]

# # EKSPANSI KOFAKTOR BARIS KE-0
# m00 = [[A[1][1], A[1][2]], [A[2][1], A[2][2]]]
# m01 = [[A[1][0], A[1][2]], [A[2][0], A[2][2]]]
# m02 = [[A[1][0], A[1][1]], [A[2][0], A[2][1]]]

# determinan = (A[0][0] * det2x2(m00)) - (A[0][1] * det2x2(m01)) + (A[0][2] * det2x2(m02))
# print("Determinan Matriks A: ", determinan)

# # PROGRAM 2
# # 2. MINOR

# # 1. DEFINISI MATRIKS A (3X3)
# A = [
#     [1, 2, 3],
#     [0, 1, 4],
#     [5, 6, 0]
# ]

# # 2. MENCARI MINOR M11 (HAPUS BARIS 0, KOLOM 0)
# # SUBMATRIKS YANG TERSISA ADALAH BARIS 1 & 2, KOLOM 1 & 2
# sub = []
# for i in range(1, 3):              # MENGAMBIL BARIS INDEKS 1 DAN 2
#     baris_baru = []
#     for j in range(1, 3):          # MENGAMBIL KOLOM INDEKS 1 DAN 2
#         baris_baru.append(A[i][j])
#     sub.append(baris_baru)

# # 3. MENGHITUNG DETERMINAN SUBMATRIKS (MINOR)
# # RUMUS: (A*D) - (B*C)
# minor_00 = (sub[0][0] * sub[1][1]) - (sub[0][1] * sub[1][0])

# print("Submatriks untuk m11:", sub)
# print("Nilai Minor M11:", minor_00)

# # PROGRAM 3
# # 3. KOFAKTOR

# # 1. MATRIKS A (3X3)
# A = [[1, 2, 3],
#      [0, 1, 4],
#      [5, 6, 0]]

# # 2. MENGHITUNG KOFAKTOR C12 (BARIS 0, KOLOM 1)
# i_target = 0
# j_target = 1

# # LANGKAH A: AMBIL SUBMATRIKS 2X2 (HAPUS BARIS 0, KOLOM 1)
# sub = []
# for i in range(3):
#     if i == i_target: continue # LEWATI BARIS TARGET
#     baris_baru = []
#     for j in range(3):
#         if j == j_target: continue #LEWATI KOLOM TARGET
#         baris_baru.append(A[i][j])
#     sub.append(baris_baru)

# # LANGKAH B: HITUNG DETERMINAN 2X2 DARI SUBMATRIKS
# minor = (sub[0][0] * sub[1][1]) - (sub[0][1] * sub[1][0])

# # LANGKAH C: TANDA KOFAKTOR (-1)^(i+j)
# tanda = (-1) ** (i_target + j_target)
# kofaktor_01 = tanda * minor

# print("Submatriks 2x2:", sub)
# print("Kofaktor C12 (Indeks [0][1]):", kofaktor_01)



# # PRGRAM 4
# # 4. ADJOIN
# # 1. MATRIKS KOFAKTOR 3X3 (HASIL PERHITUNGAN SEBELEUMNYA)
# # MISAL KOFAKTOR DARI MATRIKS A PADA MATERI SEBELUMNYA
# kofaktor = [
#     [-24, 20, -5],
#     [18, -15, 4],
#     [5, -4, 1]
# ]

# # 2. SIAPKAN WADAH KOSONG 3X3 UNTUK ADJOIN
# # MATRIKS DISI NOL TERLEBIH DAHULU [CITE: 148, 170]
# adjoin = [
#     [0, 0, 0],
#     [0, 0, 0],
#     [0, 0, 0]
# ]

# # 3. PROSES TRANSPOSE (BARIS MENJADI KOLOM)
# for i in range(3):                  # ITERASI BARIS ASLI [CITE: 173]
#     for j in range(3):              # ITERASI KOLOM ASLI [CITE: 175]
#         # TUKAR INDEKS: BARIS KOFAKTOR MENJADI KOLOM ADJOIN [CITE: 177]
#         adjoin[j][i] = kofaktor[i][j]

# # 4. CETAK HASIL [CITE: 129, 160]
# print("Matriks kofaktor:")
# for baris in kofaktor:
#     print(baris)

# print("\nMatriks Adjoin (Hasil Transpose):")
# for baris in adjoin:
#     print(baris)

# # PROGRAM 5
# # -KOFAKTOR ADJOIN
# # 1. HASIL PERHITUNGAN KOFAKTOR
# # C11, C12, C13...C33
# kofaktor = [
#     [1, -2, 3],   # BARIS KE 0
#     [-0, 1, -4],  # BARIS KE 1
#     [5, -6, 0],   # BARIS KE 2
# ]

# print("Matriks Kofaktor (C):")
# for b in kofaktor:
#     print(b)

# # 2. INISIALISASI WADAH KOSONG UNTUK ADJOIN
# adjoin = [
#     [0, 0, 0],
#     [0, 0, 0],
#     [0, 0, 0]
# ]

# # 3.  LOGIKA TRANSPOSE: TUKAR BARIS MENJADI KOLOM
# for i in range(3):       ## ITERASI BARIS
#     for j in range(3):   ## ITERASI KOLOM
#         #INDEKS BARIS KOFAKTOR (i) MENJADI INDEKS KOLOM ADJOIN (j)
#         adjoin[j][i] = kofaktor[i][j]

# # 4. CETKA HASIL AKHIR
# print("\nMatriks Adjoin (adj A):")
# for b in adjoin:
#     print(b)




# # PROGRAM 6
# # 5. INVERS
# # 1. INPUT DATA
# det_A = 1 # HASIL PERHITUNGAN DETERMINAN
# adj_A = [
#     [1, 2, 3],
#     [0, 1, 4],
#     [5, 6, 0]
# ]

# # 2. PENGECEKAN KONDISI MATRIKS (NON_SINGULAR)
# if det_A != 0:
#     # SIAPKAN WADAH KOSONG 3X3 UNTUK INVERS
#     invers = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

#     # 3. PROSES INVERSI: (1/DET) * ELEMEN_ADJOIN
#     for i in range(3):
#         for j in range(3):
#             #PERKALIAN SKALAR
#             invers[i][j] = (1 / det_A) * adj_A[i][j]

#     # 4. CETAK HASIL PEMBULATAN 2 DESIMAL
#     print("Matriks Invers A:")
#     for baris in invers:
#         # MENGGUNAKAN FORMAT AGAR TAMPILAN RAPI
#         print([round(elemen, 2) for elemen in baris])
# else:
#     print("Matriks Singular: Tidak memiliki invers karena Determinan = 0")




# # # PROGRAM 7
# # # 6. GABUNGAN DARI PROSES 1 SAMPAI INVERS
# # 1. INPUT MATRIKS
# A = [[1, 2, 3],
#      [0, 1, 4],
#      [5, 6, 0]]

# #--- PROSES DETERMINAN (METODE EKSPANSI KOFAKTOR BARIS 1)---
# def det2x2(m):
#     return m[0][0] * m[1][1] - m[0][1] * m[1][0]

# m00 = [[A[1][1], A[1][2]], [A[2][1], A[2][2]]]
# m01 = [[A[1][0], A[1][2]], [A[2][0], A[2][2]]]
# m02 = [[A[1][0], A[1][1]], [A[2][0], A[2][1]]]


# det_A = (A[0][0] * det2x2(m00)) - (A[0][1] * det2x2(m01)) + (A[0][2] * det2x2(m02))
# print("Determinan Matriks A: ", det_A)

# #--- PROSES MINOR DAN KOFAKTOR ---
# kofaktor = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]

# for r in range(3):
#     for c in range(3):
#         # MEMBUAT SUBMTRIKS 2X2 (MINOR)
#         sub = []
#         for i in range(3):
#             if i == r: continue
#             baris_baru = []
#             for j in range(3):
#                 if j == c: continue
#                 baris_baru.append(A[i][j])
#             sub.append(baris_baru)

#         # HITUNG NILAI KOFAKTOR 
#         minor_val = det2x2(sub)
#         kofaktor[r][c] = ((-1) ** (r+c)) * minor_val

# print("\n2. Matriks Kofaktor:")
# for b in kofaktor:
#     print(b)

# #--- PROSES ADJOIN (TRANSPOSE KOFAKTOR) ---
# adjoin = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
# for i in range(3):
#     for j in range(3):
#         adjoin[j][i] = kofaktor[i][j]

# print("\n3. Matriks Adjoin:")
# for b in adjoin: print(b)

# # --- PROSES INVERS ---
# if det_A != 0:
#     invers = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
#     for i in range(3):
#         for j in range(3):
#             invers[i][j] = round(adjoin[i][j] / det_A, 2)

#     print("\n4. matriks Invers:")
#     for b in invers: print(b)
# else:
#     print("\nMatriks Singular (Tidak ada invers)")


# input matriks
A = [
    [10, 2, -3],
    [-1, 5, 4],
    [5, -8, 1]
]

# proses pengecekan determinan
def det2x2(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]

m00 = [[A[1][1], A[1][2]], [A[2][1], A[2][2]]]
m01 = [[A[1][0], A[1][2]], [A[2][0], A[2][2]]]
m02 = [[A[1][0], A[1][1]], [A[2][0], A[2][1]]]


det_A = (A[0][0] * det2x2(m00)) - (A[0][1] * det2x2(m01)) + (A[0][2] * det2x2(m02))
print("Determinan Matriks A: ", det_A)

#--- PROSES MINOR DAN KOFAKTOR ---
kofaktor = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for r in range(3):
    for c in range(3):
        # MEMBUAT SUBMTRIKS 2X2 (MINOR)
        sub = []
        for i in range(3):
            if i == r: continue
            baris_baru = []
            for j in range(3):
                if j == c: continue
                baris_baru.append(A[i][j])
            sub.append(baris_baru)
        # HITUNG NILAI KOFAKTOR 
        minor_val = det2x2(sub)
        kofaktor[r][c] = ((-1) ** (r+c)) * minor_val
print("\n2. Matriks Kofaktor:")
for b in kofaktor:
    print(b)

#--- PROSES ADJOIN (TRANSPOSE KOFAKTOR) ---
adjoin = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for i in range(3):
    for j in range(3):
        adjoin[j][i] = kofaktor[i][j]

print("\n3. Matriks Adjoin:")
for b in adjoin:
    print(b)

# --- PROSES INVERS ---
if det_A != 0:
    invers = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    for i in range(3):
        for j in range(3):
            invers[i][j] = round(adjoin[i][j] / det_A, 2)

    print("\n4. matriks Invers:")
    for b in invers:
        print(b)
else:
    print("\nMatriks Singular (Tidak ada invers) karena determinannya adalah 0")

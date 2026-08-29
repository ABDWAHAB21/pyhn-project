# produk_scincare = {
#     "produk1": {
#         "nama" : "acne cleanser",
#         "kandungan": "Salicylic Acid(mencerahkan)  |  Niacinamide(melembutkan)  |  Glycerin(hangatkan)", 
#         "unsur kimia": {
#             "Salicylic Acid": "hcl,h dan oksigen",
#             "Niacinamide": "acl",
#             "Glycerin": "h, dan oksigen"
#         }
#     },
#     "produk2": {
#         "nama" : "brightening serum",
#         "kandungan": "Vitamin C(mencerahkan)  |  Alpha Arbutin(melembutkan)  |  Hyaluronic Acid(hangatkan)", 
#         "unsur kimia": {
#             "Salicylic Acid": "hcl,h dan oksigen",
#             "Niacinamide": "acl",
#             "Glycerin": "h, dan oksigen"
#         }
#     }
# }

# def cek1():
#     data1 = produk_scincare["produk1"]

#     print("Nama:", data1["nama"])
#     print("kandungan:", data1["kandungan"])

#     print("unsur kimia:")
#     for matkul, nilai in data1["unsur kimia"].items():
#         print(matkul, ":", nilai)
# def cek2():
#     data2 = produk_scincare["produk2"]

#     print("Nama:", data2["nama"])
#     print("kandungan:", data2["kandungan"])

#     print("unsur kimia:")
#     for matkul, nilai in data2["unsur kimia"].items():
#         print(matkul, ":", nilai)


# user = input("Masukkan nama produk (ketik 'exit' untuk keluar): ").lower()
# if user == "produk1" and "acne cleanser":
#     print("-" *28)
#     cek1()
# elif user == "produk2" and "brightening serum":
#     print("-" *28)
#     cek2()

produk_scincare = {
    "produk1": {
        "nama": "acne cleanser",
        "kandungan": "Salicylic Acid(mencerahkan) | Niacinamide(melembutkan) | Glycerin(hangatkan)",
        "unsur kimia": {
            "Salicylic Acid": "hcl,h dan oksigen",
            "Niacinamide": "acl",
            "Glycerin": "h dan oksigen"
        }
    },

    "produk2": {
        "nama": "brightening serum",
        "kandungan": "Vitamin C(mencerahkan) | Alpha Arbutin(melembutkan) | Hyaluronic Acid(hangatkan)",
        "unsur kimia": {
            "Vitamin C": "C dan O",
            "Alpha Arbutin": "C, H, O",
            "Hyaluronic Acid": "C, H, O"
        }
    },

    "produk3": {
        "nama": "hydrating toner",
        "kandungan": "Hyaluronic Acid | Aloe Vera | Glycerin",
        "unsur kimia": {
            "Hyaluronic Acid": "C,H,O",
            "Aloe Vera": "C,H,O",
            "Glycerin": "C,H,O"
        }
    },

    "produk4": {
        "nama": "vitamin c serum",
        "kandungan": "Vitamin C | Ferulic Acid | Glycerin",
        "unsur kimia": {
            "Vitamin C": "C,H,O",
            "Ferulic Acid": "C,H,O",
            "Glycerin": "C,H,O"
        }
    },

    "produk5": {
        "nama": "niacinamide serum",
        "kandungan": "Niacinamide | Zinc | Glycerin",
        "unsur kimia": {
            "Niacinamide": "C,H,N,O",
            "Zinc": "Zn",
            "Glycerin": "C,H,O"
        }
    },

    "produk6": {
        "nama": "retinol serum",
        "kandungan": "Retinol | Peptide | Squalane",
        "unsur kimia": {
            "Retinol": "C,H,O",
            "Peptide": "C,H,N,O",
            "Squalane": "C,H"
        }
    },

    "produk7": {
        "nama": "moisturizer cream",
        "kandungan": "Ceramide | Shea Butter | Glycerin",
        "unsur kimia": {
            "Ceramide": "C,H,O,N",
            "Shea Butter": "C,H,O",
            "Glycerin": "C,H,O"
        }
    },

    "produk8": {
        "nama": "sunscreen spf50",
        "kandungan": "Zinc Oxide | Titanium Dioxide | Aloe Vera",
        "unsur kimia": {
            "Zinc Oxide": "Zn,O",
            "Titanium Dioxide": "Ti,O",
            "Aloe Vera": "C,H,O"
        }
    },

    "produk9": {
        "nama": "facial wash",
        "kandungan": "Salicylic Acid | Tea Tree Oil | Glycerin",
        "unsur kimia": {
            "Salicylic Acid": "C,H,O",
            "Tea Tree Oil": "C,H,O",
            "Glycerin": "C,H,O"
        }
    },

    "produk10": {
        "nama": "sleeping mask",
        "kandungan": "Hyaluronic Acid | Niacinamide | Aloe Vera",
        "unsur kimia": {
            "Hyaluronic Acid": "C,H,O",
            "Niacinamide": "C,H,N,O",
            "Aloe Vera": "C,H,O"
        }
    }
}

user = input("Masukkan nama produk (ketik 'exit' untuk keluar): ").lower()

if user == "exit":
    print("Program selesai")

elif user in produk_scincare:
    print("-" * 28)

    data = produk_scincare[user]

    print("Nama:", data["nama"])
    print("kandungan:", data["kandungan"])

    print("unsur kimia:")
    for zat, unsur in data["unsur kimia"].items():
        print(zat, ":", unsur)

else:
    print("Produk tidak ditemukan")
# def cek1():
#     data1 = produk_scincare["produk1"]

#     print("Nama:", data1["nama"])
#     print("Kandungan:", data1["kandungan"])

#     print("Unsur kimia:")
#     for zat, unsur in data1["unsur kimia"].items():
#         print(zat, ":", unsur)


# def cek2():
#     data2 = produk_scincare["produk2"]

#     print("Nama:", data2["nama"])
#     print("Kandungan:", data2["kandungan"])

#     print("Unsur kimia:")
#     for zat, unsur in data2["unsur kimia"].items():
#         print(zat, ":", unsur)


# user = input("Masukkan nama produk (ketik 'exit' untuk keluar): ").lower()

# if user == "produk1" or user == "acne cleanser":
#     print("-" * 28)
#     cek1()

# elif user == "produk2" or user == "brightening serum":
#     print("-" * 28)
#     cek2()

# elif user == "exit":
#     print("Program selesai")

# else:
#     print("Produk tidak ditemukan")

# =========================
# DATABASE PRODUK (Dictionary Murni)
# =========================

produk_scincare = {
    "acne cleanser": {
        "kategori": "Cleanser",
        "unsur_kimia": ["Salicylic Acid(mencerahkan)", "Niacinamide", "Glycerin"]
    },
    "brightening serum": {
        "kategori": "Serum",
        "unsur_kimia": ["Vitamin C", "Alpha Arbutin", "Hyaluronic Acid"]
    },
    "hydrating toner": {
        "kategori": "Toner",
        "unsur_kimia": ["Hyaluronic Acid", "Panthenol", "Allantoin"]
    },
    "anti aging cream": {
        "kategori": "Moisturizer",
        "unsur_kimia": ["Retinol", "Peptide", "Ceramide"]
    },
    "sunscreen protect+": {
        "kategori": "Sunscreen",
        "unsur_kimia": ["Zinc Oxide", "Titanium Dioxide", "Octinoxate"]
    },
    "glow essence": {
        "kategori": "Essence",
        "unsur_kimia": ["Niacinamide", "Galactomyces", "Beta Glucan"]
    },
    "gentle face wash": {
        "kategori": "Cleanser",
        "unsur_kimia": ["Cocamidopropyl Betaine", "Aloe Vera", "Glycerin"]
    },
    "night repair serum": {
        "kategori": "Serum",
        "unsur_kimia": ["Retinol", "Squalane", "Peptide"]
    },
    "acne spot gel": {
        "kategori": "Treatment",
        "unsur_kimia": ["Benzoyl Peroxide", "Salicylic Acid", "Tea Tree Oil"]
    },
    "moisture boost cream": {
        "kategori": "Moisturizer",
        "unsur_kimia": ["Ceramide", "Hyaluronic Acid", "Shea Butter"]
    },
    "bright eye cream": {
        "kategori": "Eye Cream",
        "unsur_kimia": ["Caffeine", "Niacinamide", "Vitamin E"]
    },
    "exfoliating toner": {
        "kategori": "Toner",
        "unsur_kimia": ["Glycolic Acid", "Lactic Acid", "Salicylic Acid"]
    },
    "calming gel": {
        "kategori": "Moisturizer",
        "unsur_kimia": ["Centella Asiatica", "Panthenol", "Madecassoside"]
    },
    "vitamin c booster": {
        "kategori": "Serum",
        "unsur_kimia": ["Ascorbic Acid", "Ferulic Acid", "Vitamin E"]
    },
    "daily uv shield": {
        "kategori": "Sunscreen",
        "unsur_kimia": ["Avobenzone", "Octocrylene", "Homosalate"]
    },
    "hydra mask": {
        "kategori": "Mask",
        "unsur_kimia": ["Hyaluronic Acid", "Aloe Vera", "Collagen"]
    },
    "clay detox mask": {
        "kategori": "Mask",
        "unsur_kimia": ["Kaolin", "Bentonite", "Charcoal"]
    },
    "repair ampoule": {
        "kategori": "Ampoule",
        "unsur_kimia": ["Snail Mucin", "Peptide", "Ceramide"]
    },
    "lip treatment balm": {
        "kategori": "Lip Care",
        "unsur_kimia": ["Beeswax", "Vitamin E", "Shea Butter"]
        
    },
    "micellar water fresh": {
        "kategori": "Cleanser",
        "unsur_kimia": ["Micelle", "Glycerin", "Cucumber Extract"]
    
    }

}


# PROGRAM INTERAKTIF


while True:
    
    print("\n===== DATABASE SKINCARE =====")
    nama = input("Masukkan nama produk (ketik 'exit' untuk keluar): ").lower()

    if nama == "exit":
        print("Program selesai.")
        break
    


    if nama in produk_scincare:
        print("\n=== DETAIL PRODUK ===")
        print("Nama Produk :", nama.title())
        print("Kategori    :", produk_scincare[nama]["kategori"])
        print("Unsur Kimia :")
        for unsur in produk_scincare[nama]["unsur_kimia"]:
            print("-", unsur)
    
    else:
        print("Produk tidak ditemukan.")

def senyawa1():
    for id_mhs, data in produk_scincare.items():
        print("ID:", id_mhs)
        print("Nama:", data["nama"])
        print("Umur:", data["umur"])
        print("Jurusan:", data["jurusan"])
    
    print("Nilai:")
    for matkul, nilai in data["nilai"].items():
        print(matkul, ":", nilai)
        
    print()
       
    if nama in produk_scincare:

        print("mau cek unsur senyawanya?")
        cek = input("Mau cek penyusun senyawanya? (ketik 'exit' untuk keluar): ").lower()
        if cek == "ya":
            senyawa1()

import math

# === fungsi hitung ===
def Persegi():
    s =float(input("Masukkan sisi: "))
    luas = s * s 
    keliling = 4 * s 
    print("luas persegi     :", luas)
    print("keliling persegi :", keliling)
    
def Persegi_Panjang():
    p = float(input("Masukkan panjang: "))
    l = float(input("Masukkan lebar    :"))
    luas = p * l
    keliling = 2 * (p + l)
    print("luas persegi panjang     :", luas)
    print("keliling persegi panjang :", keliling)
    
def Segitiga():
    a = float(input("Masukkan alas  :"))
    t = float(input("Masukkan tinggi: "))
    s1 = float(input("Masukkan sisi 1: "))
    s2 = float(input("Masukkan sisi 2: "))
    s3 = float(input("Masukkan sisi 3: "))
    luas = 0.5 * a * t
    keliling = s1 + s2 +s3
    print("Luas Segitiga      :", luas)
    print("Keliling Segitiga  :", keliling)
    
def Lingkaran():
    r = float(input("Masukkan jari-jari: "))
    luas = math.pi * r * r
    print("Luas Lingkaran     :", luas)
    print("Keliling Lingkaran :", keliling)
    
# ===== Program Utama =====
print("=== Aplikasi Bangun Datar ===")
nama = raw_input("Masukkan nama kamu: ")
print("Halo,", nama)

bangun = ["Persegi", "Persegi Panjang", "Segitiga", "Lingkaran"]

while True:
    print("\nDaftar Bangun Datar:")
    for i in range(len(bangun)):
        print(i + 1, ".", bangun[i])
        
    pilih = input("Pilih bangun datar (1-4): ")
    
    if pilih == 1:
        Persegi()
    elif pilih == 2:
        Persegi_Panjang()
    elif pilih == 3:
        Segitiga()
    elif pilih == 4:
        Lingkaran()
    else:
        print("Pilihan tidak ada!")
        
    ulang = raw_input("\nHitung lagi? (ya/tidak): ")
    if ulang.lower() != "ya":
        print("Terima kasih telah menggunakan aplikasi ini.")
        break
    
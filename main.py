from roman import Roman
from ders_kitabi import DersKitabi

def main():
    # Nesneleri (Objects) oluşturuyoruz
    kitap1 = Roman("Suç ve Ceza", "Dostoyevski", 687, "Psikolojik Roman")
    kitap2 = DersKitabi("Python Öğreniyorum", "Ahmet Yılmaz", 250, "Programlama")

    print("\n" + "="*35)
    print(" 1. KİTAP BİLGİLERİ")
    print("="*35)
    kitap1.bilgi_goster()

    print("\n" + "="*35)
    print(" 2. KİTAP BİLGİLERİ")
    print("="*35)
    kitap2.bilgi_goster()
    print("\n")

if __name__ == "__main__":
    main()
class Kitap:
    """
    Kütüphanedeki temel kitap nesnesini temsil eden ana (Base) sınıf.
    Diğer kitap türleri (Roman, Ders Kitabı) bu sınıftan miras alacaktır.
    """
    def __init__(self, ad: str, yazar: str, sayfa_sayisi: int):
        self.ad = ad
        self.yazar = yazar
        self.sayfa_sayisi = sayfa_sayisi

    def bilgi_goster(self):
        """Kitabın temel bilgilerini ekrana yazdırır."""
        print(f" Kitap Adı    : {self.ad}")
        print(f" Yazar        : {self.yazar}")
        print(f" Sayfa Sayısı : {self.sayfa_sayisi}")
from kitap import Kitap

class DersKitabi(Kitap):
    """
    Kitap sınıfından miras alan Ders Kitabı sınıfı.
    Ekstra olarak 'ders_adi' özelliğine sahiptir.
    """
    def __init__(self, ad: str, yazar: str, sayfa_sayisi: int, ders_adi: str):
        # super() ile üst sınıfın (Kitap) özelliklerini devralıyoruz
        super().__init__(ad, yazar, sayfa_sayisi)
        self.ders_adi = ders_adi

    def bilgi_goster(self):
        """Üst sınıfın metodunu ezer (override) ve ders adını ekler."""
        super().bilgi_goster()
        print(f"  Ders Adı     : {self.ders_adi}")
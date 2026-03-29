from kitap import Kitap

class Roman(Kitap):
    """
    Kitap sınıfından miras alan Roman sınıfı.
    Ekstra olarak 'tur' (tür) özelliğine sahiptir.
    """
    def __init__(self, ad: str, yazar: str, sayfa_sayisi: int, tur: str):
        # super() ile üst sınıfın (Kitap) özelliklerini devralıyoruz
        super().__init__(ad, yazar, sayfa_sayisi)
        self.tur = tur

    def bilgi_goster(self):
        """Üst sınıfın metodunu ezer (override) ve tür bilgisini ekler."""
        super().bilgi_goster()
        print(f"  Tür          : {self.tur}")
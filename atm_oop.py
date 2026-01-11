0class Musteri:
    def __init__(self, kart_no, sifre, bakiye):
        self.kart_no = kart_no
        self.sifre = sifre
        self.bakiye = bakiye
        self.gunluk_limit = 3000
        self.cekilen = 0
        self.blokeli = False
        self.gecmis = []

    def para_yatir(self, miktar):
        self.bakiye += miktar
        self.gecmis.append(f"{miktar} TL yatirildi")

    def para_cek(self, miktar):
        if miktar > self.bakiye:
            print("Yetersiz bakiye")
            return
        if self.cekilen + miktar > self.gunluk_limit:
            print("Gunluk limit asildi")
            return
        self.bakiye -= miktar
        self.cekilen += miktar
        self.gecmis.append(f"{miktar} TL cekildi")


class ATM:
    def __init__(self):
        self.musteriler = {}

    def musteri_ekle(self, musteri):
        self.musteriler[musteri.kart_no] = musteri

    def giris(self):
        hak = 3
        while hak > 0:
            kart = input("Kart no: ")
            sifre = input("Sifre: ")

            if kart in self.musteriler:
                m = self.musteriler[kart]
                if not m.blokeli and m.sifre == sifre:
                    return m
                else:
                    hak -= 1
            else:
                print("Kart bulunamadi")

        m.blokeli = True
        print("Kart bloke edildi")
        return None

    def menu(self, musteri):
        while True:
            print("""
1 - Bakiye
2 - Para Yatir
3 - Para Cek
4 - Islem Gecmisi
5 - Cikis
""")
            sec = input("Secim: ")

            if sec == "1":
                print("Bakiye:", musteri.bakiye)
            elif sec == "2":
                musteri.para_yatir(int(input("Miktar: ")))
            elif sec == "3":
                musteri.para_cek(int(input("Miktar: ")))
            elif sec == "4":
                for i in musteri.gecmis:
                    print("-", i)
            elif sec == "5":
                break


atm = ATM()
atm.musteri_ekle(Musteri("1234", "0000", 5000))
atm.musteri_ekle(Musteri("5678", "1111", 3000))

musteri = atm.giris()
if musteri:
    atm.menu(musteri)

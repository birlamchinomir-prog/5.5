"""
3-DARS: OBYEKTGA YO'NALTIRILGAN PROGRAMMALASHTIRISH (OOP) - ASOSLAR
Mavzu: Class, obyekt, metodlar, __init__, self, inkapsulyatsiya

Vazifa: Bank hisobi tizimi. Har bir mijoz - BankHisobi klassidan
yaratilgan obyekt. Pul kiritish, yechish, o'tkazish va tarix.
"""

from datetime import datetime


class BankHisobi:
    """Bitta bank hisobini ifodalovchi klass"""

    # Klass darajasidagi o'zgaruvchi - barcha obyektlar uchun umumiy
    banklar_soni = 0

    def __init__(self, egasi, boshlangich_balans=0):
        self.egasi = egasi
        self._balans = boshlangich_balans   # "_" bilan - himoyalangan atribut
        self.hisob_raqami = f"UZ{1000 + BankHisobi.banklar_soni}"
        self.tarix = []
        BankHisobi.banklar_soni += 1
        self._yozuv_qoshish(f"Hisob ochildi. Boshlang'ich balans: {boshlangich_balans:,.0f} so'm")

    def _yozuv_qoshish(self, matn):
        """Ichki metod - tarixga vaqt bilan yozuv qo'shadi (private-ga o'xshash)"""
        vaqt = datetime.now().strftime("%H:%M:%S")
        self.tarix.append(f"[{vaqt}] {matn}")

    def balansni_korish(self):
        """Joriy balansni qaytaradi"""
        return self._balans

    def pul_qoshish(self, summa):
        """Hisobga pul kiritish"""
        if summa <= 0:
            print("❌ Summa musbat bo'lishi kerak.")
            return False
        self._balans += summa
        self._yozuv_qoshish(f"+{summa:,.0f} so'm kiritildi")
        print(f"✅ {summa:,.0f} so'm hisobga qo'shildi. Yangi balans: {self._balans:,.0f} so'm")
        return True

    def pul_yechish(self, summa):
        """Hisobdan pul yechish"""
        if summa <= 0:
            print("❌ Summa musbat bo'lishi kerak.")
            return False
        if summa > self._balans:
            print(f"❌ Balansda yetarli mablag' yo'q! Joriy balans: {self._balans:,.0f} so'm")
            return False
        self._balans -= summa
        self._yozuv_qoshish(f"-{summa:,.0f} so'm yechildi")
        print(f"✅ {summa:,.0f} so'm yechildi. Yangi balans: {self._balans:,.0f} so'm")
        return True

    def otkazma(self, boshqa_hisob, summa):
        """Boshqa hisobga pul o'tkazadi"""
        if not isinstance(boshqa_hisob, BankHisobi):
            print("❌ Noto'g'ri hisob obyekti.")
            return False
        if self.pul_yechish(summa):
            boshqa_hisob.pul_qoshish(summa)
            self._yozuv_qoshish(f"{boshqa_hisob.egasi} ga {summa:,.0f} so'm o'tkazildi")
            boshqa_hisob._yozuv_qoshish(f"{self.egasi} dan {summa:,.0f} so'm qabul qilindi")
            print(f"💸 O'tkazma muvaffaqiyatli: {self.egasi} -> {boshqa_hisob.egasi}")
            return True
        return False

    def tarixni_korsatish(self):
        """Hisob bo'yicha barcha amallar tarixini chiqaradi"""
        print(f"\n----- {self.egasi} ({self.hisob_raqami}) tarixi -----")
        for yozuv in self.tarix:
            print(yozuv)
        print("---------------------------------------------")

    def __str__(self):
        """Obyektni print qilganda chiroyli ko'rinish uchun"""
        return f"{self.egasi} | {self.hisob_raqami} | Balans: {self._balans:,.0f} so'm"


class VIPHisob(BankHisobi):
    """BankHisobi'dan meros oluvchi maxsus hisob turi (bonus mavzu: inheritance)"""

    def __init__(self, egasi, boshlangich_balans=0, kredit_limiti=1_000_000):
        super().__init__(egasi, boshlangich_balans)
        self.kredit_limiti = kredit_limiti

    def pul_yechish(self, summa):
        """VIP mijozlar kredit limitidan ham foydalana oladi"""
        if summa <= 0:
            print("❌ Summa musbat bo'lishi kerak.")
            return False
        if summa > self._balans + self.kredit_limiti:
            print("❌ Kredit limitidan ham oshib ketdi!")
            return False
        self._balans -= summa
        self._yozuv_qoshish(f"[VIP] -{summa:,.0f} so'm yechildi")
        print(f"✅ VIP: {summa:,.0f} so'm yechildi. Balans: {self._balans:,.0f} so'm")
        return True


def hisobni_topish(hisoblar, hisob_raqami):
    for h in hisoblar:
        if h.hisob_raqami == hisob_raqami:
            return h
    return None


def sonlarni_kiritish(xabar):
    while True:
        try:
            return float(input(xabar))
        except ValueError:
            print("❌ Iltimos, faqat son kiriting.")


def menyuni_korsatish():
    print("\n========== BANK TIZIMI ==========")
    print("1. Yangi hisob ochish")
    print("2. VIP hisob ochish")
    print("3. Pul kiritish")
    print("4. Pul yechish")
    print("5. Pul o'tkazish")
    print("6. Barcha hisoblarni ko'rish")
    print("7. Hisob tarixini ko'rish")
    print("0. Chiqish")
    print("===================================")


def asosiy():
    hisoblar = []

    # Namuna hisoblar
    hisoblar.append(BankHisobi("Aziz Karimov", 500_000))
    hisoblar.append(VIPHisob("Dilnoza Yusupova", 2_000_000, kredit_limiti=1_500_000))

    while True:
        menyuni_korsatish()
        tanlov = input("Tanlang (0-7): ").strip()

        if tanlov == "0":
            print(f"\nJami ochilgan hisoblar: {BankHisobi.banklar_soni}. Xayr!")
            break

        elif tanlov == "1":
            ism = input("Mijoz ismini kiriting: ").strip()
            balans = sonlarni_kiritish("Boshlang'ich balans: ")
            yangi = BankHisobi(ism, balans)
            hisoblar.append(yangi)
            print(f"✅ Hisob ochildi: {yangi}")

        elif tanlov == "2":
            ism = input("Mijoz ismini kiriting: ").strip()
            balans = sonlarni_kiritish("Boshlang'ich balans: ")
            limit = sonlarni_kiritish("Kredit limiti: ")
            yangi = VIPHisob(ism, balans, limit)
            hisoblar.append(yangi)
            print(f"✅ VIP hisob ochildi: {yangi}")

        elif tanlov == "3":
            raqam = input("Hisob raqamini kiriting: ").strip()
            hisob = hisobni_topish(hisoblar, raqam)
            if hisob:
                summa = sonlarni_kiritish("Summani kiriting: ")
                hisob.pul_qoshish(summa)
            else:
                print("❌ Hisob topilmadi.")

        elif tanlov == "4":
            raqam = input("Hisob raqamini kiriting: ").strip()
            hisob = hisobni_topish(hisoblar, raqam)
            if hisob:
                summa = sonlarni_kiritish("Summani kiriting: ")
                hisob.pul_yechish(summa)
            else:
                print("❌ Hisob topilmadi.")

        elif tanlov == "5":
            manba = input("Qaysi hisobdan (raqami): ").strip()
            qabul = input("Qaysi hisobga (raqami): ").strip()
            manba_hisob = hisobni_topish(hisoblar, manba)
            qabul_hisob = hisobni_topish(hisoblar, qabul)
            if manba_hisob and qabul_hisob:
                summa = sonlarni_kiritish("O'tkaziladigan summa: ")
                manba_hisob.otkazma(qabul_hisob, summa)
            else:
                print("❌ Hisoblardan biri topilmadi.")

        elif tanlov == "6":
            print("\n===== BARCHA HISOBLAR =====")
            for h in hisoblar:
                print(h)
            print("============================")

        elif tanlov == "7":
            raqam = input("Hisob raqamini kiriting: ").strip()
            hisob = hisobni_topish(hisoblar, raqam)
            if hisob:
                hisob.tarixni_korsatish()
            else:
                print("❌ Hisob topilmadi.")

        else:
            print("❌ Noto'g'ri tanlov!")


if __name__ == "__main__":
    asosiy()
import tkinter as tk
from tkinter import messagebox, ttk
import json
from pathlib import Path
from datetime import datetime

DATA_FILE = Path("sinav_verileri.json")


class SinavHazirlikApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Akıllı Vize-Final Hazırlık Sistemi v2")
        self.root.geometry("1080x700")
        self.root.resizable(False, False)

        self.kullanici_adi = "admin"
        self.sifre = "1234"

        self.veri = {
            "ogrenci": "",
            "dersler": []
        }

        self.login_ekrani()

    def temizle(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def login_ekrani(self):
        self.temizle()

        ana = tk.Frame(self.root, bg="#101820")
        ana.pack(fill="both", expand=True)

        baslik = tk.Label(
            ana,
            text="AKILLI SINAV HAZIRLIK ASİSTANI v2",
            font=("Arial", 26, "bold"),
            fg="white",
            bg="#101820"
        )
        baslik.pack(pady=45)

        alt = tk.Label(
            ana,
            text="Kişisel çalışma planı • Risk analizi • AI benzeri karar destek sistemi",
            font=("Arial", 12),
            fg="#cccccc",
            bg="#101820"
        )
        alt.pack(pady=5)

        kart = tk.Frame(ana, bg="#1e2a35", padx=35, pady=30)
        kart.pack(pady=20)

        tk.Label(kart, text="Kullanıcı Adı", font=("Arial", 12), fg="white", bg="#1e2a35").pack(anchor="w")
        self.kullanici_entry = tk.Entry(kart, font=("Arial", 13), width=30)
        self.kullanici_entry.pack(pady=8)
        self.kullanici_entry.insert(0, "admin")

        tk.Label(kart, text="Şifre", font=("Arial", 12), fg="white", bg="#1e2a35").pack(anchor="w")
        self.sifre_entry = tk.Entry(kart, font=("Arial", 13), width=30, show="*")
        self.sifre_entry.pack(pady=8)
        self.sifre_entry.insert(0, "1234")

        tk.Button(
            kart,
            text="Sisteme Giriş Yap",
            font=("Arial", 12, "bold"),
            width=25,
            command=self.giris_kontrol
        ).pack(pady=18)

        tk.Label(
            ana,
            text="Demo giriş: admin / 1234",
            font=("Arial", 10),
            fg="#cccccc",
            bg="#101820"
        ).pack(pady=12)

    def giris_kontrol(self):
        kullanici = self.kullanici_entry.get()
        sifre = self.sifre_entry.get()

        if kullanici == self.kullanici_adi and sifre == self.sifre:
            self.ana_panel()
        else:
            messagebox.showerror("Hatalı Giriş", "Kullanıcı adı veya şifre hatalı!")

    def ana_panel(self):
        self.temizle()

        ust = tk.Frame(self.root, bg="#101820", height=70)
        ust.pack(fill="x")

        tk.Label(
            ust,
            text="Akıllı Vize-Final Hazırlık Yönetim Sistemi v2",
            font=("Arial", 19, "bold"),
            fg="white",
            bg="#101820"
        ).pack(side="left", padx=20, pady=18)

        tk.Button(ust, text="Çıkış", command=self.login_ekrani).pack(side="right", padx=20)

        govde = tk.Frame(self.root)
        govde.pack(fill="both", expand=True)

        sol = tk.Frame(govde, width=300, bg="#eeeeee", padx=15, pady=12)
        sol.pack(side="left", fill="y")

        orta = tk.Frame(govde, padx=12, pady=12, width=330)
        orta.pack(side="left", fill="y")

        sag = tk.Frame(govde, padx=12, pady=12)
        sag.pack(side="right", fill="both", expand=True)

        # SOL PANEL
        tk.Label(sol, text="Öğrenci Bilgisi", font=("Arial", 12, "bold"), bg="#eeeeee").pack(anchor="w")
        self.ogrenci_entry = tk.Entry(sol, width=34)
        self.ogrenci_entry.pack(pady=4)
        self.ogrenci_entry.insert(0, self.veri.get("ogrenci", ""))

        tk.Button(sol, text="Öğrenci Kaydet", width=28, command=self.ogrenci_kaydet).pack(pady=4)

        ttk.Separator(sol).pack(fill="x", pady=8)

        tk.Label(sol, text="Ders Ekle", font=("Arial", 12, "bold"), bg="#eeeeee").pack(anchor="w")
        self.ders_entry = tk.Entry(sol, width=34)
        self.ders_entry.pack(pady=4)
        self.ders_entry.insert(0, "Bilgisayar Programlama")

        self.gun_entry = tk.Entry(sol, width=34)
        self.gun_entry.pack(pady=4)
        self.gun_entry.insert(0, "7")

        self.saat_entry = tk.Entry(sol, width=34)
        self.saat_entry.pack(pady=4)
        self.saat_entry.insert(0, "2")

        self.hedef_not_entry = tk.Entry(sol, width=34)
        self.hedef_not_entry.pack(pady=4)
        self.hedef_not_entry.insert(0, "75")

        self.mevcut_seviye_combo = ttk.Combobox(sol, values=["Düşük", "Orta", "İyi"], width=31, state="readonly")
        self.mevcut_seviye_combo.set("Orta")
        self.mevcut_seviye_combo.pack(pady=4)

        self.sinav_turu_combo = ttk.Combobox(sol, values=["Test", "Klasik", "Uygulama/Kodlama", "Karma"], width=31, state="readonly")
        self.sinav_turu_combo.set("Uygulama/Kodlama")
        self.sinav_turu_combo.pack(pady=4)

        tk.Label(
            sol,
            text="Ders / Gün / Saat / Hedef Not / Seviye / Sınav Türü",
            bg="#eeeeee",
            font=("Arial", 8)
        ).pack()

        tk.Button(sol, text="Ders Ekle", width=28, command=self.ders_ekle).pack(pady=5)

        ttk.Separator(sol).pack(fill="x", pady=8)

        tk.Label(sol, text="Konu Ekle", font=("Arial", 12, "bold"), bg="#eeeeee").pack(anchor="w")
        self.konu_entry = tk.Entry(sol, width=34)
        self.konu_entry.pack(pady=4)
        self.konu_entry.insert(0, "Döngüler")

        self.zorluk_combo = ttk.Combobox(sol, values=[1, 2, 3, 4, 5], width=31, state="readonly")
        self.zorluk_combo.set(3)
        self.zorluk_combo.pack(pady=4)

        self.onem_combo = ttk.Combobox(sol, values=["Düşük", "Orta", "Yüksek"], width=31, state="readonly")
        self.onem_combo.set("Yüksek")
        self.onem_combo.pack(pady=4)

        tk.Button(sol, text="Seçili Derse Konu Ekle", width=28, command=self.konu_ekle).pack(pady=4)
        tk.Button(sol, text="Seçili Konuyu Tamamla", width=28, command=self.konu_tamamla).pack(pady=4)

        ttk.Separator(sol).pack(fill="x", pady=8)

        tk.Button(sol, text="Verileri Kaydet", width=28, command=self.verileri_kaydet).pack(pady=4)
        tk.Button(sol, text="Verileri Yükle", width=28, command=self.verileri_yukle).pack(pady=4)

        # ORTA PANEL
        tk.Label(orta, text="Dersler", font=("Arial", 13, "bold")).pack(anchor="w")
        self.ders_listbox = tk.Listbox(orta, height=8, width=45)
        self.ders_listbox.pack(fill="x", pady=5)
        self.ders_listbox.bind("<<ListboxSelect>>", lambda e: self.konulari_guncelle())

        tk.Label(orta, text="Konular", font=("Arial", 13, "bold")).pack(anchor="w")
        self.konu_listbox = tk.Listbox(orta, height=13, width=45)
        self.konu_listbox.pack(fill="x", pady=5)

        tk.Label(orta, text="Bugünkü Durum", font=("Arial", 13, "bold")).pack(anchor="w", pady=(10, 0))

        self.odak_combo = ttk.Combobox(orta, values=["Düşük", "Orta", "Yüksek"], width=38, state="readonly")
        self.odak_combo.set("Orta")
        self.odak_combo.pack(pady=4)

        self.moral_combo = ttk.Combobox(orta, values=["Düşük", "Orta", "Yüksek"], width=38, state="readonly")
        self.moral_combo.set("Orta")
        self.moral_combo.pack(pady=4)

        self.bugun_saat_entry = tk.Entry(orta, width=41)
        self.bugun_saat_entry.pack(pady=4)
        self.bugun_saat_entry.insert(0, "2")

        tk.Label(orta, text="Odak / Moral / Bugün çalışılabilecek saat", font=("Arial", 8)).pack()

        # SAG PANEL
        butonlar = tk.Frame(sag)
        butonlar.pack(fill="x", pady=5)

        tk.Button(butonlar, text="Çalışma Planı", command=self.calisma_plani).pack(side="left", padx=3)
        tk.Button(butonlar, text="AI Koç", command=self.ai_koc).pack(side="left", padx=3)
        tk.Button(butonlar, text="Bugünün Planı", command=self.bugunun_plani).pack(side="left", padx=3)
        tk.Button(butonlar, text="Risk Analizi", command=self.risk_analizi).pack(side="left", padx=3)
        tk.Button(butonlar, text="İlerleme", command=self.ilerleme_goster).pack(side="left", padx=3)

        tk.Label(sag, text="Analiz / Sonuç Paneli", font=("Arial", 13, "bold")).pack(anchor="w")
        self.sonuc_text = tk.Text(sag, height=31, width=57, font=("Consolas", 10), wrap="word")
        self.sonuc_text.pack(fill="both", expand=True)

        self.liste_guncelle()

    def ogrenci_kaydet(self):
        self.veri["ogrenci"] = self.ogrenci_entry.get()
        messagebox.showinfo("Başarılı", "Öğrenci bilgisi kaydedildi.")

    def ders_ekle(self):
        try:
            ders = self.ders_entry.get().strip()
            gun = int(self.gun_entry.get())
            saat = float(self.saat_entry.get().replace(",", "."))
            hedef_not = int(self.hedef_not_entry.get())
            seviye = self.mevcut_seviye_combo.get()
            sinav_turu = self.sinav_turu_combo.get()

            if not ders or gun <= 0 or saat <= 0 or hedef_not < 0 or hedef_not > 100:
                raise ValueError

            self.veri["dersler"].append({
                "ders": ders,
                "gun": gun,
                "saat": saat,
                "hedef_not": hedef_not,
                "seviye": seviye,
                "sinav_turu": sinav_turu,
                "konular": []
            })

            self.ders_entry.delete(0, tk.END)
            self.liste_guncelle()
        except Exception:
            messagebox.showerror("Hata", "Ders bilgileri doğru girilmelidir.")

    def secili_ders_index(self):
        secim = self.ders_listbox.curselection()
        if not secim:
            messagebox.showwarning("Uyarı", "Önce bir ders seçmelisiniz.")
            return None
        return secim[0]

    def konu_ekle(self):
        idx = self.secili_ders_index()
        if idx is None:
            return

        konu = self.konu_entry.get().strip()
        if not konu:
            messagebox.showerror("Hata", "Konu adı boş olamaz.")
            return

        zorluk = int(self.zorluk_combo.get())
        onem = self.onem_combo.get()

        self.veri["dersler"][idx]["konular"].append({
            "konu": konu,
            "zorluk": zorluk,
            "onem": onem,
            "tamam": False
        })

        self.konu_entry.delete(0, tk.END)
        self.konulari_guncelle()

    def konu_tamamla(self):
        ders_idx = self.secili_ders_index()
        if ders_idx is None:
            return

        konu_secim = self.konu_listbox.curselection()
        if not konu_secim:
            messagebox.showwarning("Uyarı", "Tamamlanacak konuyu seçmelisiniz.")
            return

        konu_idx = konu_secim[0]
        self.veri["dersler"][ders_idx]["konular"][konu_idx]["tamam"] = True
        self.konulari_guncelle()

    def liste_guncelle(self):
        self.ders_listbox.delete(0, tk.END)
        for d in self.veri["dersler"]:
            hedef = d.get("hedef_not", 70)
            tur = d.get("sinav_turu", "Karma")
            self.ders_listbox.insert(tk.END, f"{d['ders']} | {d['gun']} gün | Hedef: {hedef} | {tur}")
        self.konu_listbox.delete(0, tk.END)

    def konulari_guncelle(self):
        self.konu_listbox.delete(0, tk.END)
        idx = self.secili_ders_index()
        if idx is None:
            return

        for k in self.veri["dersler"][idx]["konular"]:
            durum = "Tamamlandı" if k["tamam"] else "Bekliyor"
            onem = k.get("onem", "Orta")
            self.konu_listbox.insert(tk.END, f"{k['konu']} | Z:{k['zorluk']} | Önem:{onem} | {durum}")

    def secili_ders(self):
        idx = self.secili_ders_index()
        if idx is None:
            return None
        return self.veri["dersler"][idx]

    def onem_puani(self, onem):
        return {"Düşük": 1, "Orta": 2, "Yüksek": 3}.get(onem, 2)

    def seviye_puani(self, seviye):
        return {"Düşük": 1, "Orta": 2, "İyi": 3}.get(seviye, 2)

    def toplam_zorluk(self, ders):
        toplam = 0
        for k in ders["konular"]:
            toplam += k["zorluk"] * self.onem_puani(k.get("onem", "Orta"))
        return toplam

    def tamamlanan_sayi(self, ders):
        return sum(1 for k in ders["konular"] if k["tamam"])

    def bekleyen_konular(self, ders):
        return [k for k in ders["konular"] if not k["tamam"]]

    def ilerleme_yuzde(self, ders):
        toplam = len(ders["konular"])
        if toplam == 0:
            return 0
        return (self.tamamlanan_sayi(ders) * 100) / toplam

    def risk_puani_hesapla(self, ders):
        if len(ders["konular"]) == 0:
            return 100

        toplam_zorluk = self.toplam_zorluk(ders)
        toplam_saat = ders["gun"] * ders["saat"]
        ilerleme = self.ilerleme_yuzde(ders)
        hedef = ders.get("hedef_not", 70)
        seviye = self.seviye_puani(ders.get("seviye", "Orta"))

        gereken_calisma = toplam_zorluk * (1.25 if hedef >= 80 else 1.0 if hedef >= 60 else 0.8)
        sure_yetersizlik = max(0, gereken_calisma - toplam_saat) * 4
        ilerleme_riski = max(0, 70 - ilerleme) * 0.6
        seviye_riski = (3 - seviye) * 12
        gun_riski = 18 if ders["gun"] <= 2 else 10 if ders["gun"] <= 5 else 3

        risk = sure_yetersizlik + ilerleme_riski + seviye_riski + gun_riski
        return max(0, min(100, int(risk)))

    def risk_seviyesi(self, puan):
        if puan >= 70:
            return "YÜKSEK RİSK"
        if puan >= 40:
            return "ORTA RİSK"
        return "DÜŞÜK RİSK"

    def konu_oncelik_skoru(self, konu, ders):
        skor = konu["zorluk"] * 10
        skor += self.onem_puani(konu.get("onem", "Orta")) * 12

        tur = ders.get("sinav_turu", "Karma")
        ad = konu["konu"].lower()

        if tur == "Uygulama/Kodlama":
            if any(kelime in ad for kelime in ["döngü", "dongu", "for", "while", "dizi", "fonksiyon", "dosya", "if"]):
                skor += 15
        elif tur == "Test":
            skor += 4
        elif tur == "Klasik":
            if any(kelime in ad for kelime in ["tanım", "yorum", "analiz", "açıklama"]):
                skor += 12

        if konu["tamam"]:
            skor -= 100

        return skor

    def sirali_konular(self, ders):
        return sorted(self.bekleyen_konular(ders), key=lambda k: self.konu_oncelik_skoru(k, ders), reverse=True)

    def sonuc_yaz(self, metin):
        self.sonuc_text.delete("1.0", tk.END)
        self.sonuc_text.insert(tk.END, metin)

    def calisma_plani(self):
        ders = self.secili_ders()
        if ders is None:
            return

        if len(ders["konular"]) == 0:
            messagebox.showwarning("Uyarı", "Bu derse konu eklenmemiş.")
            return

        toplam_saat = ders["gun"] * ders["saat"]
        toplam_zorluk = self.toplam_zorluk(ders)
        birim_sure = toplam_saat / toplam_zorluk if toplam_zorluk else 0

        metin = "===== AKILLI ÇALIŞMA PLANI =====\n"
        metin += f"Ders: {ders['ders']}\n"
        metin += f"Sınav türü: {ders.get('sinav_turu', 'Karma')}\n"
        metin += f"Hedef not: {ders.get('hedef_not', 70)}\n"
        metin += f"Mevcut seviye: {ders.get('seviye', 'Orta')}\n"
        metin += f"Toplam çalışma saati: {toplam_saat:.1f}\n"
        metin += f"Ağırlıklı zorluk puanı: {toplam_zorluk}\n\n"

        metin += "Konu bazlı önerilen süreler:\n"
        for i, konu in enumerate(ders["konular"], start=1):
            agirlik = konu["zorluk"] * self.onem_puani(konu.get("onem", "Orta"))
            sure = agirlik * birim_sure
            durum = "Tamamlandı" if konu["tamam"] else "Bekliyor"
            metin += f"{i}) {konu['konu']} | Z:{konu['zorluk']} | Önem:{konu.get('onem','Orta')} | Süre:{sure:.1f} saat | {durum}\n"

        metin += "\nÖncelik sırası:\n"
        for i, konu in enumerate(self.sirali_konular(ders)[:5], start=1):
            metin += f"{i}. {konu['konu']} → önce çalış\n"

        self.sonuc_yaz(metin)

    def ai_koc(self):
        ders = self.secili_ders()
        if ders is None:
            return

        if len(ders["konular"]) == 0:
            messagebox.showwarning("Uyarı", "AI tavsiyesi için konu eklenmelidir.")
            return

        risk = self.risk_puani_hesapla(ders)
        risk_seviye = self.risk_seviyesi(risk)
        ilerleme = self.ilerleme_yuzde(ders)
        toplam_saat = ders["gun"] * ders["saat"]
        bekleyen = self.sirali_konular(ders)
        odak = self.odak_combo.get()
        moral = self.moral_combo.get()
        hedef = ders.get("hedef_not", 70)
        sinav_turu = ders.get("sinav_turu", "Karma")

        metin = "===== GELİŞMİŞ AI KOÇ ANALİZİ =====\n"
        metin += f"Ders: {ders['ders']}\n"
        metin += f"Risk: {risk}/100 → {risk_seviye}\n"
        metin += f"İlerleme: %{ilerleme:.1f}\n"
        metin += f"Kalan gün: {ders['gun']}\n"
        metin += f"Toplam kalan çalışma kapasitesi: {toplam_saat:.1f} saat\n"
        metin += f"Hedef not: {hedef}\n"
        metin += f"Sınav türü: {sinav_turu}\n"
        metin += f"Bugünkü odak: {odak} | Moral: {moral}\n\n"

        metin += "AI Yorumu:\n"

        if risk >= 70:
            metin += "- Şu an planın riskli. Bütün konuları eşit çalışmak yerine sadece sınavda puan getirme ihtimali yüksek konulara odaklanmalısın.\n"
        elif risk >= 40:
            metin += "- Orta risk var. Plan yetişebilir ama tekrar gününü boş bırakmazsan daha güvenli olur.\n"
        else:
            metin += "- Risk düşük. Düzenli gidersen hedef nota ulaşma ihtimalin yüksek.\n"

        if hedef >= 85:
            metin += "- Hedef not yüksek olduğu için sadece konu bitirmek yetmez; her konudan soru çözümü ve hata analizi yapmalısın.\n"
        elif hedef >= 60:
            metin += "- Hedef not makul. Önce temel konuları garantiye al, sonra zor konularla puanı yükselt.\n"
        else:
            metin += "- Geçme odaklı çalışıyorsun. En çok çıkan ve temel konuları seçmen daha mantıklı.\n"

        if sinav_turu == "Uygulama/Kodlama":
            metin += "- Kodlama sınavı için okuyarak çalışmak yetmez. Her konu için en az 2 küçük kod örneği yazmalısın.\n"
        elif sinav_turu == "Test":
            metin += "- Test sınavı için hızlı soru çözümü ve yanlış analizi daha önemlidir.\n"
        elif sinav_turu == "Klasik":
            metin += "- Klasik sınavda tanım, açıklama ve örnek yazma becerisi öne çıkar.\n"
        else:
            metin += "- Karma sınav için konu anlatımı + uygulama + kısa tekrar birlikte ilerlemeli.\n"

        if odak == "Düşük" or moral == "Düşük":
            metin += "- Bugün düşük enerji günü. Ağır konuya gömülmek yerine 25 dakikalık kısa bloklarla başla.\n"
        elif odak == "Yüksek" and moral == "Yüksek":
            metin += "- Bugün verimli gün. En zor ve en önemli konuyu ilk sıraya al.\n"
        else:
            metin += "- Bugün orta tempoda ilerle. Bir zor konu + bir kolay tekrar ideal olur.\n"

        metin += "\nBugün öncelik verilecek konular:\n"
        if not bekleyen:
            metin += "- Tüm konular tamamlanmış. Bugün tekrar ve çıkmış soru çöz.\n"
        else:
            for i, konu in enumerate(bekleyen[:3], start=1):
                metin += f"{i}. {konu['konu']} | Zorluk:{konu['zorluk']} | Önem:{konu.get('onem','Orta')}\n"

        metin += "\nMini çalışma taktiği:\n"
        if ders["gun"] <= 2:
            metin += "1) 40 dk en zor konu\n2) 20 dk soru çözümü\n3) 10 dk yanlış notu\n4) Yeni konu öğrenme, tekrar yap\n"
        elif ders["gun"] <= 7:
            metin += "1) İlk blok zor konu\n2) İkinci blok soru çözümü\n3) Son 15 dk özet çıkarma\n4) Son günü tekrar için ayır\n"
        else:
            metin += "1) Konuları güne yay\n2) Her 3 günde bir tekrar yap\n3) Haftada bir deneme/quiz çöz\n"

        self.sonuc_yaz(metin)

    def bugunun_plani(self):
        ders = self.secili_ders()
        if ders is None:
            return

        try:
            bugun_saat = float(self.bugun_saat_entry.get().replace(",", "."))
            if bugun_saat <= 0:
                raise ValueError
        except Exception:
            messagebox.showerror("Hata", "Bugünkü çalışma saati doğru girilmelidir.")
            return

        bekleyen = self.sirali_konular(ders)
        if len(bekleyen) == 0:
            self.sonuc_yaz("Tüm konular tamamlanmış. Bugün genel tekrar ve soru çözümü yapmalısın.")
            return

        odak = self.odak_combo.get()
        blok = 25 if odak == "Düşük" else 35 if odak == "Orta" else 45
        mola = 5 if odak == "Düşük" else 10
        toplam_dk = int(bugun_saat * 60)

        metin = "===== BUGÜNÜN KULLANILABİLİR ÇALIŞMA PLANI =====\n"
        metin += f"Ders: {ders['ders']}\n"
        metin += f"Bugünkü süre: {bugun_saat:.1f} saat\n"
        metin += f"Odak seviyesi: {odak}\n"
        metin += f"Önerilen blok: {blok} dk çalışma + {mola} dk mola\n\n"

        dakika = 0
        konu_index = 0
        blok_no = 1

        while dakika + blok <= toplam_dk and konu_index < len(bekleyen):
            konu = bekleyen[konu_index]
            metin += f"Blok {blok_no}: {konu['konu']} çalış ({blok} dk)\n"
            dakika += blok
            if dakika + mola <= toplam_dk:
                metin += f"        Kısa mola ({mola} dk)\n"
                dakika += mola

            if blok_no % 2 == 0:
                konu_index += 1

            blok_no += 1

        kalan = toplam_dk - dakika
        if kalan >= 10:
            metin += f"\nKalan {kalan} dk: hızlı tekrar / yanlış notu çıkarma.\n"

        metin += "\nBugün hedef:\n"
        if len(bekleyen) >= 2:
            metin += f"- En az şu iki konuya temas et: {bekleyen[0]['konu']} ve {bekleyen[1]['konu']}.\n"
        else:
            metin += f"- {bekleyen[0]['konu']} konusunu bitir ve soru çöz.\n"

        self.sonuc_yaz(metin)

    def risk_analizi(self):
        ders = self.secili_ders()
        if ders is None:
            return

        risk = self.risk_puani_hesapla(ders)
        seviye = self.risk_seviyesi(risk)
        ilerleme = self.ilerleme_yuzde(ders)
        toplam_saat = ders["gun"] * ders["saat"]
        toplam_zorluk = self.toplam_zorluk(ders)

        metin = "===== RİSK ANALİZİ =====\n"
        metin += f"Ders: {ders['ders']}\n"
        metin += f"Risk puanı: {risk}/100\n"
        metin += f"Risk seviyesi: {seviye}\n\n"
        metin += f"Kalan gün: {ders['gun']}\n"
        metin += f"Toplam çalışma kapasitesi: {toplam_saat:.1f} saat\n"
        metin += f"Ağırlıklı zorluk puanı: {toplam_zorluk}\n"
        metin += f"İlerleme: %{ilerleme:.1f}\n\n"

        metin += "Risk nedenleri:\n"
        if ders["gun"] <= 2:
            metin += "- Sınava çok az gün kalmış.\n"
        if ilerleme < 50:
            metin += "- Tamamlanan konu oranı düşük.\n"
        if toplam_saat < toplam_zorluk:
            metin += "- Kalan çalışma saati konu yüküne göre düşük.\n"
        if ders.get("seviye", "Orta") == "Düşük":
            metin += "- Mevcut seviye düşük girilmiş.\n"
        if risk < 40:
            metin += "- Büyük risk görünmüyor. Plan korunmalı.\n"

        metin += "\nÇözüm önerisi:\n"
        if risk >= 70:
            metin += "- En önemli 3 konuyu seç, diğerlerini hızlı tekrar seviyesinde bırak.\n"
        elif risk >= 40:
            metin += "- Günlük çalışma süresini 30-60 dk artırmak riski azaltır.\n"
        else:
            metin += "- Mevcut tempoyu koru, son gün genel tekrar yap.\n"

        self.sonuc_yaz(metin)

    def ilerleme_goster(self):
        ders = self.secili_ders()
        if ders is None:
            return

        toplam = len(ders["konular"])
        tamam = self.tamamlanan_sayi(ders)
        yuzde = (tamam * 100 / toplam) if toplam else 0

        metin = "===== İLERLEME DURUMU =====\n"
        metin += f"Ders: {ders['ders']}\n"
        metin += f"Toplam konu: {toplam}\n"
        metin += f"Tamamlanan konu: {tamam}\n"
        metin += f"İlerleme yüzdesi: %{yuzde:.1f}\n\n"

        if yuzde >= 80:
            metin += "Durum: Sınava hazırlık seviyesi yüksek.\n"
        elif yuzde >= 50:
            metin += "Durum: Orta seviye. Eksik konulara odaklanılmalı.\n"
        else:
            metin += "Durum: Riskli. Çalışma temposu artırılmalı.\n"

        bekleyen = self.sirali_konular(ders)
        if bekleyen:
            metin += "\nSıradaki en mantıklı konu:\n"
            metin += f"- {bekleyen[0]['konu']}\n"

        self.sonuc_yaz(metin)

    def verileri_kaydet(self):
        try:
            self.veri["son_kayit"] = datetime.now().strftime("%Y-%m-%d %H:%M")
            with DATA_FILE.open("w", encoding="utf-8") as f:
                json.dump(self.veri, f, ensure_ascii=False, indent=4)
            messagebox.showinfo("Başarılı", "Veriler sinav_verileri.json dosyasına kaydedildi.")
        except Exception as e:
            messagebox.showerror("Hata", f"Veriler kaydedilemedi: {e}")

    def verileri_yukle(self):
        try:
            with DATA_FILE.open("r", encoding="utf-8") as f:
                self.veri = json.load(f)
            self.ana_panel()
            messagebox.showinfo("Başarılı", "Veriler yüklendi.")
        except FileNotFoundError:
            messagebox.showwarning("Uyarı", "Kayıt dosyası bulunamadı.")
        except Exception as e:
            messagebox.showerror("Hata", f"Veriler yüklenemedi: {e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = SinavHazirlikApp(root)
    root.mainloop()

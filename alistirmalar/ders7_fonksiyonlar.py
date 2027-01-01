"""
DERS 7 ALIŞTIRMASI: Fonksiyonlar
=================================

YENİ FORMAT!
  Bu sefer cevaplar yorum satırı (#) DEĞİL, GERÇEK KOD.
  Her görevde bir fonksiyonun iskeleti var. İçindeki `pass` satırını silip
  kendi kodunu yaz.

  Dosyanın EN ALTINDA otomatik bir KONTROL bölümü var. Dosyayı her
  çalıştırdığında hangi fonksiyonların doğru olduğunu kendisi söyler:

      ✅ 1. selamla
      ❌ 2. kalan_kelime  ->  kalan_kelime(20, 12) 8 döndürmeliydi, None döndürdü

  Böylece bana göndermeden önce kendin kontrol edebilirsin.
  Hepsi ✅ olunca bana "bitti" yaz.

NASIL ÇALIŞILIR?
  1. Bir görevi seç, `pass` satırını sil, fonksiyonun gövdesini yaz.
  2. Dosyaya sağ tıkla -> "Run 'ders7_fonksiyonlar'" (ya da Run File in Python Console).
  3. En alttaki KONTROL sonuçlarına bak. ❌ olan varsa yanındaki mesajı oku.
  4. PyCharm kodda bir yazım hatası görürse KIRMIZI alt çizgiyle gösterir.
     Kırmızı çizgi varsa çalıştırmadan önce düzelt.

  `pass` ne demek? "Burada şimdilik bir şey yok" demek. Python boş bir fonksiyona
  izin vermediği için iskeletlerde yer tutucu olarak duruyor. Kendi kodunu
  yazınca SİL.

HATIRLATMA
----------
  def ad(parametre1, parametre2):      <- sonda İKİ NOKTA
      ...                              <- 4 boşluk içeride
      return sonuc                     <- sonucu çağırana VER

  print  -> sadece ekrana yazar, fonksiyon None döndürür
  return -> değeri çağırana verir, fonksiyonu BİTİRİR

  Görevlerde "döndürsün" yazıyorsa RETURN kullan, print değil.
"""


# =====================================================================
# BÖLÜM 1 — TEMEL: parametre ve return
# =====================================================================

# GÖREV 1
# Bir isim alıp "Merhaba Ali!" gibi bir metin DÖNDÜRSÜN.
#     selamla("Ali")   -> "Merhaba Ali!"
#     selamla("Ayşe")  -> "Merhaba Ayşe!"
def selamla(isim):
    return ("Merhaba" f"{isim}")


# GÖREV 2
# Günlük hedef ve bugün yapılan kelime sayısını alıp KALAN kelime sayısını DÖNDÜRSÜN.
# Hedefe ulaşıldıysa ya da geçildiyse 0 döndürsün (negatif sayı olmasın).
#     kalan_kelime(20, 12)  -> 8
#     kalan_kelime(20, 20)  -> 0
#     kalan_kelime(20, 25)  -> 0
def kalan_kelime(hedef, yapilan):
   if yapilan >= hedef:
       return 0
   return hedef-yapilan

# GÖREV 3
# Bir doğruluk oranı alıp not DÖNDÜRSÜN:
#   0.9 ve üstü -> "Harika",  0.7 ve üstü -> "İyi",  altı -> "Çalışmalısın"
#     not_ver(0.95) -> "Harika"
#     not_ver(0.9)  -> "Harika"
#     not_ver(0.75) -> "İyi"
#     not_ver(0.5)  -> "Çalışmalısın"
def not_ver(accuracy):
    if accuracy >= 0.95:
        return "harika"
    if accuracy >= 0.9:
        return "harika"
    if accuracy >= 0.75:
        return "iyi"
    return "calismalisin"

# GÖREV 4
# Bir seviye metni alıp geçerli bir CEFR seviyesi mi, True ya da False DÖNDÜRSÜN.
# Geçerli seviyeler: "A1", "A2", "B1", "B2", "C1", "C2"
#     seviye_gecerli_mi("B1") -> True
#     seviye_gecerli_mi("Z9") -> False
# (İpucu: Ders 2'deki `in`. Tek satırlık bir return yeter.)
def seviye_gecerli_mi(seviye):
    if seviye in {"A1", "A2", "B1", "B2", "C1", "C2"}:
        return "True"
    return "False"

def seviye_gecerli_mi(seviye):
    return seviye in {"A1","A2", "B1", "B2", "C1", "C2"}


# =====================================================================
# BÖLÜM 2 — SÖZLÜK ALAN FONKSİYONLAR
# =====================================================================

# GÖREV 5
# Bir kelime sözlüğü alıp "run (learning)" formatında bir metin DÖNDÜRSÜN.
#     kelime_formatla({"text": "run", "status": "learning"})  -> "run (learning)"
#     kelime_formatla({"text": "walk", "status": "mastered"}) -> "walk (mastered)"
def kelime_formatla(kelime):
    return f"{kelime['text']} ({kelime['status']})"


# GÖREV 6
# Bir kullanıcı sözlüğü alıp onboarding'i tamamlamış mı, True/False DÖNDÜRSÜN.
#     onboarding_tamam_mi({"firstName": "Mert", "onboardingCompleted": True})  -> True
#     onboarding_tamam_mi({"firstName": "Ayşe", "onboardingCompleted": False}) -> False
def onboarding_tamam_mi(kullanici):
    if kullanici["onboardingCompleted"] is True:
        return True
    return False

def onboarding_tamam_mi (kullanici):
    return kullanici ["onboardingCompleted"]

# =====================================================================
# BÖLÜM 3 — DÖNGÜLÜ FONKSİYONLAR (Ders 6 ile birleşim)
# =====================================================================

# GÖREV 7
# Bir words yanıtı (içinde "items" listesi olan sözlük) alıp
# KAÇ kelimenin kaydedildiğini (isSaved True) DÖNDÜRSÜN.
#     kaydedilen_sayisi({"items": [{"isSaved": True}, {"isSaved": False}, {"isSaved": True}]})  -> 2
#     kaydedilen_sayisi({"items": []})  -> 0
# (İpucu: sayaç döngüden ÖNCE, return döngüden SONRA ve girintisiz.)

def kaydedilen_sayisi(yanit):
    sayac = 0
    for kelime in yanit["items"]:
        if kelime["isSaved"]:
            sayac += 1
    return sayac

# GÖREV 8
# Bir words yanıtı alıp bütün kelimelerin METİNLERİNİ bir liste olarak DÖNDÜRSÜN.
#     metinleri_al({"items": [{"text": "you"}, {"text": "go"}]})  -> ["you", "go"]
# (İpucu: döngüden önce boş bir liste, döngüde .append(...), sonda return.)
def metinleri_al(yanit):
    metinler = []
    for kelime in yanit["items"]:
        metinler.append(kelime["text"])
    return metinler



# GÖREV 9
# Bir diller LİSTESİ ve bir dil kodu alıp, o koda sahip dilin SÖZLÜĞÜNÜ DÖNDÜRSÜN.
# Bulamazsa None döndürsün.
#     dil_bul(diller, "de")  -> {"code": "de", "name": "Almanca", ...}
#     dil_bul(diller, "xx")  -> None
# (İpucu: döngüde if ile kontrol et, bulunca hemen return. Döngü bitince return None.)
def dil_bul(diller, kod):
    def dil_bul(diller, kod):
        for dil in diller:
            if dil["code"] == kod:
                return dil
        return None

# =====================================================================
# BÖLÜM 4 — DOĞRULAMA FONKSİYONLARI (assert_status gibi)
# Bu fonksiyonlar bir şey DÖNDÜRMEZ. Ya sessizce biter ya da assert KALIR.
# =====================================================================

# GÖREV 10
# Bir kelime ve beklenen seviyeyi alıp seviyenin doğru olduğunu ASSERT etsin.
# Mesajda kelimenin metni, gerçek seviyesi ve beklenen seviye yazsın.
#     assert_seviye({"text": "you", "level": "A1"}, "A1")  -> sessizce geçer
#     assert_seviye({"text": "big", "level": "B2"}, "A1")  -> AssertionError
def assert_seviye(kelime, beklenen):
    assert kelime["level"] == beklenen, f"{kelime['text']}: seviye {kelime['level']}, beklenen {beklenen}"



# GÖREV 11
# Bir words yanıtı ve beklenen seviyeyi alıp:
#   1) items listesinin BOŞ OLMADIĞINI assert etsin,
#   2) HER kelimenin seviyesinin beklenen seviye olduğunu assert etsin.
# (Bonus: 2. adımda GÖREV 10'daki assert_seviye'yi kullan! Fonksiyon fonksiyonu çağırabilir.)
#     assert_hepsi_seviyede({"items": [{"text": "a", "level": "A1"}]}, "A1")  -> geçer
#     assert_hepsi_seviyede({"items": []}, "A1")                              -> AssertionError (boş)
#     assert_hepsi_seviyede({"items": [{"text": "a", "level": "B1"}]}, "A1")  -> AssertionError
def assert_hepsi_seviyede(yanit, beklenen):
    assert len(yanit["items"]) > 0, "items listesi boş"
    for kelime in yanit["items"]:
        assert_seviye(kelime, beklenen)


# GÖREV 12
# Bir login yanıtı (body) alıp şu dört alanın HEPSİNİN olduğunu assert etsin:
#   "accessToken", "refreshToken", "expiresAt", "user"
# Mesajda eksik alanın adı yazsın.
def assert_auth_alanlari(body):
    for alan in ["accessToken", "refreshToken", "expiresAt", "user"]:
        assert alan in body, f"{alan} alanı eksik"


# =====================================================================
# BÖLÜM 5 — VARSAYILAN DEĞER
# =====================================================================

# GÖREV 13
# Bir sayfa numarası ve sayfa boyutu alıp "Sayfa 2 (20 kelime)" gibi bir metin DÖNDÜRSÜN.
# page_size verilmezse varsayılan değeri 20 olsun.
#     sayfa_bilgisi(2)      -> "Sayfa 2 (20 kelime)"
#     sayfa_bilgisi(3, 50)  -> "Sayfa 3 (50 kelime)"
# (İpucu: fonksiyonun ilk satırındaki parametreleri de değiştirmen gerekiyor.)
def sayfa_bilgisi(page, page_size=20):
    return f"Sayfa {page} ({page_size} kelime)"


# =====================================================================
# =====================================================================
#   KONTROL — BU KISMA DOKUNMA
#   Dosyayı çalıştırınca yukarıdaki fonksiyonları otomatik test eder.
# =====================================================================
# =====================================================================

def _kontrol():
    diller = [
        {"code": "en", "name": "İngilizce", "isAvailable": True},
        {"code": "de", "name": "Almanca", "isAvailable": False},
    ]

    def beklenen_donus(fonk, args, beklenen):
        sonuc = fonk(*args)
        arg_metni = ", ".join(repr(a) for a in args)
        if sonuc != beklenen or type(sonuc) is not type(beklenen):
            return f"{fonk.__name__}({arg_metni}) {beklenen!r} döndürmeliydi, {sonuc!r} döndürdü"
        return None

    def gecmeli(fonk, args):
        try:
            fonk(*args)
        except AssertionError as e:
            return f"{fonk.__name__} burada GEÇMELİYDİ ama kaldı: {e}"
        return None

    def kalmali(fonk, args, aciklama):
        try:
            fonk(*args)
        except AssertionError:
            return None
        return f"{fonk.__name__} {aciklama} durumunda KALMALIYDI ama geçti"

    gorevler = [
        ("selamla", lambda: beklenen_donus(selamla, ["Ali"], "Merhaba Ali!")
                     or beklenen_donus(selamla, ["Ayşe"], "Merhaba Ayşe!")),
        ("kalan_kelime", lambda: beklenen_donus(kalan_kelime, [20, 12], 8)
                          or beklenen_donus(kalan_kelime, [20, 20], 0)
                          or beklenen_donus(kalan_kelime, [20, 25], 0)),
        ("not_ver", lambda: beklenen_donus(not_ver, [0.95], "Harika")
                     or beklenen_donus(not_ver, [0.9], "Harika")
                     or beklenen_donus(not_ver, [0.75], "İyi")
                     or beklenen_donus(not_ver, [0.7], "İyi")
                     or beklenen_donus(not_ver, [0.5], "Çalışmalısın")),
        ("seviye_gecerli_mi", lambda: beklenen_donus(seviye_gecerli_mi, ["B1"], True)
                               or beklenen_donus(seviye_gecerli_mi, ["Z9"], False)),
        ("kelime_formatla", lambda: beklenen_donus(kelime_formatla, [{"text": "run", "status": "learning"}], "run (learning)")
                             or beklenen_donus(kelime_formatla, [{"text": "walk", "status": "mastered"}], "walk (mastered)")),
        ("onboarding_tamam_mi", lambda: beklenen_donus(onboarding_tamam_mi, [{"firstName": "Mert", "onboardingCompleted": True}], True)
                                 or beklenen_donus(onboarding_tamam_mi, [{"firstName": "Ayşe", "onboardingCompleted": False}], False)),
        ("kaydedilen_sayisi", lambda: beklenen_donus(kaydedilen_sayisi, [{"items": [{"isSaved": True}, {"isSaved": False}, {"isSaved": True}]}], 2)
                               or beklenen_donus(kaydedilen_sayisi, [{"items": []}], 0)),
        ("metinleri_al", lambda: beklenen_donus(metinleri_al, [{"items": [{"text": "you"}, {"text": "go"}]}], ["you", "go"])
                          or beklenen_donus(metinleri_al, [{"items": []}], [])),
        ("dil_bul", lambda: beklenen_donus(dil_bul, [diller, "de"], diller[1])
                     or beklenen_donus(dil_bul, [diller, "en"], diller[0])
                     or (None if dil_bul(diller, "xx") is None else "dil_bul(diller, 'xx') None döndürmeliydi")),
        ("assert_seviye", lambda: gecmeli(assert_seviye, [{"text": "you", "level": "A1"}, "A1"])
                           or kalmali(assert_seviye, [{"text": "big", "level": "B2"}, "A1"], "seviye B2, beklenen A1")),
        ("assert_hepsi_seviyede", lambda: gecmeli(assert_hepsi_seviyede, [{"items": [{"text": "a", "level": "A1"}, {"text": "go", "level": "A1"}]}, "A1"])
                                   or kalmali(assert_hepsi_seviyede, [{"items": []}, "A1"], "liste boş")
                                   or kalmali(assert_hepsi_seviyede, [{"items": [{"text": "a", "level": "A1"}, {"text": "big", "level": "B1"}]}, "A1"], "ikinci kelime B1")),
        ("assert_auth_alanlari", lambda: gecmeli(assert_auth_alanlari, [{"accessToken": "x", "refreshToken": "y", "expiresAt": "z", "user": {}}])
                                  or kalmali(assert_auth_alanlari, [{"accessToken": "x", "expiresAt": "z", "user": {}}], "refreshToken eksik")),
        ("sayfa_bilgisi", lambda: beklenen_donus(sayfa_bilgisi, [2], "Sayfa 2 (20 kelime)")
                           or beklenen_donus(sayfa_bilgisi, [3, 50], "Sayfa 3 (50 kelime)")),
    ]

    print()
    print("=" * 60)
    print("KONTROL SONUÇLARI")
    print("=" * 60)
    dogru = 0
    for no, (ad, test) in enumerate(gorevler, start=1):
        try:
            hata = test()
        except Exception as e:
            hata = f"çalışırken {type(e).__name__} hatası verdi: {e}"
        if hata is None:
            dogru += 1
            print(f"✅ {no:>2}. {ad}")
        else:
            print(f"❌ {no:>2}. {ad}  ->  {hata}")
    print("-" * 60)
    print(f"{dogru} / {len(gorevler)} görev doğru")
    if dogru == len(gorevler):
        print("Hepsi doğru! Bana 'bitti' yazabilirsin.")


_kontrol()

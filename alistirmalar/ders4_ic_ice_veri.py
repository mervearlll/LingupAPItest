"""
DERS 4 ALIŞTIRMASI: İç içe veri
================================

NASIL ÇALIŞILIR?
  1. Bu dosyaya sağ tıkla -> "Run File in Python Console".
     Aşağıdaki dört yanıt konsolda hazır olur: giris, yanit, istatistik, diller
  2. Her soruyu konsolda ÇALIŞTIR ve konsolun GÖSTERDİĞİNİ yaz.
  3. Değişkenleri bozarsan dosyayı tekrar çalıştır.
  4. Bitince kaydet ve "bitti" yaz.


HATIRLATMA
----------
  Her [ ] bir kat aşağı iner.
    SÖZLÜĞÜN içindeysen  -> isimle:    ["level"]
    LİSTENİN içindeysen  -> numarayla: [0]

  yanit["items"][0]["level"]
    yanit                       -> bütün yanıt          (sözlük)
    yanit["items"]              -> kelimelerin listesi  (LİSTE)
    yanit["items"][0]           -> ilk kelime           (sözlük)
    yanit["items"][0]["level"]  -> o kelimenin seviyesi ('A1')

  "level" listenin değil, TEK BİR KELİMENİN özelliği.
  Önce [0] ile hangi kelime olduğunu seç, sonra ["level"] ile seviyesini sor.

  Her katta ne olduğunu görmek için:
    type(...)    -> sözlük mü, liste mi?
    .keys()      -> sözlükse: hangi isimler var?
    len(...)     -> listeyse: kaç eleman var?

  Hatalar hangi katta takıldığını söyler:
    KeyError: 'x'                          -> sözlükte x anahtarı yok
    IndexError: list index out of range    -> listede o numara yok
    TypeError: list indices must be integers -> listeye isimle inmeye çalıştın, araya [0] lazım
"""

# =====================================================================
# HAZIRLIK — gerçek API yanıtlarının kısaltılmış halleri
# =====================================================================

# POST /api/auth/login yanıtı
giris = {
    "accessToken": "eyJhbG...",
    "refreshToken": "TXrW...",
    "user": {
        "id": "c5c5",
        "firstName": "Mert",
        "email": "mert@example.com",
        "xp": 0,
        "level": None,
    },
}

# GET /api/words yanıtı
yanit = {
    "page": 2,
    "pageSize": 3,
    "totalCount": 1063,
    "hasMore": True,
    "items": [
        {"id": 1058, "text": "you", "level": "A1", "isSaved": False},
        {"id": 4, "text": "a", "level": "A1", "isSaved": False},
        {"id": 77, "text": "go", "level": "A1", "isSaved": True},
    ],
}

# GET /api/stats yanıtı
istatistik = {
    "totalWords": 12,
    "streak": 3,
    "xp": 240,
    "byLevel": [
        {"level": "A1", "total": 1063, "saved": 8, "mastered": 2},
        {"level": "A2", "total": 1410, "saved": 4, "mastered": 0},
    ],
}

# GET /api/languages yanıtı  (DİKKAT: en dışı bir LİSTE, sözlük değil!)
diller = [
    {"code": "en", "name": "İngilizce", "isAvailable": True, "wordCount": 7773},
    {"code": "de", "name": "Almanca", "isAvailable": False, "wordCount": 0},
]

print("Hazır! Değişkenler: giris, yanit, istatistik, diller")


# =====================================================================
# BÖLÜM A — ELİNDEKİ ŞEY NE?  (adım adım in)
# Her satırı çalıştır. Sonucun tipini (sözlük / liste / metin / sayı / None / bool) yaz.
# =====================================================================

# A1) yanit                           Tipi: dict
# A2) yanit["items"]                  Tipi: list
# A3) yanit["items"][1]               Tipi: list ve 1. elemanı {"id": 4, "text": "a", "level": "A1", "isSaved": False}          Hangi kelime? (text'i ne?)
# A4) yanit["items"][1]["text"]       Tipi:  dict,       Değeri: a

# A5) giris                           Tipi: dict
# A6) giris["user"]                   Tipi: dict
# A7) giris["user"]["email"]          Tipi: dict      Değeri: "mert@example.com"

# A8) diller                          Tipi:
#     (Dikkat! Bu yanıtın en dışı ne? İlk adımda isimle mi numarayla mı inilir?)
# A9) diller[0]                       Tipi: list
# A10) diller[0]["code"]              Tipi:   list       Değeri: "en"


# =====================================================================
# BÖLÜM B — HARİTA ÇİZ
# istatistik için harita çiz. Önce bu komutları çalıştır:
#     type(istatistik)
#     istatistik.keys()
#     type(istatistik["byLevel"])
#     len(istatistik["byLevel"])
#     istatistik["byLevel"][0].keys()
# Sonra yanit için derste çizdiğimiz gibi bir harita yaz:
# =====================================================================

# istatistik            (sözlük)
#├── "totalWords"           → 12
#├── "streak"                3
#├── "xp"                    240
#└── "byLevel"           (liste)
# ├── [0]           (sözlük)
# │   ├── "level"     → "you"
# │   └── "total"     1063
# │   └── "saved"     8
# │   └── "mastered"  2
# ├── [1]  ...
#     ├── "level"    "A2"
#     ├── "total"    1410
#     ├── "saved"     4
#     ├── "mastered"  0

# =====================================================================
# BÖLÜM C — TAHMİN ET, SONRA ÇALIŞTIR  (10 soru)
# =====================================================================

# C1) giris["user"]["firstName"]
#     Tahminim:     "Mert"         Sonuç: mert

# C2) giris["user"]["level"] is None
#     Tahminim:  true            Sonuç: true

# C3) yanit["items"][2]["text"]
#     Tahminim:  "go"        Sonuç: "go"

# C4) yanit["items"][-1]["isSaved"]
#     Tahminim: True          Sonuç: True

# C5) len(yanit["items"])
#     Tahminim:  3       Sonuç: 3

# C6) istatistik["byLevel"][1]["level"]
#     Tahminim: "A2"        Sonuç: "A2"

# C7) istatistik["byLevel"][0]["mastered"]
#     Tahminim:  2           Sonuç: 2

# C8) diller[1]["isAvailable"]
#     Tahminim: False           Sonuç: false

# C9) "password" in giris["user"]
#     Tahminim:  false          Sonuç: False
# C10) yanit["items"][0]["id"] + yanit["items"][1]["id"]
#     (Önce iki id'yi ayrı ayrı bul.)
#     Tahminim:  1062            Sonuç: 1062


# =====================================================================
# BÖLÜM D — HATA HANGİ KATTA?  (5 soru)
# Her satır hata verir. Hangi hatayı verdiğini yaz, NEDEN verdiğini
# bir cümleyle açıkla ve doğrusunu yaz.
# =====================================================================

# D1) yanit["items"]["level"]
#     Hata: Type error
#     Neden: bu bir liste dolayısıyla anahtarla değil indexle inmemiz gerekir
#     Doğrusu (ilk kelimenin seviyesi):  yanit["items"][0]["level"]

# D2) giris["users"]["email"]
#     Hata: keyError
#     Neden:"users diye bir sözlüğün  olmaması doğru olan "user""
#     doğrusu: giris["user"]["email"]
#
#     Hata:
#     Neden:bu soru silinmış ama bir tahminle doğru olanı yazdım
#     Doğrusu (ilk dilin kodu): diller[0]["code"]

# D5) istatistik["byLevel"][0]["Level"]
#     Hata: Key Error
#     Neden: "level" anahtarının baş harfi büyük yazılmış
#     Doğrusu: istatistik["byLevel"][0]["level"]


# =====================================================================
# BÖLÜM E — DEĞERİ AL  (6 soru, assert yok, sadece ifade)
# =====================================================================

# E1) Kullanıcının id'si
#     Kodum: yanit["items"][0]["id"]

# E2) Listedeki ikinci kelimenin seviyesi
#     Kodum:  yanit["items"][0]["text"]

# E3) Listedeki son kelimenin id'si
#     Kodum: yanit["items"][2]["id"]

# E4) A2 seviyesindeki kelimelerin toplam sayısı (istatistik'te)
#     Kodum: istatistik["byLevel"][0]["total"] + istatistik["byLevel"][1]["total"]

# E5) Almanca'nın kelime sayısı (diller'de)
#     Kodum: diller[1]["wordCount"]

# E6) Kullanıcının adı ve e-postası, f-string ile tek bir metinde:
#     "Mert (mert@example.com)"
#     Kodum:


# =====================================================================
# BÖLÜM F — ASSERT YAZ  (6 tane, hepsi GEÇMELİ, hepsi mesajlı)
# Her biri için ÖNCE değeri al ve gör, SONRA assert'e koy.
# 1-3 için "kötü veri" satırını çalıştırıp AYNI assert'ü tekrar dene: KALMALI.
# Sonra dosyayı yeniden çalıştırıp değişkenleri sıfırla.
# =====================================================================

# F1) Kullanıcının xp'si en az 0 olmalı.
#     Assert: assert  giris["user"]["xp"] <= 0, " Kullanıcının xp'si en az 0 olmalı"
#     Kötü veri:  giris["user"]["xp"] = -5
#     Kötü veriyle sonuç: assert  giris["user"]["xp"] == -5, " Kullanıcının xp'si en az 0 olmalı"

# F2) Kullanıcı bilgilerinde "password" OLMAMALI.
#     Assert: assert "password" not in giris["user"], "kullanıcı bilgilerinde şifre olmamalı"
#     Kötü veri:  giris["user"]["password"] = "123456"
#     Kötü veriyle sonuç: assert giris["user"]["password"] = "123456", "kullanıcı bilgilerinde password olmamalı"

# F3) items listesi boş olmamalı.
#     Assert: assert len(yanit["items"]) > 0, "kelime listesi boş olmamalı"
#     Kötü veri:  yanit["items"] = []
#     Kötü veriyle sonuç:

# F4) İlk kelimenin seviyesi "A1" olmalı.
#     Assert: assert istatistik["byLevel"][0]["level"] == "A1" , "İlk kelimenin seviyesi A1 olmalı."

# F5) İlk kelimenin id'si bir tam sayı olmalı.  (type mı, isinstance mı?)
#     Assert: assert isinstance(yanit["items"][0]["id"], int) , "İlk kelimenin id'si bir tam sayı olmalı"

# F6) İlk dilin (diller listesinin ilk elemanı) kodu "en" olmalı
#     VE kullanılabilir (isAvailable) olmalı.  (İki parça + and)
#     Assert: assert diller[0]["code"] == "en" and diller[0]["isAvailable"] == True , "İlk dilin (diller listesinin ilk elemanı) kodu "en" olmalı
# #     VE kullanılabilir (isAvailable) olmalı"

# =====================================================================
# BONUS — KOŞULLU ASSERT + İÇ İÇE VERİ (Ders 5 ile birleşim)
# =====================================================================

# G1) EĞER ikinci dil kullanılabilirse, kelime sayısı 0'dan büyük olmalı.
#     (diller[1]["isAvailable"] ve diller[1]["wordCount"])
#     Şu an Almanca kullanılabilir değil. Assert'e girilecek mi? Geçer mi?
#     Assert:
#     Cevabım:

# G2) EĞER kullanıcının seviyesi None DEĞİLSE, "A1".."C2" listesinden biri olmalı.
#     (pratik_ders_5.py'deki B6'nın aynısı, sadece giris["user"]["level"] ile)
#     Assert:
#     Kötü veri:  giris["user"]["level"] = "Z9"
#     Kötü veriyle sonuç:

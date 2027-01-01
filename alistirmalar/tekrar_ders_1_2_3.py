"""
TEKRAR: Ders 1 (veri tipleri) + Ders 2 (listeler) + Ders 3 (sözlükler)
=======================================================================

NASIL ÇALIŞILIR?
  1. Önce aşağıdaki "TEKRAR NOTLARI"nı oku.
  2. Bu dosyaya sağ tıkla -> "Run File in Python Console".
     Aşağıdaki HAZIRLIK bölümündeki değişkenler konsolda hazır olur.
  3. Her soruda:
       a) Önce cevabı KAFANDA tahmin et ve "Tahminim:" satırına yaz.
       b) Sonra satırı konsola kopyalayıp ÇALIŞTIR.
       c) Gerçek sonucu "Sonuç:" satırına yaz.
       d) Tahminin tuttuysa ✅, tutmadıysa ❌ koy ve nedenini bir cümleyle yaz.
  4. Bitince dosyayı kaydet ve "bitti" yaz. Birlikte bakarız.

  Konsolda değişkenleri bozarsan (ör. listeye eleman ekledin, baştan başlamak
  istiyorsun) dosyayı tekrar "Run File in Python Console" ile çalıştır.


TEKRAR NOTLARI
--------------
  Tipler
    "20" bir metin (str), 20 bir sayı (int). "20" == 20  -> False
    True / False / None büyük harfle başlar.
    None, True, False ile karşılaştırırken:  is      (x is None)
    Diğer her şey için:                      ==      (x == 20)
    isinstance(DEĞER, TİP) -> iki şey alır, virgülle.  isinstance(x, int)

  Listeler  [ ]
    Index 0'dan başlar. Son eleman: x[-1]
    Eleman sayısı = en büyük index + 1
    INDEX bir adres, DEĞER o adresteki şey:  x[2] -> 2 adres, sonuç değer
    Olmayan index -> IndexError
    "a" in liste  -> listenin ELEMANLARINA bakar

  Sözlükler  { }
    Oluştururken { }, değere ulaşırken [ ]:   d["ad"]
    Anahtar metindir -> TIRNAKLI:  d["ad"]   (d[ad] -> NameError)
    Olmayan anahtar -> KeyError.  Güvenli yol: d.get("ad")
    "ad" in sözlük -> sözlüğün ANAHTARLARINA bakar, değerlere değil
    in her zaman True/False döner. Asla None ya da KeyError vermez.
    d["x"] = 5 -> x varsa DEĞİŞTİRİR (sayı artmaz), yoksa EKLER (sayı artar)

  Hatalar
    NameError      -> Python bir DEĞİŞKEN adı aradı, bulamadı (çoğu zaman tırnak unutuldu)
    KeyError       -> Sözlükte ANAHTAR yok
    IndexError     -> Listede o INDEX yok
    TypeError      -> Tipler uyuşmuyor ("20" + 5) ya da fonksiyona yanlış sayıda şey verildi
    SyntaxError    -> Yazım hatası (eksik/fazla : ya da parantez)
    AssertionError -> Kod doğru yazıldı, assert'ün sorusunun cevabı "hayır" çıktı
"""

# =====================================================================
# HAZIRLIK — bu değişkenler konsolda hazır olacak, DEĞİŞTİRME
# =====================================================================
seviyeler = ["A1", "A2", "B1", "B2", "C1", "C2"]
xp_listesi = [10, 25, 0, 40]

kullanici = {
    "id": "c5c559d5",
    "firstName": "Mert",
    "lastName": "",
    "dailyGoal": 15,
    "xp": 120,
    "level": None,
    "onboardingCompleted": True,
}

dil = {
    "code": "en",
    "name": "İngilizce",
    "isAvailable": True,
    "wordCount": 7773,
}

print("Hazır! Değişkenler: seviyeler, xp_listesi, kullanici, dil")


# =====================================================================
# BÖLÜM 1 — TAHMİN ET, SONRA ÇALIŞTIR  (15 soru)
# Her satırı konsola kopyala. Önce tahmin, sonra çalıştır.
# =====================================================================

# --- Isınma: tipler ---

# 1)  type(kullanici["dailyGoal"])
#     Tahminim:int
#     Sonuç: int

# 2)  kullanici["dailyGoal"] == "15"
#     Tahminim: false
#     Sonuç: false

# 3)  kullanici["level"] is None
#     Tahminim: true
#     Sonuç: true

# 4)  kullanici["lastName"] is None
#     (İpucu: boş metin ile None aynı şey mi?)
#     Tahminim: False ancak tam anlamadım
#     Sonuç: false

# --- Listeler ---

# 5)  seviyeler[3]
#     Tahminim: B2
#     Sonuç: B2

# 6)  seviyeler[len(seviyeler) - 2]
#     (Adım adım: önce len, sonra -2, sonra o adresteki değer)
#     Tahminim: C1
#     Sonuç: C1

# 7)  "B3" in seviyeler
#     Tahminim: False
#     Sonuç: False

# 8)  xp_listesi[0] + xp_listesi[-1]
#     Tahminim: 50
#     Sonuç: 50

# 9)  seviyeler[6]
#     Tahminim: hata verecek çümkü 5 elamanlı index error
#     Sonuç: indexerror

# --- Sözlükler ---

# 10) len(kullanici)
#     (Anahtarları tek tek say!)
#     Tahminim:7, sözlüklerde index 0dan başlamaz mı ??
#     Sonuç: 7

# 11) "xp" in kullanici
#     Tahminim: ture
#     Sonuç: true

# 12) "Mert" in kullanici
#     Tahminim: false
#     Sonuç: False

# 13) kullanici.get("email", "yok")
#     Tahminim: yok
#     Sonuç: yok

# 14) kullanici["Xp"]
#     Tahminim: KeyError çünü X büyük harfle yazılmış.
#     Sonuç: KeyError

# --- Karışık ---

# 15) dil["name"] + " (" + dil["code"] + ")"
#     (Boşluklara ve parantezlere dikkat; sonuç tam olarak ne yazar?)
#     Tahminim: ingilizce (en)
#     Sonuç: ingilizce (en)


# =====================================================================
# BÖLÜM 2 — DEĞİŞTİR VE GÖZLEMLE  (4 soru)
# Bunları SIRAYLA çalıştır, her biri bir öncekinin sonucunu etkiler.
# =====================================================================

# 16) Önce:  len(kullanici)
#     Sonra: kullanici["xp"] = 150
#     Sonra: len(kullanici)
#     Sayı değişti mi? Neden?
#     Cevabım: Sayı değişti çünkü =150 dediğimizde değiştirmiş olduk

# 17) Şimdi:  kullanici["email"] = "mert@example.com"
#     Sonra:  len(kullanici)
#     Sayı değişti mi? 16. sorudan farkı ne?
#     Cevabım: 16. sorudan farkı yeni bir anahtar ve değer eklemiş olduk sözcüğe yani bir değişi,m olmadı yeni bir elaman ekledik.

# 18) kullanici.get("email", "yok")
#     13. sorudaki cevapla aynı mı? Neden?
#     Cevabım: şuan email anahtarı ve bir değeri var bu sorunun cevabı "mert@example.com"

# 19) seviyeler.append("C3")
#     Sonra: seviyeler[6]
#     9. soruda hata veren satır şimdi ne döndü? Neden?
#     Cevabım: C3


# =====================================================================
# BÖLÜM 3 — HATA AVI  (5 soru)
# Her satır ya hata verir ya da YANLIŞ şeyi kontrol eder.
# a) Önce sorunu bul ve yaz.  b) Düzeltilmiş halini yaz.
# c) Düzeltilmiş hali konsolda çalıştırıp geçtiğini gör.
# =====================================================================

# 20) assert dil[code] == "en"
#     Sorun: tırnak olmaması
#     Doğrusu: assert dil["code"] == "en"

# 21) assert dil["isAvailable"] == "True"
#     (İpucu: Bu satır hata vermez ama KALIR. Neden?)
#     Sorun: true daki tırnak kullanımı
#     Doğrusu:  assert dil["isAvailable"] is True

# 22) assert isinstance("wordCount", int)
#     Sorun:
#     Doğrusu: assert isinstance(dil("wordCount"), int)

# 23) assert seviyeler[0] == "A1":
#     Sorun: iki nokta olması
#     Doğrusu: assert seviyeler[0] == "A1"

# 24) assert isinstance(kullanici["level"] is None)
#     Sorun: burda gereksiz bir isinstance kullanımı var
#     Doğrusu: assert ["level"] is None


# =====================================================================
# BÖLÜM 4 — KENDİN YAZ  (6 assert)
# Her assert'ün üstüne "Yakalanacak hata:" diye bir cümle yaz.
# Hepsini konsolda dene. 25-29 GEÇMELİ, 30 KALMALI.
# =====================================================================

# 25) dil sözlüğünün wordCount değerinin bir tam sayı (int) olduğunu doğrula.
#     Yakalanacak hata:
#     Assert:

# 26) wordCount'un 0'dan büyük olduğunu doğrula.
#     Yakalanacak hata:
#     Assert: assert dil(['wordCount']) > 0

# 27) kullanici sözlüğünde "password" anahtarı OLMADIĞINI doğrula.
#     Yakalanacak hata:
#     Assert:assert "password" not in kullanici

# 28) seviyeler listesinde "B1" olduğunu doğrula.
#     Yakalanacak hata:
#     Assert: asert "B1" in seviyeler

# 29) seviyeler listesinin boş olmadığını len ile doğrula.
#     Yakalanacak hata:
#     Assert: assert len(seviyeler) > 0

# 30) kullanici sözlüğünde "streak" anahtarı OLDUĞUNU iddia et.
#     Mesajı da olsun. Bu assert KALMALI; hata mesajını aşağıya yapıştır.
#     Yakalanacak hata:
#     Assert: assert "streak" in kullanici
#     Konsolda çıkan hata:


# =====================================================================
# BONUS — Ders 4'e küçük bir adım (istersen)
# =====================================================================

# 31) Konsolda şu satırı çalıştır:
#         kullanici["diller"] = ["en", "de"]
#     Şimdi kullanici["diller"] bir LİSTE.
#     a) type(kullanici["diller"])     Tahminim: liste         Sonuç:     
#     b) kullanici["diller"][0]        Tahminim: "en"          Sonuç:
#     c) "de" in kullanici["diller"]   Tahminim:  true        Sonuç:
#     d) len(kullanici["diller"])      Tahminim:    1     Sonuç: 2

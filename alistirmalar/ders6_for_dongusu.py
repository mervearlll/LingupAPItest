"""
DERS 6 ALIŞTIRMASI: for döngüsü
================================

NASIL ÇALIŞILIR?
  1. Bu dosyaya sağ tıkla -> "Run File in Python Console".
  2. Her kodu ÖNCE konsolda yaz ve çalıştır. Çalışıyorsa konsoldan KOPYALA,
     dosyaya YAPIŞTIR. (Dosyaya elle yeniden yazma, SyntaxError riski artar.)
  3. Değişkenleri bozarsan dosyayı tekrar çalıştır, her şey sıfırlanır.
  4. Bitince kaydet ve "bitti" yaz.

  Konsolda çok satırlı kod: for satırından sonra Enter, içeriyi 4 boşlukla yaz,
  en sonda BOŞ bir satırda bir kez daha Enter bas.


HATIRLATMA
----------
  for kelime in yanit["items"]:        <- sonda İKİ NOKTA
      print(kelime["text"])            <- 4 boşluk içeride

  Her turda kelime = listenin SIRADAKİ elemanı:
      1. tur: yanit["items"][0]
      2. tur: yanit["items"][1]
      ...

  Döngü içinde if, onun içinde assert:
  for dil in diller:                   <- 0 boşluk
      if dil["isAvailable"]:           <- 4 boşluk
          assert dil["wordCount"] > 0  <- 8 boşluk

  SAYMAK:  sayac = 0  (döngüden ÖNCE!)
           for ...:
               if ...:
                   sayac += 1
           print(sayac)  (döngüden SONRA, girintisiz)

  MESAJ: hangi elemanda kaldığını göster, içeride TEK tırnak:
           f"{kelime['text']} kelimesinin seviyesi {kelime['level']}"

  BOŞ LİSTE TUZAĞI: boş listede döngü hiç dönmez, assert hiç çalışmaz.
           Döngüden ÖNCE:  assert len(liste) > 0, "..."
"""

# =====================================================================
# HAZIRLIK
# =====================================================================

# GET /api/words
yanit = {
    "page": 1,
    "pageSize": 5,
    "items": [
        {"id": 1058, "text": "you", "level": "A1", "isSaved": False, "meaning": "sen, siz"},
        {"id": 4, "text": "a", "level": "A1", "isSaved": True, "meaning": "bir"},
        {"id": 77, "text": "go", "level": "A1", "isSaved": True, "meaning": "gitmek"},
        {"id": 90, "text": "eat", "level": "A1", "isSaved": False, "meaning": "yemek"},
        {"id": 12, "text": "big", "level": "A1", "isSaved": True, "meaning": "büyük"},
    ],
}

# GET /api/languages  (en dışı LİSTE)
diller = [
    {"code": "en", "name": "İngilizce", "isAvailable": True, "wordCount": 7773},
    {"code": "de", "name": "Almanca", "isAvailable": False, "wordCount": 0},
    {"code": "es", "name": "İspanyolca", "isAvailable": False, "wordCount": 0},
]

# GET /api/user-words  (kullanıcının defteri)
defter = {
    "items": [
        {"text": "run", "status": "learning", "repetitions": 2, "correctCount": 3, "wrongCount": 1},
        {"text": "walk", "status": "mastered", "repetitions": 7, "correctCount": 9, "wrongCount": 0},
        {"text": "jump", "status": "new", "repetitions": 0, "correctCount": 0, "wrongCount": 0},
        {"text": "swim", "status": "learning", "repetitions": 3, "correctCount": 2, "wrongCount": 2},
    ],
}

# POST /api/auth/login  (body)
body = {
    "accessToken": "eyJhbG...",
    "refreshToken": "TXrW...",
    "expiresAt": "2026-12-01T10:00:00Z",
    "user": {"id": "c5c5", "firstName": "Mert", "email": "mert@example.com", "xp": 40},
}

seviyeler = ["A1", "A2", "B1", "B2", "C1", "C2"]

print("Hazır! Değişkenler: yanit, diller, defter, body, seviyeler")


# =====================================================================
# BÖLÜM A — YAZDIR  (5 soru, assert yok)
# =====================================================================

# A1) seviyeler listesindeki her seviyeyi yazdır.
#     (İpucu: elemanlar düz metin, ["..."] gerekmiyor.)
#     Kodum:  for seviye in seviyeler:
#                 print(seviye)

# A2) yanit'taki her kelimenin metnini (text) yazdır.
#     Kodum: for kelime in yanit["items"]:
#                print(kelime["text"])

# A3) diller'deki her dilin adını (name) yazdır.
#     (Dikkat: diller'in en dışı bir LİSTE. for doğrudan diller üzerinde döner.)
#     Kodum:  for dil in diller:
# #                print(dil["name"])

# A4) Her kelime için "you = sen, siz" formatında yazdır. (f-string)
#     Kodum: for kelime in yanit["items"]:
#                print(f"{kelime['text']} (=) " f"{kelime['meaning']}")

# A5) Defterdeki her kelime için "run (learning)" formatında yazdır.
#     Kodum: for kelime in defter["items"]:
#                print(kelime["text"]+ kelime["status"])


# =====================================================================
# BÖLÜM B — TUR TUR DÜŞÜN  (3 soru)
# Kodu ÇALIŞTIRMADAN önce tabloyu doldur. Sonra çalıştır ve kontrol et.
# =====================================================================

# B1)  for dil in diller:
#          print(dil["code"])
#
#      Tur | dil["name"]  | Ekranda ne yazar?
#      1   |  "engilizce"          | "en"
#      2   |  "almanca"            | "de"
#      3   |  "ispanyolca"         | "es"

# B2)  for kelime in defter["items"]:
#          if kelime["status"] == "learning":
#              print(kelime["text"])
#
#      Tur | kelime["text"] | status   | if'e girildi mi? | Ekranda ne yazar?
#      1   |       "run"    |"learning"|      evet        |  "run"
#      2   |       "walk"   |"mastered"|      hayır       |   bişey yazmaz
#      3   |       "jump"   | "new"    |      hayır       |   bişey yazmaz
#      4   |       "swim"   |"learning"|      evet        |   "swim"

# B3)  toplam = 0
#      for kelime in defter["items"]:
#          toplam += kelime["repetitions"]
#      print(toplam)
#
#      Tur | kelime["text"] | repetitions | toplam (tur sonunda)
#      başta              |             | 0
#      1   |     run        | 2           |2
#      2   |     walk       | 7           |9
#      3   |     jump       | 0           |9
#      4   |     swim       | 3           |12
#      Ekranda ne yazar?: 12


# =====================================================================
# BÖLÜM C — SAY VE TOPLA  (4 soru)
# Sayaç döngüden ÖNCE, print döngüden SONRA.
# =====================================================================

# C1) Kaç kelime kaydedilmiş (isSaved True)? Sonuç 3 olmalı.
#     Kodum: kaydedilen = 0
#                for kelime in yanit["items"]:
#                    if kelime["isSaved"]:
#                        kaydedilen = kaydedilen + 1
#            print(kaydedilen)
#     Sonuç: 3

# C2) Kaç dil kullanılabilir DEĞİL? Sonuç 2 olmalı.
#     Kodum: kullanılamaz = 0
#                for kelime in diller:
#                    if kelime["isAvailable"] == False:
#                        kullanılamaz = kullanılamaz + 1
#             print(kullanılamaz)
#     Sonuç:2

# C3) Defterdeki bütün kelimelerin doğru cevap sayılarının (correctCount) toplamı?
#     Sonuç 14 olmalı.
#     Kodum: toplam = 0
#            for kelime in defter["items"]:
#                toplam += kelime["correctCount"]
#            print(toplam)
#     Sonuç:14

# C4) Defterde status'u "learning" olan kaç kelime var? Sonuç 2 olmalı.
#     Kodum: ogrenme = 0
#            for x in defter ["items"]:
#                if x["status"] == "learning":
#                    ogrenme = ogrenme + 1
#            print(ogrenme)
#     Sonuç:2


# =====================================================================
# BÖLÜM D — DÖNGÜYLE ASSERT  (5 soru)
# Hepsi GEÇMELİ. Hepsi mesajlı, mesajda HANGİ ELEMAN olduğu yazsın.
# =====================================================================

# D1) Her kelimenin seviyesi "A1" olmalı.
#     Kodum: for kelime in yanit["items"]:
#                assert kelime["level"] == "A1", "HER KELİMENİN SEVİYESİ A1 OLAMLI"

# D2) Her kelimenin id'si bir tam sayı olmalı.  (type mı, isinstance mı?)
#     Kodum: for id in yanit["items"]:
#                assert isinstance(id["id"], int) , "Her kelimenin id'si bir tam sayı olmalı"

# D3) Her kelimenin anlamı (meaning) boş olmamalı.
#     Kodum: for kelime in yanit["items"]:
#                assert kelime["meaning"] != "", "Her kelimenin anlamı (meaning) boş olmamalı."

# D4) Defterdeki her kelimenin repetitions değeri en az 0 olmalı.
#     (Yön! "en az" -> ?)
#     Kodum: for kelime in defter["items"]:
#                assert kelime["repetitions"] >= 0 , "Defterdeki her kelimenin repetitions değeri en az 0 olmalı"

# D5) body içinde şu dört alanın hepsi olmalı:
#     "accessToken", "refreshToken", "expiresAt", "user"
#     (assertions.py'deki döngünün aynısı. Ezberden değil, anlayarak yaz.)
#     Kodum: for i in body:
#                print(i)

# =====================================================================
# BÖLÜM E — DÖNGÜ + KOŞULLU ASSERT  (4 soru)
# for -> if -> assert  (0 / 4 / 8 boşluk). Hepsi GEÇMELİ.
# =====================================================================

# E1) Her dil için: EĞER kullanılabilirse, wordCount 0'dan büyük olmalı.
#     Kodum: for dil in diller:
#                if dil["isAvailable"]:
#                    assert dil["wordCount"] > 0, "Her dil için: EĞER kullanılabilirse, wordCount 0'dan büyük olmalı."

# E2) Her dil için: EĞER kullanılabilir DEĞİLSE, wordCount 0 olmalı.
#     (İpucu: "değilse" -> not ya da is False)
#     Kodum: for dil in diller:
#                if not dil["isAvailable"]:
#                    assert dil["wordCount"] == 0, "Her dil için: EĞER kullanılabilir DEĞİLSE, wordCount 0 olmalı"

# E3) Defterdeki her kelime için: EĞER status "mastered" ise, repetitions en az 5 olmalı.
#     Kodum: for kelime in defter["items"]:
#                if kelime["status"] == "mastered":
#                    assert kelime["repetitions"] >= 5, "Defterdeki her kelime için: EĞER status mastered ise, repetitions en az 5 olmalı."

# E4) Defterdeki her kelime için: EĞER status "new" ise, correctCount ve wrongCount
#     ikisi de 0 olmalı.  (İki parça + and)
#     Kodum:for kelime in defter["items"]:
#               if kelime["status"] == "new":
#                   assert kelime["correctCount"] ==0 and kelime["wrongCount"] ==0, "Defterdeki her kelime için: EĞER status new ise, correctCount ve wrongCount   ikisi de 0 olmalı."


# =====================================================================
# BÖLÜM F — KÖTÜ VERİYLE DENE  (3 soru)
# 1) Kodu çalıştır -> geçmeli
# 2) Kötü veri satırını çalıştır
# 3) AYNI döngüyü tekrar çalıştır -> kalmalı
# 4) Hata mesajını yapıştır ve soruları cevapla
# Her sorudan önce dosyayı yeniden çalıştırıp verileri sıfırla.
# =====================================================================

# F1) D1'deki döngü.
#     Kötü veri:  yanit["items"][3]["level"] = "B2"
#     Hata mesajı: AssertionError: kalmalı
#     Hangi kelimede kaldı? Kaçıncı turda?:
#     5. kelimeye (big) bakıldı mı? Neden?:

# F2) E1'deki döngü.
#     Kötü veri:  diller[2]["isAvailable"] = True
#     Hata mesajı:
#     Neden kaldı?:

# F3) E3'teki döngü.
#     Kötü veri:  defter["items"][1]["repetitions"] = 2
#     Hata mesajı:


# =====================================================================
# BÖLÜM G — BOŞ LİSTE TUZAĞI  (2 soru)
# =====================================================================

# G1) Bu kodu çalıştır:
#         bos = {"items": []}
#         for kelime in bos["items"]:
#             assert kelime["level"] == "A1", "Seviye A1 olmalı"
#     Geçti mi kaldı mı?:
#     Neden? (Döngü kaç kez döndü?):

# G2) G1'deki kodu, liste boşken KALACAK şekilde düzelt.
#     (İpucu: döngüden önce bir assert.)
#     Kodum: assert len(bosYanit["items"]) > 0, "kelime listesi boş olmamalı"
#                for kelime in bosYanit["items"]:
#                    assert kelime["level"] == A1
#     Hata mesajı:


# =====================================================================
# BÖLÜM H — HATA AVI  (4 soru)
# Her kodda en az bir hata var. Hatayı yaz, düzelt, konsolda çalıştır.
# =====================================================================

# H1)  for kelime in yanit["items"]
#          assert kelime["level"] == "A1", "Seviye A1 olmalı"
#     Hata: FOR DÖNGÜSÜNÜN SONUNDA İKİ NOKTA YOK ":" BU YÜZDEN HATA VERDİ
#     Doğrusu: for kelime in yanit["items"]:
#                    assert kelime["level"] == "A1", "Seviye A1 olmalı"

# H2)  for kelime in yanit["items"]:
#          assert yanit["items"]["level"] == "A1", "Seviye A1 olmalı"
#     Hata: kelime["items"] yazmamız yeterli bu şekilde yazılmamış
#     Doğrusu: kelime["items"] yazmamız yeterli

# H3)  for kelime in yanit["items"]:
#          sayac = 0
#          if kelime["isSaved"]:
#              sayac += 1
#      print(sayac)
#     (Çalıştır: 3 yerine ne yazdı? Neden?)
#     Hata: sayaç for döngüsnün dışında yazılmalı
#     Doğrusu: sayac = 0
#              for kelime in yanit["items"]:
#                  if kelime["isSaved"]:
#                      sayac += 1
#              print(sayac)
# H4)  for kelime in yanit["items"]:
#          assert kelime["meaning"], "Kelimenin "meaning" alanı boş olmamalı"
#     Hata: assertte kelime["meaning"] ne olması gerektiğini yazmamışız burda ne istediğimiz belli olmadığından boş olup olmama kontrolü yapmaz
#     Doğrusu: for kelime in yanit["items"]:
#                  assert kelime["meaning"] != "", "Kelimenin "meaning" alanı boş olmamalı"
"""
PRATİK: Ders 5 (if ve karşılaştırmalar) + assert
=================================================

NASIL ÇALIŞILIR?
  1. Bu dosyaya sağ tıkla -> "Run File in Python Console".
     Aşağıdaki HAZIRLIK değişkenleri konsolda hazır olur.
  2. Her soruda cevabını "Cevabım:" satırına yaz, sonra konsolda ÇALIŞTIR.
  3. "Kötü veriyle dene" diyen sorularda, verilen satırı çalıştırıp
     assert'ünü TEKRAR çalıştır. Assert KALMALI. Kalmıyorsa assert'ün yanlış.
  4. Değişkenleri bozarsan dosyayı tekrar çalıştır, her şey sıfırlanır.
  5. Bitince kaydet ve "bitti" yaz.


HATIRLATMA
----------
  ARALIK:  küçük solda, değişken ortada, büyük sağda, işaretler AYNI yönde
           0 <= x <= 1          ✅
           0 >= x <= 1          ❌

  KOŞULLU ASSERT:  "EĞER [durum] ise, [kontrol] doğru olmalı"
           if [durum]:
               assert [kontrol], "mesaj"
     Kontrol listesi:
       - if'teki değişken sorunun "EĞER" kısmında mı geçiyor?
       - assert, sorunun "DOĞRULA" kısmındaki değeri mi kontrol ediyor?
       - Mesaj, assert'ün kontrol ettiği şeyle uyumlu mu?

  SÖZLÜKTEN DEĞER ALMA:  sozluk["anahtar"]   (köşeli parantez, tırnaklı anahtar)
     Önce değeri tek başına al ve konsolda gör, SONRA assert'ün içine koy.
"""
from utils.assertions import assert_status

# =====================================================================
# HAZIRLIK — bu değişkenler konsolda hazır olacak
# =====================================================================
accuracy = 0.85
ease_factor = 2.5
daily_goal = 20
xp = 340
streak = 0
interval_days = 3
status = "learning"
repetitions = 2

dil = {"code": "en", "name": "İngilizce", "isAvailable": True, "wordCount": 7773}
kullanici = {"firstName": "Mert", "dailyGoal": 15, "xp": 120, "level": None, "onboardingCompleted": True}

print("Hazır!")


# =====================================================================
# BÖLÜM A — ARALIK  (5 soru)
# Her biri GEÇMELİ. Sonra "kötü veriyle dene" satırını çalıştırıp
# assert'ünü tekrar çalıştır: KALMALI.
# =====================================================================

# A1) accuracy 0 ile 1 arasında olmalı (0 ve 1 dahil).
#     Cevabım: 0 >= accuracy <= 1 "0.85 için cevap true"
#     Kötü veriyle dene:  accuracy = 1.2   0 >= accuracy <= 1 "1.2 için cevap false"

# A2) daily_goal 1 ile 200 arasında olmalı (ikisi de dahil).
#
#     Cevabım: if daily_goal >= 0:
#                   assert 1 >= daily_goal <= 200, "accuracy 1 ie 200 arasında olmalı"

#     Kötü veriyle dene:  daily_goal = 0
#     if  daily_goal == 0:
#         assert 1 >= daily_goal <= 200, "accuracy 0 olamaz"
#
# A3) ease_factor 1.3 ile 5 arasında olmalı (ikisi de dahil).
#     Cevabım: if ease_factor > 0:
#          assert 1.3 >= ease_factor  =< 5, " ease_factor doğru"

#     Kötü veriyle dene:
#     ease_factor = 0.9
#         if ease_factor =< 0:
#             assert 1.3 >= ease_factor  =< 5, "ease_ factor 1.3Ten küçük olamaz"

#
#
# A4) interval_days 0'dan BÜYÜK ve 365'ten KÜÇÜK olmalı (0 ve 365 DAHİL DEĞİL).
#     (İpucu: "dahil değil" hangi işareti gerektirir?)
#     Cevabım: if interval_days > 0:
#                   assert 0 > interval_days < 365, "interval days 0dan küçük olamaz"
#     Kötü veriyle dene:  interval_days = 0
#          if interval_days =< 0:
#                 assert assert 0 > interval_days < 365, "interval days 0dan küçük olamaz"
#

# A5) Bu satırlardan hangileri GEÇER, hangileri KALIR? Önce tahmin et, sonra çalıştır.
#     (Dosyayı yeniden çalıştırıp değişkenleri sıfırladığından emin ol.)
#                   Tahminim: false     Sonuç: false
#       c) assert 0 >= accuracy <= 1          Tahminim:  true   Sonuç: true
#       d) assert accuracy <= 1 <= 0          Tahminim:  hata verşir    Sonuç: hata verdi
#     Hangi ikisi aynı anlama geliyor?
#     Cevabım:a ve c


# =====================================================================
# BÖLÜM B — CÜMLEYİ KODA ÇEVİR: KOŞULLU ASSERT  (6 soru)
# Önce cümlede "EĞER" kısmının ve "DOĞRULA" kısmının altını çiz,
# sonra if'e ve assert'e yerleştir.
# Hepsi şu anki değerlerle GEÇMELİ; kötü veriyle KALMALI.
# =====================================================================

# B1) EĞER streak 0'dan büyükse, xp de 0'dan büyük olmalı.
#     EĞER kısmı:if streak > 0:
#     DOĞRULA kısmı: assert xp > 0, "xp 0dan büyük olmalı"
#     Cevabım: geçti
#     Kötü veriyle dene:  streak = 5  ve  xp = 0 " AssertionError: xp 0dan büyük olmalı"
#     Bir de şunu dene:   streak = 0  ve  xp = 0   -> neden geçti? Cevabım: çünkü streak 0dan büyükse xğ dee büyük olsun dedik ancak strak 0 oldu xpde 0 olabilir.

# B2) EĞER status "mastered" ise, repetitions en az 5 olmalı.
#     EĞER kısmı: if status ==  "mastered":
#     DOĞRULA kısmı: assert repetitions >= 5, "status mastered ise repetitions en az 5 olmalı"
#     Cevabım: geçti
#     Kötü veriyle dene:  status = "mastered"  ve  repetitions = 2   "AssertionError: status mastered ise repetitions en az 5 olmalı"

# B3) EĞER status "new" ise, repetitions 0 olmalı.
#     Cevabım: if status == "new"
#                  assert repetitions == 0, "EĞER status "new" ise, repetitions 0 olmalı."
#     Kötü veriyle dene:  status = "new"  ve  repetitions = 3

# B4) EĞER dil kullanılabilirse (dil["isAvailable"]), dilin kelime sayısı
#     (dil["wordCount"]) 0'dan büyük olmalı.
#     (Önce dil["isAvailable"] ve dil["wordCount"]'u konsolda tek tek yazıp gör.)
#     Cevabım: if (dil["isAvailable"]):
#                  assert (dil["wordCount"]) > 0 "(dil["wordCount"]) 0 dan büyük olmalı"
#     Kötü veriyle dene:  dil["wordCount"] = 0 , "hata vermesi lazım (dil["wordCount"]) 0 dan büyük olmalı "

# B5) EĞER kullanıcı onboarding'i tamamladıysa (kullanici["onboardingCompleted"]),
#     günlük hedefi (kullanici["dailyGoal"]) None OLMAMALI.
#     Cevabım: if (kullanici["onboardingCompleted"]):
#                  assert (kullanici["dailyGoal"]) != None
#     Kötü veriyle dene:  kullanici["dailyGoal"] = None

# B6) EĞER kullanıcının seviyesi (kullanici["level"]) None DEĞİLSE,
#     seviye "A1", "A2", "B1", "B2", "C1", "C2" listesinden biri olmalı.
#     (İpucu: Ders 2'deki `in`. Şu an level None, yani assert'e hiç girilmemeli.)
#     Cevabım:
#     Kötü veriyle dene:  kullanici["level"] = "Z9"
#     Bir de şunu dene:   kullanici["level"] = "B2"   -> geçmeli


# =====================================================================
# BÖLÜM C — HATA AVI  (4 soru)
# Her kodda bir hata var. Hatayı yaz, düzelt, konsolda dene.
# =====================================================================

# C1) "accuracy 0 ile 1 arasında olmalı"
#         assert 0 >= accuracy >= 1
#     Hata: işaretler yanlış
#     Doğrusu:  assert 0 >= accuracy =< 1

# C2) "EĞER streak 0'dan büyükse, xp 0'dan büyük olmalı"
#         if xp > 0:
#             assert streak > 0, "streak varsa xp olmalı"
#     Hata: if streak > 0: olamlı assertte de xp olmalı yani ikisi yer değiştirmeli
#     Doğrusu: if streak > 0:
#                 assert xp > 0, "streak 0 dan büyükse  xp 0 dan büyük olmalı"

# C3) "EĞER dil kullanılabilirse, kelime sayısı 0'dan büyük olmalı"
#         if dil["isAvailable"]:
#             assert dil("wordCount") > 0, "kelime sayısı 0dan büyük olmalı"
#     Hata: hata mesajı verilmemiş eğer hata verirse assert hatasını görceğiz ama ne olduğunu görmeyeceğiz.
#     Doğrusu: if dil["isAvailable"]:
# #                assert dil("wordCount") > 0, "kelime sayısı 0dan büyük olmalı"

# C4) "EĞER status 'mastered' ise, repetitions en az 5 olmalı"
#         if status = "mastered":
#             assert repetitions >= 5
#     Hata: if bloğunda == olmalı ve hata mesajı verilmeli
#     Doğrusu: if status == "mastered":
# #                assert repetitions >= 5, "EĞER status 'mastered' ise, repetitions en az 5 olmalı"


# =====================================================================
# BÖLÜM D — GECE PEKİŞTİRMESİ (bekleyen 5 satır)
# Her biri için ÖNCE Adım 1: değeri tek başına konsolda al ve gör.
# SONRA Adım 2: aynı ifadeyi assert'ün içine koy. Hepsi GEÇMELİ.
# =====================================================================

# D1) dil'den code'u al -> "en" olduğunu doğrula.
#     Adım 1:dil["code"] == "en"
#     Adım 2: assert dil["code"] == "en", "dil ingilizce olmalı"

# D2) kullanici'dan dailyGoal'u al -> int olduğunu doğrula.
#     Adım 1:type(kullanici["dailyGoal"])
#     Adım 2: assert type(kullanici["dailyGoal"]), "type int değil"

# D3) kullanici'dan level'ı al -> None olduğunu doğrula.
#     Adım 1: kullanici["level"] is None
#     Adım 2: assert kullanici["level"] is None, " yeni başlayanlar için level none olmalı"

# D4) dil'den isAvailable'ı al -> True olduğunu doğrula.
#     Adım 1:dil["isAvailable"] is True
#     Adım 2: assert dil["isAvailable"] is True, "isAvailable true olamlı"

# D5) kullanici'dan xp'yi al -> 100'den büyük olduğunu doğrula.
#     Adım 1: kullanici["xp"] > 100
#     Adım 2: assert kullanici["xp"] > 100, "xp 100den büyük olmalı"

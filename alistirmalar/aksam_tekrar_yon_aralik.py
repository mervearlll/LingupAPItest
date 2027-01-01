"""
AKŞAM TEKRARI: Yön, aralık ve isinstance
========================================

NASIL ÇALIŞILIR?
  1. Bu dosyaya sağ tıkla -> "Run File in Python Console".
  2. Her soruyu yaz, konsolda ÇALIŞTIR ve konsolun GÖSTERDİĞİNİ yaz.
     (Kendi tahminini değil, Python'un cevabını.)
  3. Bitince kaydet ve "bitti" yaz.


ÜÇ KURAL
--------
  1) DEĞİŞKEN HEP BAŞTA. Sayıyı asla sola yazma.
         accuracy >= 0       ✅
         0 >= accuracy       ❌ (bir süre hiç yazma)

  2) İŞARETİ CÜMLEDEKİ KELİME BELİRLER, sayının büyüklüğü değil.
         "en az X"       ->  >= X      (X ve fazlası kabul)
         "en fazla X"    ->  <= X      (X ve azı kabul)
         "X'ten büyük"   ->  >  X      (X kabul DEĞİL)
         "X'ten küçük"   ->  <  X      (X kabul DEĞİL)
     İşaret her zaman önce < ya da >, sonra =  :   >=  <=   (=< ve => YOK)

  3) ARALIK = iki parça + and
         "en az 1.3 ve en fazla 5"
             parça 1:  ease_factor >= 1.3
             parça 2:  ease_factor <= 5
             birleşik: ease_factor >= 1.3 and ease_factor <= 5

     Sayı doğrusu:     1.3                5
                ────────|═════════════════|────────
                  hayır |      kabul      | hayır

  BONUS: type() tipi SÖYLER, isinstance() SORU SORAR.
         Assert'te her zaman isinstance:   assert isinstance(x, int)
"""

# =====================================================================
# HAZIRLIK
# =====================================================================
accuracy = 0.85
daily_goal = 20
xp = 340
interval_days = 3
streak = 0
ease_factor = 2.5
word_count = 7773
total_count = 1063
page = 2
page_size = 3

kullanici = {"firstName": "Mert", "dailyGoal": 15, "xp": 120, "level": None}

print("Hazır!")


# =====================================================================
# BÖLÜM 1 — TÜRKÇE'DEN PYTHON'A  (8 soru, tek parça)
# Değişken başta. Assert yok, sadece karşılaştırma. Konsoldaki sonucu yaz.
# =====================================================================

# 1) accuracy en az 0.5
#    Kodum:
#    Konsoldaki sonuç:

# 2) xp en fazla 1000
#    Kodum:
#    Konsoldaki sonuç:

# 3) word_count 0'dan büyük
#    Kodum:
#    Konsoldaki sonuç:

# 4) streak en az 1
#    Kodum:
#    Konsoldaki sonuç:

# 5) page_size en fazla 50
#    Kodum:
#    Konsoldaki sonuç:

# 6) interval_days 365'ten küçük
#    Kodum:
#    Konsoldaki sonuç:

# 7) daily_goal en az 20
#    (Dikkat: daily_goal tam 20. "En az 20" 20'yi kabul eder mi?)
#    Kodum:
#    Konsoldaki sonuç:

# 8) daily_goal 20'den büyük
#    (7 ile farkı ne? Sonuçlar neden farklı?)
#    Kodum:
#    Konsoldaki sonuç:
#    Fark:


# =====================================================================
# BÖLÜM 2 — ARALIK  (6 soru, iki parça + and)
# Her soruda önce parçaları ayrı yaz, sonra birleştir.
# 1-5 hepsi True çıkmalı. False çıkarsa bir işaret ters.
# =====================================================================

# 9) accuracy en az 0 ve en fazla 1
#    Parça 1:
#    Parça 2:
#    Birleşik:
#    Konsoldaki sonuç:

# 10) daily_goal en az 1 ve en fazla 200
#    Parça 1:
#    Parça 2:
#    Birleşik:
#    Konsoldaki sonuç:

# 11) xp en az 0 ve en fazla 10000
#    Parça 1:
#    Parça 2:
#    Birleşik:
#    Konsoldaki sonuç:

# 12) interval_days 0'dan büyük ve 365'ten küçük
#    Parça 1:
#    Parça 2:
#    Birleşik:
#    Konsoldaki sonuç:

# 13) ease_factor en az 1.3 ve en fazla 5
#    Parça 1:
#    Parça 2:
#    Birleşik:
#    Konsoldaki sonuç:

# 14) page en az 1 ve en fazla 1000
#    Birleşik:
#    Konsoldaki sonuç:


# =====================================================================
# BÖLÜM 3 — ARALIĞI ASSERT'E ÇEVİR VE KÖTÜ VERİYLE DENE  (3 soru)
# 1) Assert'ü yaz, çalıştır -> GEÇMELİ
# 2) "Kötü veri" satırını çalıştır
# 3) AYNI assert'ü tekrar çalıştır -> KALMALI. Hata mesajını yapıştır.
# Sonra dosyayı yeniden çalıştırıp değişkenleri sıfırla.
# =====================================================================

# 15) accuracy en az 0 ve en fazla 1 olmalı. Mesajlı olsun.
#     Assert:
#     Kötü veri:  accuracy = 1.5
#     Kötü veriyle sonuç:

# 16) daily_goal en az 1 ve en fazla 200 olmalı. Mesajlı olsun.
#     Assert:
#     Kötü veri:  daily_goal = 0
#     Kötü veriyle sonuç:

# 17) ease_factor en az 1.3 ve en fazla 5 olmalı. Mesajlı olsun.
#     Assert:
#     Kötü veri:  ease_factor = 7
#     Kötü veriyle sonuç:


# =====================================================================
# BÖLÜM 4 — type() mi isinstance() mi?  (4 soru)
# =====================================================================

# 18) Konsolda çalıştır ve ne gösterdiğini yaz:
#         type(kullanici["dailyGoal"])
#     Sonuç:

# 19) Konsolda çalıştır ve ne gösterdiğini yaz:
#         isinstance(kullanici["dailyGoal"], int)
#     Sonuç:

# 20) kullanici sözlüğündeki xp'nin int olduğunu doğrulayan assert'ü yaz.
#     Mesajlı olsun.
#     Assert:
#     Kötü veri:  kullanici["xp"] = "120"
#     Kötü veriyle sonuç (KALMALI):

# 21) Bu assert neden hiçbir zaman kalmaz? Bir cümleyle açıkla.
#         assert type(kullanici["xp"]), "xp int olmalı"
#     Cevabım:


# =====================================================================
# BÖLÜM 5 — KARIŞIK: SAYFALAMA KURALI  (bonus, 2 soru)
# Words yanıtındaki sayfa bilgileri: page=2, page_size=3, total_count=1063
# =====================================================================

# 22) Şu ana kadar gösterilen kelime sayısı: page * page_size
#     Bu sayı total_count'tan KÜÇÜK mü?  (Küçükse "daha fazla sayfa var" demek.)
#     Kodum:
#     Konsoldaki sonuç:

# 23) page en az 1 olmalı VE page_size en az 1 ve en fazla 100 olmalı.
#     (Üç parça, iki and.)
#     Kodum:
#     Konsoldaki sonuç:

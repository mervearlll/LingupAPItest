#
# ALIŞTIRMA: Koşullu assert + iç içe veri  (G1 ve G2 gibi)
# =========================================================
#
# NASIL ÇALIŞILIR?
#   1. Bu dosyaya sağ tıkla -> "Run File in Python Console".
#   2. Her soruda:
#        a) EĞER ve DOĞRULA kısımlarını yaz (ilk 4 soruda bunlar için yer var).
#        b) Değerleri konsolda TEK TEK al ve gör (Adım 1).
#        c) if + assert'ü yaz ve çalıştır -> GEÇMELİ.
#        d) "Kötü veri" satırını çalıştır, sonra AYNI if + assert'ü TEKRAR çalıştır -> KALMALI.
#           "Sonuç" satırına konsolda çıkan HATA MESAJINI yapıştır.
#        e) Bazı sorularda "if'e girilmez" durumu da var: onu da dene ve nedenini yaz.
#   3. Her sorudan sonra dosyayı yeniden çalıştırıp değişkenleri sıfırla.
#   4. Bitince kaydet ve "bitti" yaz.
#
#
# KALIP
# -----
#   "EĞER [durum] ise, [kontrol] doğru olmalı"
#
#       if [durum]:
#           assert [kontrol], "mesaj"
#
#   Kontrol listesi:
#     [ ] if satırının sonunda : var mı?
#     [ ] assert satırı 4 boşluk içeride mi?
#     [ ] Koşulda == mi var? (= değil)
#     [ ] Değerler doğru yanıttan mı geliyor? (kullanıcı -> giris, kelime -> yanit ...)
#     [ ] Sözlükte ["isim"], listede [numara] mı?
#     [ ] Yön doğru mu? "en az X" -> >= X,  "en fazla X" -> <= X
#     [ ] None / True / False için is mi kullandım?
#     [ ] assert ile mesaj arasında , var mı? Mesajın içinde çift tırnak yok mu?
#
#
# "KÖTÜ VERİYLE DENE" NASIL YAPILIR?  (yeni assert YAZILMAZ)
# ---------------------------------------------------------
#   1) if + assert'ü çalıştır                      -> geçmeli
#   2) Kötü veri satırını çalıştır (bu bir ATAMA)  -> ör. yanit["items"][0]["level"] = "C2"
#   3) AYNI if + assert'ü tekrar çalıştır          -> kalmalı
#   4) Konsolda çıkan hatayı "Sonuç" satırına yapıştır
#
#
# ÇÖZÜLMÜŞ ÖRNEK (G1)
# -------------------
#   Soru: EĞER ikinci dil kullanılabilirse, kelime sayısı 0'dan büyük olmalı.
#
#   EĞER kısmı:    ikinci dil kullanılabilir   -> diller[1]["isAvailable"]
#   DOĞRULA kısmı: kelime sayısı 0'dan büyük   -> diller[1]["wordCount"] > 0
#
#   Adım 1:   diller[1]["isAvailable"]   -> False
#             diller[1]["wordCount"]     -> 0
#
#   if diller[1]["isAvailable"]:
#       assert diller[1]["wordCount"] > 0, "Kullanılabilir dilin kelimesi olmalı"
#
#   Şu an: geçer, çünkü isAvailable False -> if'e girilmez.
#   Kötü veri: diller[1]["isAvailable"] = True   (wordCount hâlâ 0)
#   Sonuç:     AssertionError: Kullanılabilir dilin kelimesi olmalı
#
# # =====================================================================
# # HAZIRLIK
# # =====================================================================
#
# # POST /api/auth/login
# giris = {
#     "accessToken": "eyJhbG...",
#     "user": {
#         "id": "c5c5",
#         "firstName": "Mert",
#         "email": "mert@example.com",
#         "provider": "email",
#         "xp": 40,
#         "streak": 2,
#         "level": "A2",
#         "onboardingCompleted": True,
#         "dailyGoal": 15,
#     },
# }
#
# # GET /api/words
# yanit = {
#     "page": 1,
#     "pageSize": 3,
#     "totalCount": 1063,
#     "hasMore": True,
#     "items": [
#         {"id": 1058, "text": "you", "level": "A1", "isSaved": False, "meaning": "sen, siz"},
#         {"id": 4, "text": "a", "level": "A1", "isSaved": True, "meaning": "bir"},
#         {"id": 77, "text": "go", "level": "A1", "isSaved": False, "meaning": "gitmek"},
#     ],
# }
#
# # GET /api/user-words  (kullanıcının defterindeki kelimeler)
# defter = {
#     "items": [
#         {"id": 11, "text": "run", "status": "learning", "repetitions": 2, "intervalDays": 1, "examples": [{"text": "I run."}]},
#         {"id": 12, "text": "walk", "status": "mastered", "repetitions": 7, "intervalDays": 30, "examples": []},
#         {"id": 13, "text": "jump", "status": "new", "repetitions": 0, "intervalDays": 0, "examples": []},
#     ],
# }
#
# # GET /api/languages  (en dışı LİSTE)
# diller = [
#     {"code": "en", "name": "İngilizce", "isAvailable": True, "wordCount": 7773},
#     {"code": "de", "name": "Almanca", "isAvailable": False, "wordCount": 0},
# ]
#
# print("Hazır! Değişkenler: giris, yanit, defter, diller")
#
#
# # =====================================================================
# # BÖLÜM 1 — YÖNLENDİRMELİ  (4 soru)
# # EĞER ve DOĞRULA kısımlarını kendin ayır.
# # =====================================================================
#
# # 1) EĞER ilk dil kullanılabilirse, kelime sayısı 0'dan büyük olmalı.
# #    (Çözülmüş örneğin aynısı, sadece İLK dil.)
# #    EĞER kısmı: if diller[1]["isAvailable"]:
# #    DOĞRULA kısmı: assert diller[1]["wordCount"] > 0 , "ilk dil kullanılabilirse, kelime sayısı 0'dan büyük olmalı."
# #    if + assert: if diller[0]["isAvailable"]:
# #                      assert diller[0]["wordCount"] > 0 , "ilk dil kullanılabilirse, kelime sayısı 0'dan büyük olmalı."
# #    Şu an geçti mi?: geçti
# #    Kötü veri:  diller[0]["wordCount"] = 0
# #    Sonuç: geçti
#
# # 2) EĞER kullanıcı onboarding'i tamamladıysa, seviyesi None OLMAMALI.
# #    EĞER kısmı: if giris["user"]["onboardingCompleted"] is True:
# #    DOĞRULA kısmı: assert giris["user"][level] is not None, "kullanıcı onboarding'i tamamladıysa, seviyesi None OLMAMALI"
# #    if + assert: if giris["user"]["onboardingCompleted"] is True:
# #                     assert giris["user"]["level"] is not None, "kullanıcı onboarding'i tamamladıysa, seviyesi None OLMAMALI"
# #    Şu an geçti mi?: yes geçti
# #    Kötü veri:  giris["user"]["level"] = None
# #    Sonuç: AssertionError:
#
# # 3) EĞER ilk kelime kaydedilmişse (isSaved), anlamı (meaning) boş olmamalı.
# #    (İpucu: boş metin "" False sayılır. "Boş olmamalı" için sadece değerin kendisi yeter.)
# #    EĞER kısmı: if yanit["items"][0]["isSaved"] is True:
# #    DOĞRULA kısmı: assert yanit["items"][0]["meaning"] != "", "ilk kelime kaydedilmişse (isSaved), anlamı (meaning) boş olmamalı."
# #    if + assert: if yanit["items"][0]["isSaved"] is True :
#   #     assert yanit["items"][0]["meaning"] != "", "ilk kelime kaydedilmişse (isSaved), anlamı (meaning) boş olmamalı."
# #    Şu an assert'e girildi mi? Neden?:
# #    Kötü veri:  yanit["items"][0]["isSaved"] = True  ve  yanit["items"][0]["meaning"] = ""
# #    Sonuç:
#
# # 4) EĞER kullanıcının serisi (streak) 0'dan büyükse, xp'si en az 10 olmalı.
# #    EĞER kısmı: if giris["user"]["streak"] > 0:
# #    DOĞRULA kısmı: assert giris["user"]["xp"] >= 10, "kullanıcının serisi (streak) 0'dan büyükse, xp'si en az 10 olmalı."
# #    if + assert: if giris["user"] ["streak"] >0,
# #                     assert giris["user"] ["xp"] >= 10, "kullanıcının serisi (streak) 0'dan büyükse, xp'si en az 10 olmalı."
# #    Şu an geçti mi?: geçti
# #    Kötü veri:  giris["user"]["xp"] = 5
# #    Sonuç: AssertionError:
# #    Bir de şunu dene: giris["user"]["streak"] = 0  ve  giris["user"]["xp"] = 5
# #    Neden geçti?: çünkü streak 0 dan büyükse xpsi en az 10 olmalı, streak 0 ise bu koşula uymuyor.
#
#
# # =====================================================================
# # BÖLÜM 2 — DEFTER (user-words)  (4 soru)
# # defter["items"] içindeki kelimeler. Önce hangi kelime olduğunu bul:
# #     defter["items"][0]["text"]  -> ? "run"
# #     defter["items"][1]["text"]  -> ? "walk"
# #     defter["items"][2]["text"]  -> ?  "jump"
# # =====================================================================
#
# # 5) EĞER defterdeki ikinci kelimenin status'u "mastered" ise,
# #    repetitions en az 5 olmalı.
# #    if + assert: if defter["items"][1]["status"] == "mastered":
#   #                   assert defter["items"][1]["repetitions"] >= 5, "defterdeki ikinci kelimenin status'u mastered ise,   repetitions en az 5 olmalı"
# #    Şu an geçti mi?: geçti
# #    Kötü veri:  defter["items"][1]["repetitions"] = 3
# #    Sonuç: AssertionError
#
# # 6) EĞER defterdeki üçüncü kelimenin status'u "new" ise,
# #    intervalDays 0 olmalı.
# #    if + assert: if defter["items"][2]["status"] == "new":
# #                     assert defter["items"][2]["intervalDays"] == 0, "defterdeki üçüncü kelimenin status'u "new" ise, intervalDays 0 olmalı."
# #    Şu an geçti mi?: geçti
# #    Kötü veri:  defter["items"][2]["intervalDays"] = 4
# #    Sonuç: AssertionError:
#
# # 7) EĞER defterdeki ilk kelimenin status'u "learning" ise,
# #    intervalDays en az 1 ve en fazla 30 olmalı.  (İki parça + and)
# #    if + assert: if defter["items"][0]["status"] == "learning":
# #                     assert defter["items"][0]"[intervalDays"] >=1 and defter["items"][0]["intervalDays"] <= 30,"defterdeki ilk kelimenin status'u learning ise intervalDays en az 1 ve en fazla 30 olmalı. "
# #    Şu an geçti mi?: yess geçtiii
# #    Kötü veri:  defter["items"][0]["intervalDays"] = 45
# #    Sonuç: AssertionError:
#
# # 8) EĞER defterdeki ilk kelimenin örnek listesi (examples) boş DEĞİLSE,
# #    ilk örneğin text'i boş olmamalı.
# #    (İpucu: üç kat in: defter["items"][0]["examples"][0]["text"])
# #    (Önce: len(defter["items"][0]["examples"]) kaç?)
# #    if + assert: if defter["items"][0]["examples"]  != "" :
# #                     assert defter["items"][0]["examples"][0]["text"] is not "", "defterdeki ilk kelimenin örnek listesi examples boş DEĞİLSE,ilk örneğin text'i boş olmamalı."
# #    Şu an geçti mi?: geçti
# #    Kötü veri:  defter["items"][0]["examples"][0]["text"] = ""
# #    Sonuç: AssertionError:
#
#
# # =====================================================================
# # BÖLÜM 3 — KENDİN KUR  (4 soru)
# # Sadece cümle var. Kontrol listesini kullan.
# # =====================================================================
#
# # 9) EĞER kullanıcının provider'ı "email" ise, e-postası boş olmamalı.
# #    if + assert: if giris["user"]["provider"] == "email" :
# #                     assert giris["user"]["email"] != "", "kullanıcının provider'ı "email" ise, e-postası boş olmamalı."
# #    Kötü veri:  giris["user"]["email"] = ""
# #    Sonuç:AssertionError:
#
# # 10) EĞER kullanıcının seviyesi None değilse, seviye "A1", "A2", "B1", "B2", "C1", "C2"
# #     listesinden biri olmalı.
# #    if + assert: if giris["user"]["level"] is not None: assert giris["user"]["level"] in ["A1", "A2", "B1", "B2", "C1", "C2"], kullanıcının seviyesi None değilse, seviye A1, A2, B1, B2, C1, C2 listesinden biri olmalı."
# #    Kötü veri:  giris["user"]["level"] = "X1"
# #    Sonuç:
# #    Bir de şunu dene: giris["user"]["level"] = None  -> neden geçti?:
#
# # 11) EĞER yanıtta daha fazla sayfa varsa (hasMore), items listesindeki kelime sayısı
# #     pageSize'a EŞİT olmalı.  (İpucu: len(...) == ...)
# #    if + assert:
# #    Şu an geçti mi?:
# #    Kötü veri:  yanit["items"] = yanit["items"][:2]     (listeyi 2 kelimeye düşürür)
# #    Sonuç:
#
# # 12) EĞER kullanıcı onboarding'i tamamladıysa, günlük hedefi (dailyGoal)
# #     en az 1 ve en fazla 200 olmalı.
# #    if + assert:
# #    Kötü veri:  giris["user"]["dailyGoal"] = 0
# #    Sonuç:
#
#
# # =====================================================================
# # BÖLÜM 4 — HATA AVI  (3 soru)
# # Her kodda en az bir hata var. Hatayı bul, düzelt, çalıştır, kötü veriyle dene.
# # =====================================================================
#
# # 13) "EĞER ilk dil kullanılabilirse, kodu boş olmamalı"
# #         if diller["isAvailable"]:
# #             assert diller["code"], "Kullanılabilir dilin kodu olmalı"
# #     Hata:
# #     Doğrusu:
#
# # 14) "EĞER ikinci kelime kaydedilmişse, metni boş olmamalı"
# #         if yanit["items"][1]["isSaved"] == True
# #             assert yanit["items"][1]["text"] "Kaydedilen kelimenin metni olmalı"
# #     Hata:
# #     Doğrusu:
#
# # 15) "EĞER kullanıcının serisi 0'dan büyükse, xp'si en az 10 olmalı"
# #         if giris["user"]["xp"] > 0:
# #             assert giris["user"]["streak"] <= 10, "Serisi olanın XP'si en az 10 olmalı"
# #     Hata:
# #     Doğrusu:

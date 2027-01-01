# =====================================================================
# AKŞAM KARIŞIK TEKRAR — Sözlükler, döngüler, fonksiyonlar,
#                         assert yardımcıları, list comprehension
# =====================================================================
# Nasıl çalışılır?
#   1) Her görevdeki `pass` satırını silip kendi kodunu yaz.
#   2) CEVAPLARA BAKMADAN yaz. Takılırsan görevi atla, sonra dön.
#   3) Dosyayı çalıştır:  python alistirmalar/aksam_karisik_ders7_8.py
#      En altta hangi görevlerin doğru olduğunu görürsün.
#
# Hatırlatma kuralları:
#   - print gösterir, return VERİR.
#   - `in` sözlükte sadece ANAHTARLARA bakar.
#   - Döngüdeki değişken sözlükse karşılaştırmadan önce İÇİNE bak: k["text"]
#   - Döngü değişkenine listedeki TEK elemanın adını ver (for kelime in ...).
#   - Bulunamadı → return None (döngü BİTTİKTEN sonra).
#   - Assert kalıbı: assert gerçek == beklenen, f"...mesaj..."
#   - Liste boşsa döngü hiç dönmez → önce boş olmadığını assert et.
# =====================================================================

# Tüm görevlerde kullanılabilecek örnek veri (değiştirme, istersen print ile incele)
ORNEK_YANIT = {
    "page": 2,
    "pageSize": 4,
    "items": [
        {"id": 21, "text": "apple",  "level": "A1", "isSaved": True,  "examples": 3},
        {"id": 22, "text": "travel", "level": "A2", "isSaved": False, "examples": 0},
        {"id": 23, "text": "honest", "level": "B1", "isSaved": True,  "examples": 1},
        {"id": 24, "text": "bread",  "level": "A1", "isSaved": False, "examples": 2},
    ],
}


# =====================================================================
# BÖLÜM 1 — ISINMA (sözlük ve return)
# =====================================================================

# GÖREV 1
# Bir yanıt alıp sayfa numarasını DÖNDÜRSÜN.
#     sayfa_no(ORNEK_YANIT) -> 2
def sayfa_no(yanit):
    pass


# GÖREV 2
# Bir yanıt alıp İLK kelimenin metnini DÖNDÜRSÜN.
#     ilk_metin(ORNEK_YANIT) -> "apple"
def ilk_metin(yanit):
    assert yanit["items"][0]["text"] == "apple"



# GÖREV 3
# Bir sözlük ve bir anahtar adı alıp, o anahtar sözlükte VAR MI, True/False DÖNDÜRSÜN.
#     alan_var_mi({"page": 1}, "page")  -> True
#     alan_var_mi({"page": 1}, "total") -> False
# (İpucu: tek satır, `in`)
def alan_var_mi(sozluk, anahtar):



# GÖREV 4
# Bir kullanıcı sözlüğü alıp "Ad Soyad" biçiminde tam adı DÖNDÜRSÜN.
#     tam_ad({"firstName": "Merve", "lastName": "Atay"}) -> "Merve Atay"
def tam_ad(kullanici):
    return f" {kullanici["firstName"]}, {kullanici['lastName']} "


# =====================================================================
# BÖLÜM 2 — DÖNGÜLER (biriktirme ve arama)
# =====================================================================

# GÖREV 5
# Bir yanıt alıp, hiç örneği olmayan (examples == 0) kelime SAYISINI DÖNDÜRSÜN.
# Uzun hâliyle yaz: sayaç + for + if.
#     ornegi_olmayan_sayisi(ORNEK_YANIT) -> 1
def ornegi_olmayan_sayisi(yanit):
    sayaç = 0
    for k in yanit["items"]:
        if k["examples"] == 0:
            sayaç =+1
            return sayaç


# GÖREV 6
# Bir yanıt alıp tüm kelimelerin "examples" değerlerinin TOPLAMINI DÖNDÜRSÜN.
#     toplam_ornek(ORNEK_YANIT) -> 6
# (İpucu: sayac += 1 yerine toplam += ...)
def toplam_ornek(yanit):
    topla = 0
    for k in yanit["items"]:
        topla += k["examples"]
        return topla


# GÖREV 7
# Bir yanıt ve bir metin alıp, o metne sahip kelimenin SÖZLÜĞÜNÜ DÖNDÜRSÜN.
# Bulamazsa None.
#     metinle_bul(ORNEK_YANIT, "honest") -> {"id": 23, "text": "honest", ...}
#     metinle_bul(ORNEK_YANIT, "zebra")  -> None
def metinle_bul(yanit, aranan_metin):
    for k in yanit["items"]:
        if k["text"] == aranan_metin:
            return k
    return None


# GÖREV 8
# Bir yanıt alıp, İLK kaydedilmemiş (isSaved False) kelimenin METNİNİ DÖNDÜRSÜN.
# Hiç yoksa None.
#     ilk_kaydedilmemis(ORNEK_YANIT) -> "travel"
#     ilk_kaydedilmemis({"items": [{"text": "a", "isSaved": True}]}) -> None
# (Dikkat: else: return None YAZMA — neden yazmadığımızı hatırla.)
def ilk_kaydedilmemis(yanit):
    for k in yanit["items"]:
        if k["isSaved"] is False:
            return k["text"]
    return None


# =====================================================================
# BÖLÜM 3 — LIST COMPREHENSION (tek satır)
# =====================================================================

# GÖREV 9
# Tüm kelimelerin id'lerini liste olarak DÖNDÜRSÜN. TEK SATIR return.
#     tum_idler(ORNEK_YANIT) -> [21, 22, 23, 24]
def tum_idler(yanit):
    idler = []
    for k in yanit["items"]:
        if k["id"]:
            idler.append(k["id"])
    return idler

def tum_idler(yanit):
    idler = [k["id"] for k in yanit["items"] if k["id"]]
    return idler

# GÖREV 10
# Sadece A1 seviyesindeki kelimelerin METİNLERİNİ DÖNDÜRSÜN. TEK SATIR return.
#     a1_metinleri(ORNEK_YANIT) -> ["apple", "bread"]
def a1_metinleri(yanit):
    metinler = []
    for i in yanit["items"]:
        if i["text"]:
            metinler.append(i["text"])
    return metinler

def a1_metinleri(yanit):
    metinler = [i["text"] for i in yanit["items"] if i["text"]]
    return metinler


# GÖREV 11
# Kaydedilmemiş kelimelerin ID'lerini DÖNDÜRSÜN. TEK SATIR return.
#     kaydedilmemis_idler(ORNEK_YANIT) -> [22, 24]
# (İpucu: `not` ya da `is False`)
def kaydedilmemis_idler(yanit):
    sayac = []
    for k in yanit["items"]:
        if k["isSaved"] is False:
            sayac.append(k["id"])
    return sayac

def kaydedilmemis_idler(yanit):
    sayac = [k["id"] for k in yanit["items"] if k["isSaved"] is False]
    return sayac


# =====================================================================
# BÖLÜM 4 — ASSERT YARDIMCILARI (bir şey döndürmez; geçer ya da kalır)
# =====================================================================

# GÖREV 12
# Bir yanıt ve beklenen sayfa numarasını alıp sayfanın doğru olduğunu assert etsin.
# Mesajda gerçek ve beklenen sayfa yazsın.
#     assert_sayfa(ORNEK_YANIT, 2) -> geçer
#     assert_sayfa(ORNEK_YANIT, 1) -> AssertionError
def assert_sayfa(yanit, beklenen):
    assert yanit["page"] == beklenen, f" sayfa {yanit['page']}, beklenen {beklenen} "


# GÖREV 13
# Bir yanıt alıp:
#   1) items listesinin boş OLMADIĞINI,
#   2) items uzunluğunun pageSize'dan BÜYÜK OLMADIĞINI assert etsin.
#     assert_sayfa_boyutu(ORNEK_YANIT) -> geçer
#     assert_sayfa_boyutu({"pageSize": 4, "items": []}) -> AssertionError (boş)
#     assert_sayfa_boyutu({"pageSize": 1, "items": [{}, {}]}) -> AssertionError (fazla)
# (İpucu: len(...) ve "en fazla" → <=)
def assert_sayfa_boyutu(yanit):
    assert len(yanit["items"]) > 0 and  len(yanit["items"]) <= yanit['pageSize'], "liste boş veya pageSizedan büyük olamaz"



# GÖREV 14
# Bir kelime sözlüğü alıp şu alanların HEPSİNİN olduğunu assert etsin:
#   "id", "text", "level"
# Mesajda eksik alanın adı yazsın.
#     assert_kelime_alanlari({"id": 1, "text": "a", "level": "A1"}) -> geçer
#     assert_kelime_alanlari({"id": 1, "text": "a"}) -> AssertionError
def assert_kelime_alanlari(kelime):
    for i in kelime["items"]:
        if i[""]




# =====================================================================
# BÖLÜM 5 — VARSAYILAN PARAMETRE
# =====================================================================

# GÖREV 15
# Bir isim ve dil kodu alıp "Merve (tr)" biçiminde metin DÖNDÜRSÜN.
# dil verilmezse "tr" olsun.
#     karsila("Merve")       -> "Merve (tr)"
#     karsila("Merve", "en") -> "Merve (en)"
# (İpucu: def satırını da değiştirmen gerekiyor.)
def karsila(isim):
    pass


# =====================================================================
# =====================================================================
#   KONTROL — BU KISMA DOKUNMA
# =====================================================================
# =====================================================================
def _kontrol():
    import copy
    Y = copy.deepcopy(ORNEK_YANIT)

    def donus(fonk, args, beklenen):
        sonuc = fonk(*copy.deepcopy(args))
        arg_metni = ", ".join("ORNEK_YANIT" if a == ORNEK_YANIT else repr(a) for a in args)
        if sonuc != beklenen or type(sonuc) is not type(beklenen):
            return f"{fonk.__name__}({arg_metni}) {beklenen!r} döndürmeliydi, {sonuc!r} döndürdü"
        return None

    def gecmeli(fonk, args):
        try:
            fonk(*copy.deepcopy(args))
        except AssertionError as e:
            return f"{fonk.__name__} burada GEÇMELİYDİ ama kaldı: {e}"
        return None

    def kalmali(fonk, args, aciklama):
        try:
            fonk(*copy.deepcopy(args))
        except AssertionError:
            return None
        return f"{fonk.__name__} {aciklama} durumunda KALMALIYDI ama geçti"

    gorevler = [
        ("sayfa_no", lambda: donus(sayfa_no, [Y], 2)
                     or donus(sayfa_no, [{"page": 7, "items": []}], 7)),
        ("ilk_metin", lambda: donus(ilk_metin, [Y], "apple")
                      or donus(ilk_metin, [{"items": [{"text": "x"}]}], "x")),
        ("alan_var_mi", lambda: donus(alan_var_mi, [{"page": 1}, "page"], True)
                        or donus(alan_var_mi, [{"page": 1}, "total"], False)
                        or donus(alan_var_mi, [{"page": 1}, 1], False)),
        ("tam_ad", lambda: donus(tam_ad, [{"firstName": "Merve", "lastName": "Atay"}], "Merve Atay")
                   or donus(tam_ad, [{"firstName": "Ali", "lastName": "Kaya"}], "Ali Kaya")),
        ("ornegi_olmayan_sayisi", lambda: donus(ornegi_olmayan_sayisi, [Y], 1)
                                  or donus(ornegi_olmayan_sayisi, [{"items": []}], 0)
                                  or donus(ornegi_olmayan_sayisi, [{"items": [{"examples": 0}, {"examples": 0}]}], 2)),
        ("toplam_ornek", lambda: donus(toplam_ornek, [Y], 6)
                         or donus(toplam_ornek, [{"items": []}], 0)),
        ("metinle_bul", lambda: donus(metinle_bul, [Y, "honest"], Y["items"][2])
                        or donus(metinle_bul, [Y, "apple"], Y["items"][0])
                        or (None if metinle_bul(Y, "zebra") is None else "metinle_bul(ORNEK_YANIT, 'zebra') None döndürmeliydi")),
        ("ilk_kaydedilmemis", lambda: donus(ilk_kaydedilmemis, [Y], "travel")
                              or (None if ilk_kaydedilmemis({"items": [{"text": "a", "isSaved": True}]}) is None
                                  else "hiç kaydedilmemiş yoksa None döndürmeliydi")),
        ("tum_idler", lambda: donus(tum_idler, [Y], [21, 22, 23, 24])
                      or donus(tum_idler, [{"items": []}], [])),
        ("a1_metinleri", lambda: donus(a1_metinleri, [Y], ["apple", "bread"])),
        ("kaydedilmemis_idler", lambda: donus(kaydedilmemis_idler, [Y], [22, 24])),
        ("assert_sayfa", lambda: gecmeli(assert_sayfa, [Y, 2])
                         or kalmali(assert_sayfa, [Y, 1], "sayfa 2, beklenen 1")),
        ("assert_sayfa_boyutu", lambda: gecmeli(assert_sayfa_boyutu, [Y])
                                or kalmali(assert_sayfa_boyutu, [{"pageSize": 4, "items": []}], "liste boş")
                                or kalmali(assert_sayfa_boyutu, [{"pageSize": 1, "items": [{}, {}]}], "2 kelime, pageSize 1")),
        ("assert_kelime_alanlari", lambda: gecmeli(assert_kelime_alanlari, [{"id": 1, "text": "a", "level": "A1"}])
                                   or kalmali(assert_kelime_alanlari, [{"id": 1, "text": "a"}], "level eksik")
                                   or kalmali(assert_kelime_alanlari, [{"text": "a", "level": "A1"}], "id eksik")),
        ("karsila", lambda: donus(karsila, ["Merve"], "Merve (tr)")
                    or donus(karsila, ["Merve", "en"], "Merve (en)")),
    ]

    print()
    print("=" * 60)
    print("KONTROL SONUÇLARI")
    print("=" * 60)
    dogru = 0
    for sira, (ad, test) in enumerate(gorevler, start=1):
        try:
            hata = test()
        except Exception as e:
            hata = f"çalışırken {type(e).__name__} hatası verdi: {e}"
        if hata:
            print(f"❌ {sira:2}. {ad}  ->  {hata}")
        else:
            print(f"✅ {sira:2}. {ad}")
            dogru += 1
    print("-" * 60)
    print(f"{dogru} / {len(gorevler)} görev doğru")
    if dogru == len(gorevler):
        print("🎉 Hepsi doğru! Bugünün konuları oturmuş.")


if __name__ == "__main__":
    _kontrol()

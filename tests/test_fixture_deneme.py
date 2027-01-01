import pytest
VERITABANI = []

@pytest.fixture
def kelime():
    print("\n>>> fixture çalıştı, kelime hazırlandı")
    return {"text": "apple", "level": "A1", "isSaved": True}


@pytest.fixture
def kullanici():
    print("\n>>> ilk fixture denemem")
    return {"firstName": "Merve", "dailyGoal": 20, "onboardingCompleted": False}

@pytest.fixture
def kelimeler():
    print("\n>>> kelimeler çalıştı")
    return [
        {"text": "apple",  "level": "A1"},
        {"text": "travel", "level": "A2"},
        {"text": "bread",  "level": "A1"},
    ]
@pytest.fixture
def a1_kelimeler(kelimeler):
    print(">>> a1_kelimeler çalıştı")
    return [k for k in kelimeler if k["level"] == "A1"]

@pytest.fixture
def sepet():
    print("\n>>> HAZIRLIK: sepet dolduruldu")
    yield ["elma"]
    print("\n>>> TEMİZLİK: sepet boşaltıldı")

@pytest.fixture
def alisveris_listesi():
    liste = []
    print("\n>>> HAZIRLIK: boş liste oluşturuldu")
    yield liste
    print(f">>> TEMİZLİK: listede {len(liste)} ürün vardı, siliniyor")
    liste.clear()

@pytest.fixture
def kayitli_kullanici():
    kullanici = {"email": "ali@test.com"}
    VERITABANI.append(kullanici)                   # kayıt ol
    print(f"\n>>> KAYIT: veritabanında {len(VERITABANI)} kullanıcı")
    yield kullanici
    VERITABANI.remove(kullanici)                   # sil
    print(f">>> SİLME: veritabanında {len(VERITABANI)} kullanıcı")


@pytest.fixture
def kullanici_fabrikasi():
    olusturulanlar = []

    def _olustur(email):
        kullanici = {"email": email}
        VERITABANI.append(kullanici)
        olusturulanlar.append(kullanici)
        print(f"\n>>> OLUŞTURULDU: {email}")
        return kullanici

    yield _olustur                          # ← fonksiyonun KENDİSİNİ veriyor

    for k in olusturulanlar:
        VERITABANI.remove(k)
        print(f">>> SİLİNDİ: {k['email']}")


@pytest.fixture
def dil_fabrikasi():
    olusturulanlar = []
    def _olustur(kod):
        dil = {"code": kod}
        olusturulanlar.append(dil)
        print(f"\n📒 defterde {len(olusturulanlar)} dil var")
        return dil

    yield _olustur

    for dil in olusturulanlar:  # 2) temizlik döngüsü
        print(f"🗑️ silindi: {dil['code']}")


def test_iki_dil(dil_fabrikasi):
    ingilizce = dil_fabrikasi("en")
    almanca = dil_fabrikasi("de")
    fransızca = dil_fabrikasi("fr")
    assert ingilizce["code"] == "en", f"kod {ingilizce['code']}"
    assert almanca["code"] == "de", f"kod {almanca['code']}"
    assert fransızca["code"] == "fr", f"kod {fransızca['code']}"


def test_uc_kullanici(kullanici_fabrikasi):
    kullanici_fabrikasi("ali@test.com")
    kullanici_fabrikasi("ayse@test.com")
    kullanici_fabrikasi("mehmet@test.com")

    assert len(VERITABANI) == 3, f"veritabanında {len(VERITABANI)} kişi var"


def test_kullanici_1(kayitli_kullanici):
    assert len(VERITABANI) == 1, f"veritabanında {len(VERITABANI)} kişi var"

def test_kullanici_2(kayitli_kullanici):
    assert len(VERITABANI) == 1, f"veritabanında {len(VERITABANI)} kişi var"


def test_iki_urun_ekle(alisveris_listesi):
    alisveris_listesi.append("süt")
    alisveris_listesi.append("ekmek")
    assert len(alisveris_listesi) == 2, f"alisveris listesinde {len(alisveris_listesi)} ürün var"

def test_sepette_elma(sepet):
    print(">>> TEST çalışıyor")
    assert "armut" in sepet

def test_a1_listesi_iki_kelime(a1_kelimeler):
    assert len(a1_kelimeler) == 2, f"kelime sayısı {len(a1_kelimeler)}"

def test_ilk_kelime_apple(kelimeler):
    assert kelimeler[0]["text"] == "apple"

def test_a1_sayisi(kelimeler):
    a1ler = []
    for k in kelimeler:
        if k["level"] == "A1":
            a1ler.append(k["level"])

def test_a1_sayisi1(kelimeler):
    a1ler = [k["level"] for k in kelimeler if k["level"] == "A1"]
    assert len(a1ler), f"A1 sayısı {len(a1ler)}, beklenen 2"

def test_uc_kelime_var(kelimeler):
    assert len(kelimeler) == 3, f"kelime sayısı {len(kelimeler)}"

def test_seviye(kelime):
    assert kelime["level"] == "A1"

def test_metin(kelime):
    assert kelime["text"] == "apple"

def test_kayitli(kelime):
    assert kelime["isSaved"] is True

def test_onboarding_bitmemis(kullanici):
    assert kullanici["onboardingCompleted"] is False

def test_hedef_20(kullanici):
    assert kullanici["dailyGoal"] == 20
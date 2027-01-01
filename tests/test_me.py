# D modülü — GET /api/me testleri
# Çalıştırmak için terminalde:
#     pytest tests/test_me.py -s
# (-s → print çıktılarını gösterir)


# ---------------------------------------------------------------
# ADIM 1 — İçine bak (print ile)
# Bu test bir şey kontrol etmiyor, sadece verileri ekrana yazıyor.
# ---------------------------------------------------------------

import pytest


@pytest.fixture
def kullanici(user_factory):
    return user_factory()


@pytest.fixture
def token(kullanici):
    return kullanici["auth"]["accessToken"]



def test_bak(client, user_factory):
    user = user_factory()
    print("\nUSER:", user)

    resp = client.get_me(user["auth"]["accessToken"])
    print("STATUS:", resp.status)
    print("BODY:", resp.json())


# ---------------------------------------------------------------
# ADIM 2 — İlk gerçek test: gönderdiğim email geri geliyor mu?
# ---------------------------------------------------------------
def test_me_email_dogru(client, kullanici, token):
    resp = client.get_me(token)
    assert resp.status == 200, f"durum kodu {resp.status}"
    gelen = resp.json()["email"]
    gonderilen = kullanici["payload"]["email"]
    assert gelen == gonderilen, f"gelen {gelen}, gönderilen {gonderilen}"


# ---------------------------------------------------------------
# ADIM 3 — SIRA SENDE: gönderdiğim firstName geri geliyor mu?
# Aşağıdaki iki satırdaki None yerine doğru ifadeyi yaz.
# (İpucu: email testinde "email" yazan yerlere ne yazarsın?)
# ---------------------------------------------------------------
def test_me_ad_dogru(client, kullanici, token):
    resp = client.get_me(token)
    assert resp.status == 200, f"durum kodu {resp.status}"
    gonderilen = kullanici["payload"]["firstName"] # ← burayı değiştir
    gelen = resp.json()["firstName"]       # ← burayı değiştir
    assert gelen == gonderilen, f"gelen {gelen}, gönderilen {gonderilen}"
    assert gelen is not None, "None'ları değiştirmeyi unutma :)"

def test_me_zorunlu_alanlar(client, token, kullanici):
    resp = client.get_me(token)
    assert resp.status == 200, f"durum kodu {resp.status}"
    for k in ["id", "email", "firstName", "lastName", "dailyGoal","xp", "streak", "onboardingCompleted", "telefon"]:
        assert k in resp.json() , f"hata {k} değeri yok"


beklenenler = {"dailyGoal": 20, "xp": 0, "streak": 0, "onboardingCompleted": False}
def test_yeni_kullanici_varsayilanlari(client, kullanici, token):
    resp = client.get_me(token)
    assert resp.status == 200, f"durum kodu {resp.status}"
    for alan, deger in beklenenler.items():
        return alan, deger
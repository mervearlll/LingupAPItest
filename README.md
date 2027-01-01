# LingUp API Test Otomasyonu

Python + Pytest + Playwright (`APIRequestContext`) ile LingUp API testleri.
Swagger: https://lingupapi.codeflight.com.tr/swagger/index.html

## Kurulum

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

> Sadece API testi yapıldığı için `playwright install` (tarayıcı indirme) gerekmez.
>
> **Not:** `.venv` zaten varsa (ör. editör oluşturduysa) ilk satırı atlayın. Ortam aktifken
> `python -m venv .venv` tekrar çalıştırılırsa Windows'ta `Permission denied ... python.exe`
> hatası alınır. Sıfırdan kurmak için: `deactivate` → `.venv` klasörünü sil → komutları tekrar çalıştır.

## Çalıştırma

```bash
pytest                                  # tüm testler
pytest -m auth                          # sadece Auth modülü
pytest -m negative                      # sadece negatif senaryolar
pytest -k b10                           # case numarasına göre (ör. B10)
pytest --html=reports/report.html --self-contained-html   # HTML rapor
```

Farklı ortam için: `set BASE_URL=https://...` (Windows) / `export BASE_URL=...`

## Yapı

```
lingupapi-test/
├── pytest.ini              # marker'lar, ayarlar
├── requirements.txt
├── utils/
│   ├── config.py           # BASE_URL, şifre, timeout
│   ├── api_client.py       # endpoint wrapper'ları (LingUpClient)
│   ├── assertions.py       # ortak doğrulamalar (status, mesaj, AuthResponse şeması)
│   └── data.py             # benzersiz e-posta / payload üretimi
└── tests/
    ├── conftest.py         # Playwright context, client, user_factory (otomatik temizlik)
    └── test_auth.py        # B — Auth (case 3–12)
```

## Test verisi ve temizlik

Her test kendi kullanıcısını `qa_<rastgele>@example.com` ile oluşturur ve test bitince
`DELETE /api/me` ile siler. Canlı veritabanında artık kalmaz.

## Bilinen bulgular

| Case | Bulgu | Durum |
|---|---|---|
| B6 | Boşluk içeren e-posta (`user example@test.com`) kayıt olabiliyor | `xfail` (strict) — düzeltilince test XPASS verip uyarır |
| B11 | Logout sonrası access token süresi dolana kadar (~1 saat) geçerli kalıyor | Stateless JWT için beklenen davranış, test edilmedi |
| B6 | Şifrede sadece uzunluk (min 6) kontrolü var, karmaşıklık kuralı yok | Bilgi |
| B12 | Google girişi sunucuda yapılandırılmamış ("henüz yapılandırılmadı") | Bilgi |

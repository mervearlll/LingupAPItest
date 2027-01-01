import os

# Ortam değişkeniyle değiştirilebilir:  set BASE_URL=https://...  (Windows)
BASE_URL = os.getenv("BASE_URL", "https://lingupapi.codeflight.com.tr").rstrip("/")

# Testlerde kullanılan varsayılan şifre (API kuralı: en az 6 karakter)
DEFAULT_PASSWORD = os.getenv("TEST_PASSWORD", "Test1234!")

# Her istek için zaman aşımı (ms)
REQUEST_TIMEOUT_MS = int(os.getenv("REQUEST_TIMEOUT_MS", "30000"))

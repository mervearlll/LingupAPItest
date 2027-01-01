"""C — Yetkilendirme testleri.

Amaç: API'nin her kapısı kart (token) kontrolü yapıyor mu?
Endpoint listeleri utils/endpoints.py dosyasında tutulur.
"""
import pytest

from utils.assertions import assert_error_message, assert_status
from utils.endpoints import PROTECTED_ENDPOINTS, PUBLIC_ENDPOINTS

pytestmark = pytest.mark.authz

MSG_UNAUTHORIZED = "Oturum geçersiz veya süresi dolmuş. Lütfen tekrar giriş yapın."


# =====================================================================
# C13 — Korumalı endpoint'e token'sız istek -> 401
# =====================================================================
@pytest.mark.negative
@pytest.mark.parametrize(
    "method, path",
    PROTECTED_ENDPOINTS,
    ids=[f"{method} {path}" for method, path in PROTECTED_ENDPOINTS],
)
def test_c13_protected_endpoint_without_token_returns_401(client, method, path):
    resp = client.send(method, path)

    assert_status(resp, 401)
    assert_error_message(resp, MSG_UNAUTHORIZED)

# =====================================================================
# C13b — Açık endpoint'e token'sız istek -> 200
# =====================================================================
@pytest.mark.parametrize(
    "method, path",
     PUBLIC_ENDPOINTS,                                                                          # ① hangi liste?
    ids=[f"{method} {path}" for method, path in PUBLIC_ENDPOINTS],                # ② aynı liste
)
def test_c13b_public_endpoint_without_token_returns_200(client, method, path):     # ③ isim
    resp = client.send(method, path)

    assert_status(resp, 200)                                                        # ④ beklenen kod
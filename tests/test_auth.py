"""B — Auth modülü testleri (case 3–12).

Endpoint'ler: /api/auth/register, login, refresh, logout, google, apple
"""
import pytest

from utils.assertions import assert_auth_response, assert_error_message, assert_status
from utils.config import DEFAULT_PASSWORD
from utils.data import register_payload, unique_email

pytestmark = pytest.mark.auth

MSG_DUPLICATE_EMAIL = "Bu e-posta adresiyle kayıtlı bir hesap zaten var."
MSG_INVALID_CREDENTIALS = "E-posta adresi veya şifre hatalı."
MSG_SESSION_EXPIRED = "Oturum süresi doldu. Lütfen tekrar giriş yapın."
MSG_REFRESH_REQUIRED = "Yenileme belirteci zorunludur."


# =====================================================================
# B3 — Geçerli bilgilerle register
# =====================================================================
class TestRegisterSuccess:

    def test_b3_register_returns_tokens_and_user(self, client, cleanup_email):
        payload = register_payload()
        cleanup_email(payload["email"], payload["password"])

        resp = client.register(payload)

        assert_status(resp, 200)
        body = resp.json()
        assert_auth_response(body, email=payload["email"])

        user = body["user"]
        assert user["firstName"] == payload["firstName"]
        assert user["lastName"] == payload["lastName"]
        assert user["provider"] == "email"
        assert user["xp"] == 0
        assert user["streak"] == 0
        assert user["onboardingCompleted"] is False
        assert "password" not in user, "Yanıtta şifre alanı dönmemeli"

    def test_b3_register_access_token_is_usable(self, client, user_factory):
        user = user_factory()
        resp = client.get_me(user["auth"]["accessToken"])

        assert_status(resp, 200)
        assert resp.json()["id"] == user["auth"]["user"]["id"]

    def test_b3_register_without_optional_last_name(self, client, cleanup_email):
        payload = register_payload(lastName=None)
        cleanup_email(payload["email"], payload["password"])

        resp = client.register(payload)

        assert_status(resp, 200)
        assert resp.json()["user"]["lastName"] in ("", None)


# =====================================================================
# B4 — Aynı e-posta ile tekrar register
# =====================================================================
class TestRegisterDuplicate:

    @pytest.mark.negative
    def test_b4_duplicate_email_returns_409(self, client, user_factory):
        user = user_factory()

        resp = client.register(register_payload(email=user["payload"]["email"]))

        assert_status(resp, 409)
        assert_error_message(resp, MSG_DUPLICATE_EMAIL)

    @pytest.mark.negative
    def test_b4_duplicate_email_is_case_insensitive(self, client, user_factory):
        user = user_factory()

        resp = client.register(register_payload(email=user["payload"]["email"].upper()))

        assert_status(resp, 409)
        assert_error_message(resp, MSG_DUPLICATE_EMAIL)


# =====================================================================
# B5 — Zorunlu alan eksik
# =====================================================================
@pytest.mark.negative
class TestRegisterMissingFields:

    @pytest.mark.parametrize(
        "missing_field, expected_message",
        [
            ("email", "E-posta adresi zorunludur."),
            ("firstName", "Ad zorunludur."),
            ("password", "Şifre zorunludur."),
        ],
    )
    def test_b5_missing_required_field_returns_400(self, client, cleanup_email,
                                                   missing_field, expected_message):
        payload = register_payload(**{missing_field: None})
        if "email" in payload:
            cleanup_email(payload["email"], payload.get("password", DEFAULT_PASSWORD))

        resp = client.register(payload)

        assert_status(resp, 400)
        assert_error_message(resp, expected_message)

    @pytest.mark.parametrize("field", ["email", "firstName", "password"])
    def test_b5_blank_required_field_returns_400(self, client, cleanup_email, field):
        payload = register_payload(**{field: "   "})
        cleanup_email(payload["email"], payload["password"])

        resp = client.register(payload)

        assert_status(resp, 400)

    def test_b5_empty_body_returns_400(self, client):
        resp = client.post_raw("/api/auth/register", "")

        assert_status(resp, 400)
        assert_error_message(resp, "İstek gövdesi geçersiz veya eksik.")

    def test_b5_malformed_json_returns_400(self, client):
        resp = client.post_raw("/api/auth/register", '{"email": "a@b.com", ')

        assert_status(resp, 400)


# =====================================================================
# B6 — Geçersiz e-posta / zayıf şifre
# =====================================================================
@pytest.mark.negative
class TestRegisterValidation:

    @pytest.mark.parametrize(
        "bad_email",
        [
            "notanemail",
            "user@",
            "@example.com",
            "user@@example.com",
            pytest.param(
                "user example@test.com",
                marks=pytest.mark.xfail(
                    reason="BULGU: API boşluk içeren e-postayı kabul ediyor (200 dönüyor)", strict=True
                ),
            ),
        ],
    )
    def test_b6_invalid_email_format_returns_400(self, client, cleanup_email, bad_email):
        cleanup_email(bad_email, DEFAULT_PASSWORD)

        resp = client.register(register_payload(email=bad_email))

        assert_status(resp, 400)
        assert_error_message(resp, "Geçerli bir e-posta adresi girin.")

    @pytest.mark.parametrize("short_password", ["1", "12345", "abcde"])
    def test_b6_password_shorter_than_6_returns_400(self, client, cleanup_email, short_password):
        payload = register_payload(password=short_password)
        cleanup_email(payload["email"], short_password)

        resp = client.register(payload)

        assert_status(resp, 400)
        assert_error_message(resp, "Şifre en az 6 karakter olmalıdır.")

    def test_b6_password_with_exactly_6_chars_is_accepted(self, client, cleanup_email):
        """Sınır değer: 6 karakter kabul edilmeli."""
        payload = register_payload(password="abc123")
        cleanup_email(payload["email"], payload["password"])

        resp = client.register(payload)

        assert_status(resp, 200)


# =====================================================================
# B7 — Doğru bilgilerle login
# =====================================================================
class TestLoginSuccess:

    @pytest.mark.smoke
    def test_b7_login_returns_tokens_for_same_user(self, client, user_factory):
        user = user_factory()

        resp = client.login(user["payload"]["email"], user["payload"]["password"])

        assert_status(resp, 200)
        body = resp.json()
        assert_auth_response(body, email=user["payload"]["email"])
        assert body["user"]["id"] == user["auth"]["user"]["id"]

    def test_b7_login_email_is_case_insensitive(self, client, user_factory):
        user = user_factory()

        resp = client.login(user["payload"]["email"].upper(), user["payload"]["password"])

        assert_status(resp, 200)

    def test_b7_each_login_issues_new_tokens(self, client, user_factory):
        user = user_factory()
        first = client.login(user["payload"]["email"], user["payload"]["password"]).json()
        second = client.login(user["payload"]["email"], user["payload"]["password"]).json()

        assert first["accessToken"] != second["accessToken"]
        assert first["refreshToken"] != second["refreshToken"]


# =====================================================================
# B8 — Hatalı login
# =====================================================================
@pytest.mark.negative
class TestLoginFailure:

    def test_b8_wrong_password_returns_401(self, client, user_factory):
        user = user_factory()

        resp = client.login(user["payload"]["email"], "YanlisSifre123!")

        assert_status(resp, 401)
        assert_error_message(resp, MSG_INVALID_CREDENTIALS)

    def test_b8_unknown_user_returns_401(self, client):
        resp = client.login(unique_email("nobody"), DEFAULT_PASSWORD)

        assert_status(resp, 401)
        assert_error_message(resp, MSG_INVALID_CREDENTIALS)

    def test_b8_same_message_for_wrong_password_and_unknown_user(self, client, user_factory):
        """Kullanıcı varlığı ifşa edilmemeli (user enumeration koruması)."""
        user = user_factory()
        wrong_pw = client.login(user["payload"]["email"], "YanlisSifre123!")
        unknown = client.login(unique_email("nobody"), DEFAULT_PASSWORD)

        assert wrong_pw.status == unknown.status
        assert wrong_pw.json()["message"] == unknown.json()["message"]

    def test_b8_password_is_case_sensitive(self, client, user_factory):
        user = user_factory()

        resp = client.login(user["payload"]["email"], user["payload"]["password"].upper())

        assert_status(resp, 401)

    @pytest.mark.parametrize(
        "payload, expected_message",
        [
            ({"email": "someone@example.com"}, "Şifre zorunludur."),
            ({"password": DEFAULT_PASSWORD}, "E-posta adresi zorunludur."),
            ({}, None),
        ],
        ids=["missing_password", "missing_email", "empty_object"],
    )
    def test_b8_missing_fields_returns_400(self, client, payload, expected_message):
        resp = client.login(payload=payload)

        assert_status(resp, 400)
        if expected_message:
            assert_error_message(resp, expected_message)


# =====================================================================
# B9 — Refresh token ile yeni token alma
# =====================================================================
class TestRefreshSuccess:

    def test_b9_refresh_returns_new_token_pair(self, client, user_factory):
        user = user_factory()
        old = user["auth"]

        resp = client.refresh(old["refreshToken"])

        assert_status(resp, 200)
        body = resp.json()
        assert_auth_response(body, email=user["payload"]["email"])
        assert body["accessToken"] != old["accessToken"]
        assert body["refreshToken"] != old["refreshToken"]
        assert body["user"]["id"] == old["user"]["id"]

    def test_b9_refreshed_access_token_is_usable(self, client, user_factory):
        user = user_factory()
        new_access = client.refresh(user["auth"]["refreshToken"]).json()["accessToken"]

        resp = client.get_me(new_access)

        assert_status(resp, 200)
        assert resp.json()["email"].lower() == user["payload"]["email"].lower()


# =====================================================================
# B10 — Geçersiz refresh token
# =====================================================================
@pytest.mark.negative
class TestRefreshFailure:

    @pytest.mark.parametrize("token", ["garbage", "a" * 64, "eyJhbGciOiJIUzI1NiJ9.e30.x"])
    def test_b10_invalid_refresh_token_returns_401(self, client, token):
        resp = client.refresh(token)

        assert_status(resp, 401)
        assert_error_message(resp, MSG_SESSION_EXPIRED)

    def test_b10_missing_refresh_token_returns_400(self, client):
        resp = client.refresh(None)

        assert_status(resp, 400)
        assert_error_message(resp, MSG_REFRESH_REQUIRED)

    def test_b10_refresh_token_is_single_use(self, client, user_factory):
        """Rotation: kullanılmış refresh token ikinci kez çalışmamalı."""
        user = user_factory()
        token = user["auth"]["refreshToken"]
        assert_status(client.refresh(token), 200)

        resp = client.refresh(token)

        assert_status(resp, 401)
        assert_error_message(resp, MSG_SESSION_EXPIRED)

    def test_b10_access_token_cannot_be_used_as_refresh_token(self, client, user_factory):
        user = user_factory()

        resp = client.refresh(user["auth"]["accessToken"])

        assert_status(resp, 401)


# =====================================================================
# B11 — Logout
# =====================================================================
class TestLogout:

    def test_b11_logout_returns_204(self, client, user_factory):
        user = user_factory()

        resp = client.logout(user["auth"]["refreshToken"])

        assert_status(resp, 204)
        assert resp.text() == ""

    def test_b11_refresh_token_invalid_after_logout(self, client, user_factory):
        user = user_factory()
        token = user["auth"]["refreshToken"]
        assert_status(client.logout(token), 204)

        resp = client.refresh(token)

        assert_status(resp, 401)
        assert_error_message(resp, MSG_SESSION_EXPIRED)

    def test_b11_logout_only_revokes_given_session(self, client, user_factory):
        """İki ayrı oturum: birinden çıkış yapmak diğerini etkilememeli."""
        user = user_factory()
        session_a = user["auth"]["refreshToken"]
        session_b = client.login(user["payload"]["email"], user["payload"]["password"]).json()["refreshToken"]

        assert_status(client.logout(session_a), 204)

        assert_status(client.refresh(session_b), 200)

    @pytest.mark.negative
    def test_b11_logout_without_token_returns_400(self, client):
        resp = client.logout(None)

        assert_status(resp, 400)
        assert_error_message(resp, MSG_REFRESH_REQUIRED)

    @pytest.mark.negative
    def test_b11_logout_with_unknown_token_is_idempotent(self, client):
        """Bilinmeyen token ile logout hata vermiyor (idempotent davranış)."""
        resp = client.logout("garbage-token")

        assert_status(resp, 204)


# =====================================================================
# B12 — Google / Apple ile giriş (negatif)
# =====================================================================
@pytest.mark.negative
class TestSocialLogin:

    def test_b12_google_invalid_id_token_is_rejected(self, client):
        resp = client.google_login({"idToken": "invalid-google-token"})

        assert resp.status in (400, 401), f"Beklenen 400/401, gelen {resp.status}"
        assert "accessToken" not in resp.json()

    def test_b12_google_missing_id_token_returns_400(self, client):
        resp = client.google_login({})

        assert_status(resp, 400)
        assert_error_message(resp, "Google kimlik belirteci zorunludur.")

    def test_b12_apple_invalid_identity_token_returns_401(self, client):
        resp = client.apple_login({"identityToken": "invalid-apple-token",
                                   "firstName": "Qa", "lastName": "Test"})

        assert_status(resp, 401)
        assert_error_message(resp, "Apple oturumu doğrulanamadı.")

    def test_b12_apple_missing_identity_token_returns_400(self, client):
        resp = client.apple_login({})

        assert_status(resp, 400)
        assert_error_message(resp, "Apple kimlik belirteci zorunludur.")

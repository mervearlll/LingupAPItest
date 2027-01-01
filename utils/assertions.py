from datetime import datetime, timezone

from playwright.sync_api import APIResponse


def assert_status(response: APIResponse, expected: int):
    """Durum kodu yanlışsa yanıt gövdesini de hata mesajına ekler."""
    assert response.status == expected, (
        f"{response.url} -> beklenen {expected}, gelen {response.status}. Gövde: {response.text()[:500]}"
    )


def assert_error_message(response: APIResponse, expected_message: str):
    body = response.json()
    assert "message" in body, f"Hata yanıtında 'message' alanı yok: {body}"
    assert body["message"] == expected_message, f"Beklenen: {expected_message!r}, gelen: {body['message']!r}"


def parse_iso(value: str) -> datetime:
    # .NET 7 haneli kesir ve 'Z' döndürüyor; Python 6 haneye kadar destekler
    value = value.replace("Z", "+00:00")
    if "." in value:
        head, rest = value.split(".", 1)
        frac, tz = rest[:-6], rest[-6:]
        value = f"{head}.{frac[:6]}{tz}"
    return datetime.fromisoformat(value)


def assert_auth_response(body: dict, email: str | None = None):
    """AuthResponse şemasını ve temel içerik kurallarını doğrular."""
    for key in ("accessToken", "refreshToken", "expiresAt", "user"):
        assert key in body, f"AuthResponse içinde '{key}' yok: {body.keys()}"

    assert isinstance(body["accessToken"], str) and body["accessToken"].count(".") == 2, \
        "accessToken JWT formatında (header.payload.signature) değil"
    assert isinstance(body["refreshToken"], str) and len(body["refreshToken"]) >= 20, \
        "refreshToken boş ya da çok kısa"

    expires_at = parse_iso(body["expiresAt"])
    assert expires_at > datetime.now(timezone.utc), "expiresAt geçmiş bir tarih"

    user = body["user"]
    for key in ("id", "firstName", "email", "provider", "dailyGoal", "xp", "streak", "createdAt"):
        assert key in user, f"user içinde '{key}' yok"
    if email is not None:
        assert user["email"].lower() == email.lower()

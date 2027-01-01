import uuid

from utils.config import DEFAULT_PASSWORD


def unique_email(prefix: str = "qa") -> str:
    """Her çağrıda benzersiz bir test e-postası üretir."""
    return f"{prefix}_{uuid.uuid4().hex[:12]}@example.com"


def register_payload(**overrides) -> dict:
    """Geçerli bir register gövdesi döner; alanlar override edilebilir.

    Bir alanı tamamen çıkarmak için değerini None verin:
        register_payload(password=None)  ->  'password' anahtarı gönderilmez
    """
    payload = {
        "firstName": "Qa",
        "lastName": "Otomasyon",
        "email": unique_email(),
        "password": DEFAULT_PASSWORD,
    }
    payload.update(overrides)
    return {k: v for k, v in payload.items() if v is not None}

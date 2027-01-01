import pytest
from playwright.sync_api import sync_playwright

from utils.api_client import LingUpClient
from utils.config import BASE_URL, REQUEST_TIMEOUT_MS
from utils.data import register_payload


@pytest.fixture(scope="session")
def api_context():
    """Tüm test oturumu boyunca tek bir Playwright APIRequestContext."""
    with sync_playwright() as p:
        ctx = p.request.new_context(
            base_url=BASE_URL,
            extra_http_headers={"Accept": "application/json"},
            timeout=REQUEST_TIMEOUT_MS,
        )
        yield ctx
        ctx.dispose()


@pytest.fixture(scope="session")
def client(api_context) -> LingUpClient:
    return LingUpClient(api_context)


@pytest.fixture
def user_factory(client):
    """Test içinde kullanıcı oluşturur, test bitince hepsini siler (DELETE /api/me).

    Kullanım:
        user = user_factory()                 # register edilmiş kullanıcı
        user["payload"], user["auth"]         # gönderilen gövde / AuthResponse
    """
    created = []

    def _create(**overrides):
        payload = register_payload(**overrides)
        resp = client.register(payload)
        assert resp.status == 200, f"Kullanıcı oluşturulamadı: {resp.status} {resp.text()}"
        user = {"payload": payload, "auth": resp.json()}
        created.append(user)
        return user

    yield _create

    for user in created:
        _cleanup(client, user["payload"]["email"], user["payload"]["password"])


@pytest.fixture
def cleanup_email(client):
    """Register'ı testin kendisi yaptığında, oluşan hesabı silmek için kaydeder."""
    emails = []

    def _register(email, password):
        emails.append((email, password))

    yield _register

    for email, password in emails:
        _cleanup(client, email, password)


def _cleanup(client: LingUpClient, email: str, password: str):
    login = client.login(email, password)
    if login.status == 200:
        client.delete_me(login.json()["accessToken"])

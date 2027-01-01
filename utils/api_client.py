"""Playwright APIRequestContext üzerine ince bir istemci katmanı.

Testler doğrudan URL yazmak yerine bu metotları kullanır; endpoint değişirse
tek yerden güncellenir.
"""
from typing import Optional

from playwright.sync_api import APIRequestContext, APIResponse


class LingUpClient:
    def __init__(self, request: APIRequestContext):
        self.request = request

    # ---------- yardımcılar ----------
    @staticmethod
    def _auth_header(token: Optional[str]) -> dict:
        return {"Authorization": f"Bearer {token}"} if token else {}

    # ---------- Auth ----------
    def register(self, payload: dict) -> APIResponse:
        return self.request.post("/api/auth/register", data=payload)

    def login(self, email: Optional[str] = None, password: Optional[str] = None,
              payload: Optional[dict] = None) -> APIResponse:
        if payload is None:
            payload = {k: v for k, v in {"email": email, "password": password}.items() if v is not None}
        return self.request.post("/api/auth/login", data=payload)

    def refresh(self, refresh_token: Optional[str]) -> APIResponse:
        body = {} if refresh_token is None else {"refreshToken": refresh_token}
        return self.request.post("/api/auth/refresh", data=body)

    def logout(self, refresh_token: Optional[str]) -> APIResponse:
        body = {} if refresh_token is None else {"refreshToken": refresh_token}
        return self.request.post("/api/auth/logout", data=body)

    def google_login(self, payload: dict) -> APIResponse:
        return self.request.post("/api/auth/google", data=payload)

    def apple_login(self, payload: dict) -> APIResponse:
        return self.request.post("/api/auth/apple", data=payload)

    def send(self, method: str, path: str, token: Optional[str] = None,
             headers: Optional[dict] = None) -> APIResponse:
        """Metodu parametre olarak alan genel istek.

        Metodun değişken olduğu testlerde kullanılır (ör. endpoint listesi üzerinde dönen
        yetkilendirme testleri).

            client.send("GET", "/api/me", token=tkn)
            client.send("DELETE", "/api/me")                                   # token'sız
            client.send("GET", "/api/me", headers={"Authorization": "Basic x"})  # ham header
        """
        all_headers = self._auth_header(token)
        if headers:
            all_headers.update(headers)
        return self.request.fetch(path, method=method, headers=all_headers)

    def post_raw(self, path: str, body: str) -> APIResponse:
        """Ham (JSON olmayan / boş) gövde göndermek için."""
        return self.request.post(path, data=body, headers={"Content-Type": "application/json"})

    # ---------- Me ----------
    def get_me(self, token: Optional[str]) -> APIResponse:
        return self.request.get("/api/me", headers=self._auth_header(token))

    def delete_me(self, token: str) -> APIResponse:
        return self.request.delete("/api/me", headers=self._auth_header(token))

    # ---------- Pratik ----------
    def get_health(self) -> APIResponse:
        return self.request.get("/api/health")

    def get_stats(self, token: str) -> APIResponse:
        return self.request.get("/api/stats", headers=self._auth_header(token))

    def get_word(self, word_id: int, token: str) -> APIResponse:
        return self.request.get(f"/api/words/{word_id}", headers=self._auth_header(token))

    def update_me(self, token: str, payload: dict) -> APIResponse:
        return self.request.put("/api/me", headers=self._auth_header(token), data=payload)

    def add_example(self, token: str, user_word_id: int, payload: dict) -> APIResponse:
        return self.request.post(
            f"/api/user-words/{user_word_id}/examples",
            headers=self._auth_header(token),
            data=payload,
        )
    def delete_example(self, token: str, user_word_id: int, example_id: int) -> APIResponse:
        return self.request.delete(
            f"/api/user-words/{user_word_id}/examples/{example_id}",
            headers=self._auth_header(token))
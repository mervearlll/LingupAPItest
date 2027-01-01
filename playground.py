"""Oyun alanı: API yanıtlarını Python Console'da elle kurcalamak için.

Bu bir TEST DEĞİL (adı test_ ile başlamadığı için pytest çalıştırmaz).

Kullanım (PyCharm):
    1. Bu dosyaya sağ tıkla -> "Run File in Python Console"
    2. Alttaki konsolda değişkenler hazır: client, token, resp, body
    3. Soru sor:  type(body)   body.keys()   body["items"][0]
    4. İşin bitince konsola:  bitir()   (test kullanıcısını siler)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from playwright.sync_api import sync_playwright

from utils.api_client import LingUpClient
from utils.config import BASE_URL
from utils.data import register_payload

_pw = sync_playwright().start()
client = LingUpClient(_pw.request.new_context(base_url=BASE_URL))

# Geçici bir test kullanıcısı ve taze token
user = client.register(register_payload()).json()
token = user["accessToken"]

# Kurcalayacağımız istek: İngilizce A1 kelimeler, 2. sayfa, sayfa başına 3 kelime
resp = client.request.get(
    "/api/words",
    params={"lang": "en", "level": "A1", "page": 2, "pageSize": 3},
    headers=client._auth_header(token),
)
body = resp.json()


def bitir():
    """Test kullanıcısını siler ve bağlantıyı kapatır."""
    client.delete_me(token)
    _pw.stop()
    print("Kullanıcı silindi, bağlantı kapatıldı.")


print(f"Hazır! resp.status = {resp.status}")
print("Kullanabileceğin değişkenler: client, token, resp, body")
print("İşin bitince: bitir()")

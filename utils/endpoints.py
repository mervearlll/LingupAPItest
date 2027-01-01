"""API endpoint envanteri.

Yetkilendirme testleri (C modülü) bu listeleri kullanır.
API'ye yeni bir endpoint eklendiğinde buraya bir satır eklemek yeterli:
otomatik olarak ilgili testlerin kapsamına girer.

Her satır bir (metot, adres) ikilisidir.
{id} gibi path parametrelerine örnek değer (1) yazılır: token kontrolü,
kaydın var olup olmadığından ÖNCE yapıldığı için değerin önemi yoktur.
"""

# Token GEREKTİRMEYEN endpoint'ler -> token'sız istekte 200 dönmeli
PUBLIC_ENDPOINTS = [
    ("GET", "/api/health"),
    ("GET", "/api/languages"),
]

# Token GEREKTİREN endpoint'ler -> token'sız istekte 401 dönmeli
PROTECTED_ENDPOINTS = [
    # --- Me ---
    ("GET",    "/api/me"),
    ("PUT",    "/api/me"),
    ("DELETE", "/api/me"),
    ("PUT",    "/api/me/target-language"),
    ("PUT",    "/api/me/level"),
    # --- Words & Topics ---
    ("GET",    "/api/words"),
    ("GET",    "/api/words/daily"),
    ("GET",    "/api/words/1"),
    ("GET",    "/api/topics"),
    # --- Dictionary ---
    ("GET",    "/api/dictionary/lookup"),
    ("GET",    "/api/dictionary/search"),
    # --- UserWords ---
    ("GET",    "/api/user-words"),
    ("POST",   "/api/user-words"),
    ("GET",    "/api/user-words/1"),
    ("PUT",    "/api/user-words/1"),
    ("DELETE", "/api/user-words/1"),
    ("POST",   "/api/user-words/1/examples"),
    ("DELETE", "/api/user-words/1/examples/1"),
    ("POST",   "/api/user-words/1/reset"),
    # --- Learn / Review / Stats ---
    ("GET",    "/api/learn/new"),
    ("POST",   "/api/learn/add"),
    ("GET",    "/api/review/due"),
    ("GET",    "/api/review/practice"),
    ("POST",   "/api/review/1"),
    ("GET",    "/api/stats"),
    # --- Placement ---
    ("POST",   "/api/placement/start"),
    ("POST",   "/api/placement/1/stages/A1"),
    ("POST",   "/api/placement/1/finish"),
    # --- Speech ---
    ("POST",   "/api/speech/compare"),
]

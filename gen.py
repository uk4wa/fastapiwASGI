import hashlib
import base64
import os
import urllib.parse

# 1. Генерация code_verifier (Случайная строка)
# В продакшене это делает JS на фронте
code_verifier = base64.urlsafe_b64encode(os.urandom(32)).decode("utf-8").rstrip("=")

# 2. Генерация code_challenge (S256)
# SHA256 хэш от verifier
code_challenge_hash = hashlib.sha256(code_verifier.encode("ascii")).digest()
# Base64URL кодирование хэша
code_challenge = (
    base64.urlsafe_b64encode(code_challenge_hash).decode("utf-8").rstrip("=")
)

# 3. Параметры вашего Keycloak
KEYCLOAK_URL = "http://localhost:9090/realms/myapp-realm/protocol/openid-connect/auth"
params = {
    "client_id": "myapp-client",
    "redirect_uri": "http://localhost:9090/r",  # Убедитесь, что этот URI добавлен в Keycloak
    "response_type": "code",
    "scope": "openid profile email",
    "state": "dummy-state-123",  # Защита от CSRF
    "code_challenge": code_challenge,  # <--- Добавляем это
    "code_challenge_method": "S256",  # <--- И это (ОБЯЗАТЕЛЬНО S256)
}

# 4. Сборка URL
auth_url = f"{KEYCLOAK_URL}?{urllib.parse.urlencode(params)}"

print("--- СОХРАНИТЕ ЭТОТ VERIFIER (он нужен для получения токена) ---")
print(f"code_verifier: {code_verifier}")
print("\n--- СОХРАНИТЕ ЭТОТ CODE_CHALLENGE (он нужен для получения токена) ---")
print(f"code_challenge: {code_challenge}")
print("\n--- ВАША ССЫЛКА ДЛЯ БРАУЗЕРА ---")
print(auth_url)

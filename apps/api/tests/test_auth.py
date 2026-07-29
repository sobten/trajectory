"""Тесты аутентификации: регистрация, вход, профиль, обновление токена."""

USER = {"email": "owner@example.com", "name": "Владелец", "password": "secret-pass-1"}


def _register(client):
    return client.post("/api/v1/auth/register", json=USER)


def test_register_login_me_refresh_flow(client):
    # Регистрация первого пользователя — выдаёт пару токенов
    response = _register(client)
    assert response.status_code == 201
    tokens = response.json()
    assert tokens["token_type"] == "bearer"
    assert tokens["access_token"]
    assert tokens["refresh_token"]

    # Вход по email и паролю
    response = client.post(
        "/api/v1/auth/login",
        json={"email": USER["email"], "password": USER["password"]},
    )
    assert response.status_code == 200
    tokens = response.json()
    assert tokens["access_token"]
    assert tokens["refresh_token"]

    # Профиль текущего пользователя по access-токену
    response = client.get(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {tokens['access_token']}"},
    )
    assert response.status_code == 200
    me = response.json()
    assert me["email"] == USER["email"]
    assert me["name"] == USER["name"]
    assert me["role"] == "owner"
    assert me["timezone"] == "UTC"
    assert me["is_active"] is True
    assert "password_hash" not in me

    # Новая пара токенов по refresh-токену (refresh ротируется)
    response = client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": tokens["refresh_token"]},
    )
    assert response.status_code == 200
    new_access = response.json()["access_token"]
    assert new_access
    assert response.json()["refresh_token"]

    # Новый access-токен работает
    response = client.get(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {new_access}"},
    )
    assert response.status_code == 200

    # Access-токен нельзя использовать как refresh
    response = client.post(
        "/api/v1/auth/refresh",
        json={"refresh_token": new_access},
    )
    assert response.status_code == 401


def test_second_registration_forbidden(client):
    # Первая регистрация проходит
    assert _register(client).status_code == 201

    # Повторная регистрация запрещена
    response = client.post(
        "/api/v1/auth/register",
        json={"email": "second@example.com", "name": "Второй", "password": "secret-pass-2"},
    )
    assert response.status_code == 403

    # Второй пользователь не может войти — он не создан
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "second@example.com", "password": "secret-pass-2"},
    )
    assert response.status_code == 401


def test_login_wrong_password(client):
    assert _register(client).status_code == 201
    response = client.post(
        "/api/v1/auth/login",
        json={"email": USER["email"], "password": "wrong-password"},
    )
    assert response.status_code == 401


def test_me_without_token(client):
    response = client.get("/api/v1/users/me")
    assert response.status_code == 401

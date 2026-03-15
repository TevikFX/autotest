# tests/api/test_http_verbs.py

def test_get_users(api_client_clean):
    response = api_client_clean.get("/get")
    assert response.status_code == 200


def test_get_bearer(api_client_clean):
    response = api_client_clean.get("/get", headers={"Authorization": "123"})
    assert response.status_code == 200


def test_get_with_params(api_client_clean):
    """Тест с параметрами запроса (query parameters)"""
    response = api_client_clean.get(
        "/get",  # эндпоинт для echo запроса
        params={
            "user": "TTTT",
            "password": "1234"
        }
    )
    assert response.status_code == 200

    # Проверяем, что параметры передались
    response_data = response.json()
    assert response_data["args"]["user"] == "TTTT"
    assert response_data["args"]["password"] == "1234"

def test_get_digest_auth(api_client_clean):
    """Тест с параметрами запроса (query parameters)"""
    response = api_client_clean.get(
        "/get",  # эндпоинт для echo запроса
        params={
            "qop": "EEEE",
            "user": "TTTT",
            "password": "1234"
        }
    )
    assert response.status_code == 200

    # Проверяем, что параметры передались
    response_data = response.json()
    assert response_data["args"]["qop"] == "EEEE"
    assert response_data["args"]["user"] == "TTTT"
    assert response_data["args"]["password"] == "1234"
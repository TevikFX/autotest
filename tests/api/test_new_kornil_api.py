from http.client import responses


def test_get_digest_auth_algorithm(api_client_clean):
    response = api_client_clean.get(
        "/get",
        params={
            "qop": "EEEE",
            "user": "TTTT",
            "password": "1234",
            "algorithm": "MD5, SHA-256, SHA-512"
        }
    )
    assert response.status_code == 200

    response_data = response.json()
    assert response_data["args"]["qop"] == "EEEE"
    assert response_data["args"]["user"] == "TTTT"
    assert response_data["args"]["password"] == "1234"
    assert response_data["args"]["algorithm"] == "MD5, SHA-256, SHA-512"


def test_get_digest_auth_algorithm_stale_after(api_client_clean):
    response = api_client_clean.get("/get",
        params={
            "qop": "EEEE",
            "user": "TTTT",
            "password": "1234",
            "algorithm": "MD5, SHA-256, SHA-512",
            "stale_after": "1"
        }
    )
    assert response.status_code == 200

    response_data = response.json()
    assert response_data["args"]["qop"] == "EEEE"
    assert response_data["args"]["user"] == "TTTT"
    assert response_data["args"]["password"] == "1234"
    assert response_data["args"]["algorithm"] == "MD5, SHA-256, SHA-512"
    assert response_data["args"]["stale_after"] == "1"
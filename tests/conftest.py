import pytest
from dotenv import load_dotenv
import os
from tests.utils.http_client import LoggingSession
from tests.utils.logging_config import api_logger

load_dotenv()


@pytest.fixture(scope="session")
def api_client():
    """HTTP клиент для всех API тестов с логированием"""
    base_url = os.getenv("BASE_URL", "https://reqres.in/api")
    session = LoggingSession(base_url=base_url)

    headers = {"Content-Type": "application/json"}
    api_token = os.getenv("API_TOKEN")
    if api_token:
        headers["Authorization"] = f"Bearer {api_token}"

    session.headers.update(headers)
    return session


@pytest.fixture(scope="function")
def api_client_clean(api_client, request):
    """Чистый клиент для каждого теста"""
    api_client.headers["X-Test-ID"] = request.node.name
    yield api_client
    api_client.headers.pop("X-Test-ID", None)


@pytest.fixture(scope="function", autouse=True)
def test_logger(request):
    """Логирование начала и окончания теста"""
    api_logger.logger.info(f"\n{'#' * 80}")
    api_logger.logger.info(f"🔬 STARTING TEST: {request.node.name}")
    api_logger.logger.info(f"📍 Test file: {request.node.location[0]}")
    api_logger.logger.info(f"{'#' * 80}\n")

    yield

    api_logger.logger.info(f"\n{'#' * 80}")
    api_logger.logger.info(f"✅ FINISHED TEST: {request.node.name}")
    api_logger.logger.info(f"{'#' * 80}\n")
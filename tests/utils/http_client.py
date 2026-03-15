from requests import Session
from urllib.parse import urljoin
from .logging_config import api_logger


class BaseUrlSession(Session):
    """Сессия с поддержкой базового URL"""

    def __init__(self, base_url=None):
        super().__init__()
        self.base_url = base_url

    def request(self, method, url, *args, **kwargs):
        # Если url относительный и base_url указан, объединяем
        if self.base_url and not url.startswith(('http://', 'https://')):
            url = urljoin(self.base_url, url.lstrip('/'))
        return super().request(method, url, *args, **kwargs)


class LoggingSession(BaseUrlSession):
    """Сессия с логированием запросов и ответов"""

    def __init__(self, base_url=None):
        super().__init__(base_url)
        self.logger = api_logger

    def request(self, method, url, *args, **kwargs):
        # Формируем полный URL для логирования
        full_url = url
        if self.base_url and not url.startswith(('http://', 'https://')):
            full_url = urljoin(self.base_url, url.lstrip('/'))

        # Логируем запрос
        self.logger.log_request(
            method=method,
            url=full_url,
            headers=kwargs.get('headers'),
            params=kwargs.get('params'),
            json_body=kwargs.get('json'),
            data=kwargs.get('data'),
            files=kwargs.get('files')
        )

        # Выполняем запрос
        response = super().request(method, url, *args, **kwargs)

        # Логируем ответ
        self.logger.log_response(response)

        return response
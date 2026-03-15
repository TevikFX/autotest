import logging
import json
import curlify
from datetime import datetime
from requests import Session, Response
from typing import Optional


class APILogger:
    """Логгер для API запросов с форматированием"""

    def __init__(self, name: str = "api_tests"):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)

        # Очищаем существующие обработчики, если есть
        if self.logger.handlers:
            self.logger.handlers.clear()

        # Создаем форматтер с цветами для консоли
        console_formatter = logging.Formatter(
            '%(asctime)s [%(levelname)s] %(message)s',
            datefmt='%H:%M:%S'
        )

        # Консольный обработчик
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(console_formatter)
        self.logger.addHandler(console_handler)

        # Файловый обработчик для детального логирования
        file_handler = logging.FileHandler(f'api_tests_{datetime.now().strftime("%Y%m%d")}.log', encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        file_formatter = logging.Formatter(
            '%(asctime)s [%(levelname)s] %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_formatter)
        self.logger.addHandler(file_handler)

    def log_request(self, method: str, url: str, headers: Optional[dict] = None,
                    params: Optional[dict] = None, json_body: Optional[dict] = None,
                    data: Optional[dict] = None, files: Optional[dict] = None):
        """Логирование запроса"""
        self.logger.info(f"\n{'=' * 80}")
        self.logger.info(f"🚀 REQUEST: {method} {url}")

        if headers:
            # Маскируем чувствительные данные
            safe_headers = self._mask_sensitive_data(headers.copy())
            self.logger.debug(f"Headers: {json.dumps(safe_headers, indent=2, ensure_ascii=False)}")

        if params:
            self.logger.info(f"Query params: {json.dumps(params, indent=2, ensure_ascii=False)}")

        if json_body:
            self.logger.info(f"JSON Body: {json.dumps(json_body, indent=2, ensure_ascii=False)}")
        elif data:
            self.logger.info(f"Form data: {data}")
        elif files:
            self.logger.info(f"Files: {list(files.keys())}")

    def log_response(self, response: Response):
        """Логирование ответа"""
        self.logger.info(f"\n📥 RESPONSE: {response.status_code} {response.reason}")

        # Пытаемся получить curl команду
        try:
            curl_command = curlify.to_curl(response.request)
            self.logger.debug(f"Curl: {curl_command}")
        except:
            pass

        self.logger.info(f"Time: {response.elapsed.total_seconds():.3f}s")
        self.logger.info(f"Headers: {json.dumps(dict(response.headers), indent=2, ensure_ascii=False)}")

        # Логируем тело ответа
        try:
            if response.content:
                if response.headers.get('content-type', '').startswith('application/json'):
                    # Если JSON ответ
                    response_json = response.json()
                    self.logger.info(f"Body: {json.dumps(response_json, indent=2, ensure_ascii=False)}")
                else:
                    # Если другой тип контента
                    self.logger.info(f"Body (preview): {response.text[:500]}")
            else:
                self.logger.info("Body: <empty>")
        except Exception as e:
            self.logger.warning(f"Could not parse response body: {e}")

        self.logger.info(f"{'=' * 80}\n")

    def _mask_sensitive_data(self, data: dict) -> dict:
        """Маскировка чувствительных данных в заголовках"""
        sensitive_headers = ['authorization', 'cookie', 'x-api-key', 'token']
        for header in sensitive_headers:
            if header in data or header.lower() in data:
                data[header] = '***MASKED***'
        return data


# Создаем глобальный экземпляр логгера
api_logger = APILogger()
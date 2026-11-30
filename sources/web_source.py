import html
import re
from urllib.parse import urlparse

import requests

from sources.base import BaseSource
from exceptions.web_source_error import WebSourceError

HIDDEN_BLOCKS = re.compile(
    r"<(script|style)\b.*?</\1\s*>", re.IGNORECASE | re.DOTALL
)
TAGS = re.compile(r"<[^<>]*>")


def html_to_text(page: str) -> str:
    """Убирает скрипты, стили и теги, чтобы не искать номера в разметке."""
    page = HIDDEN_BLOCKS.sub("\n", page)
    page = TAGS.sub("\n", page)
    return html.unescape(page)


class WebSource(BaseSource):
    """Источник текста из веб-страницы."""

    def __init__(self, url: str):
        self.url = url

    def read(self) -> str:
        """Получает текст веб-страницы."""

        try:
            parsed_url = urlparse(self.url)
        except ValueError as error:
            raise WebSourceError("Некорректный URL") from error

        if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
            raise WebSourceError("Некорректный URL")

        try:
            response = requests.get(self.url, timeout=10)
            response.raise_for_status()

            # Если сервер не указал кодировку, определяем её по содержимому
            content_type = response.headers.get("Content-Type", "")
            if "charset" not in str(content_type).lower():
                response.encoding = response.apparent_encoding

            return html_to_text(response.text)

        except requests.RequestException as error:
            raise WebSourceError(
                f"Не удалось получить страницу: {error}"
            ) from error

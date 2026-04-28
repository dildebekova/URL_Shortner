from repository import URLRepository
from encoder import Base62Encoder
from urllib.parse import urlparse
import threading


def is_valid_url(url: str) -> bool:
    parsed = urlparse(url)
    return all([parsed.scheme, parsed.netloc])


class URLShortenerService:
    def __init__(self, conn):
        self.repo = URLRepository(conn)
        self.counter = 0
        self.lock = threading.Lock()

    def generate_code(self):
        with self.lock:
            self.counter += 1
            return Base62Encoder.encode(self.counter)

    def shorten(self, url: str, custom_code=None) -> str:
        if not is_valid_url(url):
            raise ValueError("Invalid URL")

        if custom_code:
            if self.repo.get_by_code(custom_code):
                raise ValueError("Custom code already exists")
            self.repo.save(custom_code, url)
            return custom_code

        existing = self.repo.get_by_url(url)
        if existing:
            return existing

        code = self.generate_code()
        self.repo.save(code, url)
        return code

    def resolve(self, code: str):
        return self.repo.get_by_code(code)

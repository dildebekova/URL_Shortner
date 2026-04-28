import threading


class URLRepository:
    def __init__(self, conn):
        self.conn = conn
        self.lock = threading.RLock()

    def save(self, code, url):
        with self.lock:
            cursor = self.conn.cursor()
            cursor.execute(
                "INSERT INTO urls (code, url) VALUES (?, ?)",
                (code, url)
            )
            self.conn.commit()

    def get_by_code(self, code):
        cursor = self.conn.cursor()
        cursor.execute("SELECT url FROM urls WHERE code=?", (code,))
        row = cursor.fetchone()
        return row[0] if row else None

    def get_by_url(self, url):
        cursor = self.conn.cursor()
        cursor.execute("SELECT code FROM urls WHERE url=?", (url,))
        row = cursor.fetchone()
        return row[0] if row else None

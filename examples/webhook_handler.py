"""Webhook intake for a voice agent: verify, store once, answer fast.

Standard library only. Run `python webhook_handler.py` for the tests, or
`WEBHOOK_SECRET=... python webhook_handler.py serve` to listen on port 8080.

The signature scheme is generic: header "X-Signature: t=<unix seconds>,v1=<hex>",
where the hex is HMAC-SHA256 over b"<t>." + raw body. Replace `verify` with your
vendor's documented scheme before real use.
"""
import hashlib
import hmac
import json
import os
import sqlite3
import sys
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

MAX_AGE_SECONDS = 300


def sign(secret: str, body: bytes, timestamp: int) -> str:
    digest = hmac.new(secret.encode(), f"{timestamp}.".encode() + body, hashlib.sha256)
    return f"t={timestamp},v1={digest.hexdigest()}"


def verify(secret: str, body: bytes, header: str, now: float) -> bool:
    """True only for a valid signature on a recent request. Uses the raw bytes."""
    try:
        parts = dict(p.split("=", 1) for p in header.split(","))
        timestamp = int(parts["t"])
    except (ValueError, KeyError):
        return False
    if abs(now - timestamp) > MAX_AGE_SECONDS:
        return False
    return hmac.compare_digest(sign(secret, body, timestamp).encode(), header.encode())


def open_store(path: str = ":memory:") -> sqlite3.Connection:
    db = sqlite3.connect(path)
    db.execute(
        "CREATE TABLE IF NOT EXISTS events ("
        "event_key TEXT PRIMARY KEY, body TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'queued')"
    )
    return db


def store_once(db: sqlite3.Connection, event: dict) -> bool:
    """Insert the event. False means it was already there.

    The primary key decides, not a prior SELECT, so two copies arriving
    together cannot both be accepted.
    """
    key = f"{event['event']}:{event['call_id']}"
    with db:
        cur = db.execute(
            "INSERT OR IGNORE INTO events (event_key, body) VALUES (?, ?)", (key, json.dumps(event))
        )
    return cur.rowcount == 1


def handle(db, secret: str, body: bytes, header: str, now: float) -> tuple[int, str]:
    if not verify(secret, body, header, now):
        return 401, "bad signature"
    try:
        event = json.loads(body)
        fresh = store_once(db, event)
    except (ValueError, KeyError, TypeError):
        return 400, "bad payload"
    # Calendar, CRM and SMS work belongs in a separate worker that reads 'queued' rows.
    return 200, "stored" if fresh else "duplicate"


def serve() -> None:
    secret = os.environ["WEBHOOK_SECRET"]
    db = open_store("events.db")

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            code, text = handle(db, secret, body, self.headers.get("X-Signature", ""), time.time())
            self.send_response(code)
            self.end_headers()
            self.wfile.write(text.encode())

    HTTPServer(("127.0.0.1", 8080), Handler).serve_forever()


def test() -> None:
    db, secret, now = open_store(), "test-secret", 1_800_000_000
    body = b'{"event": "call_ended", "call_id": "c_1042"}'
    good = sign(secret, body, now)
    assert handle(db, secret, body, good, now) == (200, "stored")
    assert handle(db, secret, body, good, now) == (200, "duplicate")
    assert handle(db, secret, body + b" ", good, now)[0] == 401, "changed body"
    assert handle(db, secret, body, good, now + 301)[0] == 401, "old request"
    assert handle(db, secret, body, "", now)[0] == 401, "missing header"
    empty = b"{}"
    assert handle(db, secret, empty, sign(secret, empty, now), now)[0] == 400
    assert db.execute("SELECT COUNT(*) FROM events").fetchone()[0] == 1
    print("All webhook tests passed.")


if __name__ == "__main__":
    serve() if sys.argv[1:] == ["serve"] else test()

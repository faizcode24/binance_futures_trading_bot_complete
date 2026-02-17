import hmac
import hashlib
import time
import urllib.parse

def generate_signature(secret_key: str, params: dict) -> str:
    query_string = urllib.parse.urlencode(params)
    return hmac.new(
        secret_key.encode("utf-8"),
        query_string.encode("utf-8"),
        hashlib.sha256
    ).hexdigest()

def get_timestamp():
    return int(time.time() * 1000)

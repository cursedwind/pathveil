def normalize_url(url: str) -> str:
    return url.rstrip("/")

def format_result(status: int, size: int, url: str) -> str:
    return f"[{status}] ({size}B) {url}"
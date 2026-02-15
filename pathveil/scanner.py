import requests

IMPORTANT_STATUS_CODES = {200, 301, 302, 403, 401}

def scan_directory(base_url: str, wordlist: list[str], timeout: int = 5):
    base_url = base_url.rstrip("/")

    for path in wordlist:
        path = path.strip()
        if not path:
            continue

        full_url = f"{base_url}/{path}"

        try:
            response = requests.get(full_url, timeout=timeout)

            if response.status_code in IMPORTANT_STATUS_CODES:
                size = len(response.content)
                print(f"[{response.status_code}] ({size}B) {full_url}")

        except requests.RequestException:
            continue
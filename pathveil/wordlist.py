from typing import Generator


def stream_wordlist(filename: str) -> Generator[str, None, None]:
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            clean = line.strip()

            if not clean:
                continue  

            if clean.startswith("#"):
                continue  

            yield clean
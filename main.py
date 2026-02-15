import argparse
import sys

from pathveil.scanner import scan_directory
from pathveil.wordlist import stream_wordlist


BANNER = r"""

             _   _              _ _ 
            | | | |            (_) |
 _ __   __ _| |_| |____   _____ _| |
| '_ \ / _` | __| '_ \ \ / / _ \ | |
| |_) | (_| | |_| | | \ V /  __/ | |
| .__/ \__,_|\__|_| |_|\_/ \___|_|_|
| |                                 
|_|                                 
             pathveil v1.0
"""


def main():
    parser = argparse.ArgumentParser(
        prog="pathveil",
        description="Directory Brute Force Tool"
    )

    parser.add_argument(
        "-u", "--url",
        required=True,
        help="Target URL (e.g. https://example.com)"
    )

    parser.add_argument(
        "-w", "--wordlist",
        required=True,
        help="Path to wordlist file"
    )

    parser.add_argument(
        "-t", "--timeout",
        type=int,
        default=5,
        help="Request timeout in seconds (default: 5)"
    )

    args = parser.parse_args()

    print(BANNER)
    print(f"[+] Target: {args.url}")
    print(f"[+] Wordlist: {args.wordlist}")
    print(f"[+] Timeout: {args.timeout}s\n")

    try:
        words = stream_wordlist(args.wordlist)
        scan_directory(args.url, words, timeout=args.timeout)
    except KeyboardInterrupt:
        print("\n[!] Scan interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"[!] Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
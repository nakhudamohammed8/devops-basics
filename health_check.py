"""Check if a local web server is responding."""
import urllib.request
from urllib.error import URLError


def is_healthy(status_code):
    return status_code == 200


if __name__ == "__main__":
    url = "http://127.0.0.1:8000"
    try:
        with urllib.request.urlopen(url, timeout=3) as response:
            status = response.status
        if is_healthy(status):
            print("Service is available.")
            raise SystemExit(0)
    except (URLError, TimeoutError):
        pass

    print("Service is unavailable.")
    raise SystemExit(1)

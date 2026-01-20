from __future__ import annotations

import requests

URL = 'https://jsonplaceholder.typicode.com/todos/1'

def main() -> int:
    resp = requests.get(URL, timeout=3)
    resp.raise_for_status()
    
    data = resp.json()
    print(f"Response JSON: {data}")

    return 0

if __name__ == '__main__':
    raise SystemExit(main())
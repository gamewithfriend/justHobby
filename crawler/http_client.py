import requests
from config.settings import HEADERS, TIMEOUT

def get(url):
    res = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
    res.raise_for_status()
    return res.text

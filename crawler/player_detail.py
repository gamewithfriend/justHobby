from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time


def fetch_player_detail(url):
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get(url)
    time.sleep(3)

    html = driver.page_source
    driver.quit()

    with open("debug_record.html", "w", encoding="utf-8") as f:
        f.write(html)

    soup = BeautifulSoup(html, "html.parser")

    players_stats = []

    tables = soup.select("table")
    print("총 table 수:", len(tables))

    for table in tables:
        rows = table.select("tbody tr")

        for row in rows:
            th = row.select_one("th")
            tds = row.select("td")

            if not th or len(tds) < 6:
                continue

            name = th.get_text(strip=True)

            players_stats.append({
                "name": name,
                "games": 1,
                "points": safe_int(tds[0].text),
                "attack_success_rate": parse_fraction_rate(tds[1].text),
                "serve_points": safe_int(tds[3].text),
                "block_points": safe_int(tds[4].text),
                "receive_success_rate": parse_percent(tds[-1].text),
            })

    print("players parsed:", len(players_stats))
    return players_stats


def parse_percent(text):
    text = text.replace('%', '').strip()

    if not text or text == '-':
        return None

    try:
        return float(text)
    except ValueError:
        return None


def safe_int(text):
    text = text.strip()
    return int(text) if text.isdigit() else 0


def parse_fraction_rate(text):
    text = text.strip()
    if '/' not in text:
        return None

    try:
        success, total = text.split('/')
        success = int(success)
        total = int(total)
        return round(success / total * 100, 2) if total > 0 else None
    except:
        return None

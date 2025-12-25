from bs4 import BeautifulSoup
from config.selectors import PLAYER_NAME, RECORD_ROWS

def parse_player_detail(html):
    soup = BeautifulSoup(html, "html.parser")

    data = {
        "name": soup.select_one(PLAYER_NAME).text.strip()
    }

    for row in soup.select(RECORD_ROWS):
        th, td = row.find("th"), row.find("td")
        if th and td:
            data[th.text.strip()] = td.text.strip()

    return data

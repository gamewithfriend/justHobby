import time
from crawler.player_list import fetch_player_list
from crawler.player_detail import fetch_player_detail
from db.mysql import get_connection
from db.player_repository import (
    get_or_create_player,
    upsert_player_season_stats
)
from service.mapper import map_stats
from config.settings import REQUEST_DELAY

SEASON_ID = 1

def main():
    print("MAIN START")

    players = fetch_player_list()
    print("players count:", len(players))

    conn = get_connection()

    for game in players:
        stats_list = fetch_player_detail(game["url"])

        for stats in stats_list:
            player_id = get_or_create_player(conn, stats["name"])

            upsert_player_season_stats(
                conn,
                player_id=player_id,
                season_id=SEASON_ID,
                stats=stats
            )

        time.sleep(REQUEST_DELAY)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    main()

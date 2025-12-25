from db.mysql import get_connection
from db.player_repository import upsert_player_season_stats
from service.mapper import map_stats

def crawl_all_players():
    players = fetch_player_list()
    conn = get_connection()

    for p in players:
        print(f"수집 중: {p['name']}")
        raw = fetch_player_detail(p["url"])
        stats = map_stats(raw)

        upsert_player_season_stats(
            conn,
            player_id=p["id"],
            season_id=1,
            stats=stats
        )

        time.sleep(REQUEST_DELAY)

    conn.commit()
    conn.close()

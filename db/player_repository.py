from db.mysql import get_connection

def get_or_create_player(conn, name):
    with conn.cursor() as cur:
        cur.execute("SELECT id FROM players WHERE name=%s", (name,))
        row = cur.fetchone()

        if row:
            return row["id"]

        cur.execute("INSERT INTO players (name) VALUES (%s)", (name,))
        return cur.lastrowid


def upsert_player_season_stats(conn, player_id, season_id, stats):
    sql = """
    INSERT INTO player_season_stats (
        player_id,
        season_id,
        games,
        points,
        attack_success_rate,
        serve_points,
        block_points,
        receive_success_rate
    ) VALUES (
        %(player_id)s,
        %(season_id)s,
        %(games)s,
        %(points)s,
        %(attack_success_rate)s,
        %(serve_points)s,
        %(block_points)s,
        %(receive_success_rate)s
    )
    ON DUPLICATE KEY UPDATE
        games = VALUES(games),
        points = VALUES(points),
        attack_success_rate = VALUES(attack_success_rate),
        serve_points = VALUES(serve_points),
        block_points = VALUES(block_points),
        receive_success_rate = VALUES(receive_success_rate)
    """

    with conn.cursor() as cur:
        cur.execute(sql, {
            "player_id": player_id,
            "season_id": season_id,
            "games": stats.get("games"),
            "points": stats.get("points"),
            "attack_success_rate": stats.get("attack_success_rate"),
            "serve_points": stats.get("serve_points"),
            "block_points": stats.get("block_points"),
            "receive_success_rate": stats.get("receive_success_rate"),
        })

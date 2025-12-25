def map_stats(raw):
    return {
        "games": raw.get("games"),
        "points": raw.get("points"),
        "attack_success_rate": raw.get("attack_success_rate"),
        "serve_points": raw.get("serve_points"),
        "block_points": raw.get("block_points"),
        "receive_success_rate": raw.get("receive_success_rate"),
    }

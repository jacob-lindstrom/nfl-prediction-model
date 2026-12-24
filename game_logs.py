

def build_rushing_log(pbp):
    rusher_groups = pbp.groupby(["rusher_player_id", "season",
                                         "week", "game_id"])
    agged_season_rushing = rusher_groups.agg(player=("rusher_player_name", "first"),
                            carries=("rushing_yards", "count"),
                            rush_yds=("rushing_yards", "sum")).reset_index()

    return agged_season_rushing
    
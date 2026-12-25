def build_rushing_log(pbp):
    rusher_groups = pbp.groupby(["rusher_player_id", "season",
                                 "week", "game_id"])
    agged_season_rushing = rusher_groups.agg(player=("rusher_player_name", "first"),
                           carries=("rushing_yards", "count"),
                           rush_yds=("rushing_yards", "sum")).reset_index()

    return agged_season_rushing

def build_receiving_log(pbp):
    receiver_groups = pbp.groupby(["receiver_player_id", "season",
                                   "week", "game_id"])
    agged_season_receiving = receiver_groups.agg(player=("receiver_player_name", "first"),
                                                 targets=("pass_attempt", "sum"),
                                                 receptions=("complete_pass", "sum"),
                                                 receiving_yds=("receiving_yards", "sum")).reset_index()

    return agged_season_receiving

def build_passing_log(pbp):
    passer_groups = pbp.groupby(["passer_player_id", "season",
                                     "week", "game_id"])
    agged_season_passing = passer_groups.agg(player=("passer_player_name", "first"),
                                             attempts=("pass_attempt", "sum"),
                                             sacks=("sack", "sum"),
                                             pass_yds=("passing_yards", "sum"),
                                             completions=("complete_pass", "sum")).reset_index()

    agged_season_passing["attempts"] = agged_season_passing["attempts"] - agged_season_passing["sacks"]

    return agged_season_passing    

def build_player_log(pbp):
    rush_log = build_rushing_log(pbp)
    receiver_log = build_receiving_log(pbp)
    pass_log = build_passing_log(pbp)

    rushers = rush_log.rename(columns = {"rusher_player_id": "player_id"})
    passers = pass_log.rename(columns = {"passer_player_id": "player_id"})
    receivers = receiver_log.rename(columns = {"receiver_player_id": "player_id"})

    keys = ["player_id", "player", "season", "week", "game_id"]
    merged = rushers.merge(receivers, on=keys, how="outer")
    final = merged.merge(passers, on=keys, how="outer").fillna(0)

    return final


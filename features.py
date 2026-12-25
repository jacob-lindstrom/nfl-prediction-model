lastThreeAvg = lambda s: s.shift(1).rolling(3).mean()
lastGame = lambda s: s.shift(1)
lastFiveAvg = lambda s: s.shift(1).rolling(5).mean()
seasonAvg = lambda s: s.shift(1).expanding().mean()

def add_features(df, stat):
    grouped = df.groupby(["player_id", "season"])[stat]

    df[f"prev_3_avg_{stat}"] = grouped.transform(lastThreeAvg)
    df[f"last_game_{stat}"] = grouped.transform(lastGame)
    df[f"prev_5_avg_{stat}"] = grouped.transform(lastFiveAvg)
    df[f"season_avg_{stat}"] = grouped.transform(seasonAvg)

    return df

def build_features(player_log):
    df = player_log.sort_values(by=["player_id", "season", "week"])
    stats = ["carries", "rush_yds", "targets", "receptions", "receiving_yds",
             "attempts", "completions", "pass_yds"]
    
    for stat in stats:
        df = add_features(df, stat)

    return df
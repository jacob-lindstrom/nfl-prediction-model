lastThreeAvg = lambda s: s.shift(1).rolling(3).mean()
lastGame = lambda s: s.shift(1)
lastFiveAvg = lambda s: s.shift(1).rolling(5).mean()
seasonAvg = lambda s: s.shift(1).expanding().mean()

def add_features(df, stat, group_col):
    grouped = df.groupby([group_col, "season"])[stat]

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
        df = add_features(df, stat, "player_id")

    return df

def build_team_features(team_log):
    df = team_log.sort_values(by=["team", "season", "week"])
    stats = ["points_for", "points_against", "yards_for", "yards_against"]

    for stat in stats: 
        df = add_features(df, stat, "team")

    return df

def build_game_table(games, team_features):
    feature_cols = ["season_avg_points_for", "season_avg_points_against",
                    "season_avg_yards_for", "season_avg_yards_against",
                    "prev_3_avg_points_for", "prev_3_avg_points_against",
                    "prev_3_avg_yards_for", "prev_3_avg_yards_against"]

    home = team_features[team_features["is_home"] == 1]
    home = home[["game_id"] + feature_cols]
    home = home.add_prefix("home_")
    home = home.rename(columns={"home_game_id": "game_id"})

    away = team_features[team_features["is_home"] == 0]
    away = away[["game_id"] + feature_cols]
    away = away.add_prefix("away_")
    away = away.rename(columns={"away_game_id": "game_id"})

    result = games.merge(home, on="game_id", how="left")
    final = result.merge(away, on="game_id", how="left")

    return final


import pandas as pd

def build_team_log(game, pbp):
    home = game[["game_id", "season", "week", "home_team", "away_team",
                  "home_score", "away_score"]]
    home = home.rename(columns={"home_team": "team",
                                "away_team": "opponent",
                                "home_score": "points_for",
                                "away_score": "points_against"})
    home["is_home"] = 1

    away = game[["game_id", "season", "week", "home_team", "away_team",
                      "home_score", "away_score"]]
    away = away.rename(columns={"home_team": "opponent",
                                    "away_team": "team",
                                    "home_score": "points_against",
                                    "away_score": "points_for"})
    away["is_home"] = 0

    team_log = pd.concat([home, away], ignore_index=True)

    offense = pbp.groupby(["game_id", "posteam"])
    agged_offense = offense.agg(yards_for=("yards_gained", "sum")).reset_index()
    agged_offense = agged_offense.rename(columns = {"posteam": "team"})

    defense = pbp.groupby(["game_id", "defteam"])
    agged_defense = defense.agg(yards_against=("yards_gained", "sum")).reset_index()
    agged_defense = agged_defense.rename(columns = {"defteam": "team"})

    team_log = team_log.merge(agged_defense, on=["game_id", "team"], how="left")
    team_log = team_log.merge(agged_offense, on=["game_id", "team"], how="left")

    return team_log


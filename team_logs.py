import pandas as pd

def build_team_log(game):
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
    return team_log


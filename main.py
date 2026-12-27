from data import load_play_by_play, load_games
from game_logs import build_player_log
from team_logs import build_team_log
from features import build_features, build_team_features, build_game_table

seasons = list(range(2016, 2027))   # 2016 through 2026

# load the data
pbp = load_play_by_play(seasons)
games = load_games(seasons)

# player tables (slow, so turned off while working on the game model)
# player_log = build_player_log(pbp)
# features = build_features(player_log)

# team tables
team_log = build_team_log(games, pbp)
team_features = build_team_features(team_log)

# one row per game, with both teams' averages
game_table = build_game_table(games, team_features)

# check the game table
print(game_table.shape)
one_game = game_table[game_table["game_id"] == "2024_12_PHI_LA"]
print(one_game[["home_team", "away_team", "margin", "total",
                "home_season_avg_points_for", "away_season_avg_points_for"]])
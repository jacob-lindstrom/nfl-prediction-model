from data import load_play_by_play, load_games
from game_logs import build_player_log
from team_logs import build_team_log
from features import build_features, build_team_features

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

# check the team features
print(team_features.shape)
eagles = team_features[(team_features["team"] == "PHI") & (team_features["season"] == 2024)]
print(eagles[["week", "points_for", "last_game_points_for", "prev_3_avg_points_for"]])
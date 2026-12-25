from data import load_play_by_play
from game_logs import build_player_log
from features import build_features

stats_2025 = load_play_by_play([2025])

player_log = build_player_log(stats_2025)

features = build_features(player_log)
allen = features[features["player"] == "J.Allen"]
print(allen[["week", "rush_yds", "last_game_rush_yds", "prev_3_avg_rush_yds"]])



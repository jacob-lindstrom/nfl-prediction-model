from data import load_play_by_play
from game_logs import build_player_log

stats_2025 = load_play_by_play([2025])

player_log = build_player_log(stats_2025)
allen = player_log[player_log["player"] == "J.Allen"]
print(allen[["player", "week", "rush_yds", "pass_yds"]])


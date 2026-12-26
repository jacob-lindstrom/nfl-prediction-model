from data import load_play_by_play
from game_logs import build_player_log
from features import build_features

stats = load_play_by_play(list(range(2016, 2025)))

player_log = build_player_log(stats)

features = build_features(player_log)



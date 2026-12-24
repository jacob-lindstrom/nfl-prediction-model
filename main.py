from data import load_play_by_play
from game_logs import build_rushing_log

stats_2025 = load_play_by_play([2025])
##print(stats_2025.shape)

rushing_log = build_rushing_log(stats_2025)
print(rushing_log.sort_values(by="rush_yds", ascending=False).head())

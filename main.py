from data import load_play_by_play
from game_logs import build_rushing_log, build_receiving_log, build_passing_log

stats_2025 = load_play_by_play([2025])
##print(stats_2025.shape)

rushing_log = build_rushing_log(stats_2025)
print(rushing_log.sort_values(by="rush_yds", ascending=False).head())

receiving_log = build_receiving_log(stats_2025)
print(receiving_log.sort_values(by="receiving_yds", ascending=False).head())

passing_log = build_passing_log(stats_2025)
print(passing_log.sort_values(by="pass_yds", ascending=False).head())
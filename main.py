from data import load_play_by_play, load_games
from game_logs import build_player_log
from features import build_features

seasons = list(range(2016, 2027))

pbp = load_play_by_play(seasons)
games = load_games(seasons)

player_log = build_player_log(pbp)
features = build_features(player_log)

print(games.shape)
print(games[["season", "week", "home_team", "away_team",
             "home_score", "away_score", "spread_line"]].tail(20))



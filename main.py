from data import load_play_by_play, load_games
from game_logs import build_player_log
from features import build_features
from team_logs import build_team_log

seasons = list(range(2016, 2027))

pbp = load_play_by_play(seasons)
games = load_games(seasons)

player_log = build_player_log(pbp)
features = build_features(player_log)

team_log = build_team_log(games)




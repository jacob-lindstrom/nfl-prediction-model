from data import load_play_by_play, load_games
from game_logs import build_player_log
from features import build_features
from team_logs import build_team_log

seasons = list(range(2016, 2027))

pbp = load_play_by_play(seasons)
games = load_games(seasons)

#player_log = build_player_log(pbp)
#features = build_features(player_log)

team_log = build_team_log(games, pbp)
print(games.shape)
print(team_log.shape)

one_game = team_log[team_log["game_id"] == "2024_12_PHI_LA"]
print(one_game[["team", "points_for", "points_against", "yards_for", "yards_against"]])

missing = team_log[(team_log["points_for"].notna()) & (team_log["yards_for"].isna())]
print(missing.shape)
print(missing["team"].unique())



from data import load_play_by_play, load_games
from game_logs import build_player_log
from team_logs import build_team_log
from features import build_features, build_team_features, build_game_table
from model import split_seasons, train_model
from predict import game_predictions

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

# collect the feature columns (they all have "avg" in the name)
feature_cols = []
for col in game_table.columns:
    if "avg" in col:
        feature_cols.append(col)

# split by season
train, val, test = split_seasons(game_table, feature_cols)

# train the models and print their scores
margin_model = train_model(train, val, feature_cols, "margin", "spread_line")
total_model = train_model(train, val, feature_cols, "total", "total_line")

# predict the upcoming games
predictions = game_predictions(game_table, feature_cols, margin_model, total_model)
print(predictions.shape)
print(predictions[["week", "home_team", "away_team", "spread_line", "margin_predictions",
                   "total_line", "total_predictions"]].round(1).to_string())
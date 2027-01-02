import numpy as np

def game_predictions(game_table, feature_cols, margin_model, total_model):
    upcoming = game_table[game_table["margin"].isna()]
    clean = upcoming.dropna(subset=feature_cols)

    X_upcoming = clean[feature_cols]
    
    clean["margin_predictions"] = margin_model.predict(X_upcoming)
    clean["total_predictions"] = total_model.predict(X_upcoming)

    clean["predicted_line"] = make_label(clean["home_team"], clean["away_team"],
                                         clean["margin_predictions"])
    clean["betting_line"] = make_label(clean["home_team"], clean["away_team"], 
                                       clean["spread_line"])

    return clean

def make_label(homeTeam, awayTeam, margins):
    favorite = np.where(margins > 0, homeTeam, awayTeam)

    margins = margins.abs()
    points = (margins * 2).round() / 2

    return (favorite + " by " + points.astype(str))
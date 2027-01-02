

def game_predictions(game_table, feature_cols, margin_model, total_model):
    upcoming = game_table[game_table["margin"].isna()]
    clean = upcoming.dropna(subset=feature_cols)

    X_upcoming = clean[feature_cols]
    
    clean["margin_predictions"] = margin_model.predict(X_upcoming)
    clean["total_predictions"] = total_model.predict(X_upcoming)

    return clean
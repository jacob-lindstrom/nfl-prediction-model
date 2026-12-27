def split_seasons(game_table, feature_cols):
    clean = game_table.dropna(subset=(feature_cols + ["margin"]))

    train = clean[clean["season"] <= 2024]
    val = clean[clean["season"] == 2025]
    test = clean[clean["season"] == 2026]

    return train, val, test

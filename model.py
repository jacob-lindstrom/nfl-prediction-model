from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

def split_seasons(game_table, feature_cols):
    clean = game_table.dropna(subset=(feature_cols + ["margin"]))

    train = clean[clean["season"] <= 2024]
    val = clean[clean["season"] == 2025]
    test = clean[clean["season"] == 2026]

    return train, val, test

def train_model(train, val, feature_cols, target, line_col):
    X_train = train[feature_cols]
    y_train = train[target]

    X_val = val[feature_cols]
    y_val = val[target]

    model = LinearRegression()
    model.fit(X_train, y_train)
    predictions = model.predict(X_val)

    model_error = mean_absolute_error(y_val, predictions)
    baseline = [y_train.mean()] * len(y_val)
    baseline_error  = mean_absolute_error(y_val, baseline)
    line_error = mean_absolute_error(y_val, val[line_col])

    print(target)
    print("Model: ", model_error)
    print("Baseline: ", baseline_error)
    print("Betting line: ", line_error)
    return model
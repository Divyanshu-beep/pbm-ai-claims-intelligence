import pandas as pd
from sklearn.ensemble import IsolationForest


def detect_anomalies(df):
    """
    Identify unusual synthetic claims using Isolation Forest.
    This is a demonstration model, not a production fraud detector.
    """
    df = df.copy()

    features = [
        "days_supply",
        "quantity",
        "claim_amount",
        "reversed_before"
    ]

    X = df[features]

    model = IsolationForest(
        n_estimators=100,
        contamination="auto",
        random_state=42
    )

    df["anomaly_prediction"] = model.fit_predict(X)
    df["anomaly_score"] = model.decision_function(X)

    # -1 means unusual; 1 means normal.
    df["is_anomaly"] = df["anomaly_prediction"] == -1

    return df





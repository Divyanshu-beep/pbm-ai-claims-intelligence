
import numpy as np
import pandas as pd


def generate_claims(n=500, random_state=42):
    """
    Generate synthetic PBM claim-like records for demonstration.
    No real claims data is used.
    """
    rng = np.random.default_rng(random_state)

    df = pd.DataFrame({
        "claim_id": [f"CLM{i:04d}" for i in range(1, n + 1)],
        "days_supply": rng.choice([30, 60, 90], n),
        "quantity": rng.integers(15, 100, n),
        "claim_amount": np.clip(rng.normal(800, 200, n), 100, None),
        "reversed_before": rng.choice([0, 1], n, p=[0.9, 0.1]),
    })

    # Insert three deliberately unusual synthetic records.
    if n >= 3:
        df.loc[0, ["quantity", "claim_amount"]] = [300, 15000]
        df.loc[1, ["quantity", "claim_amount"]] = [250, 12000]
        df.loc[2, ["quantity", "claim_amount"]] = [200, 10000]

    return df


if __name__ == "__main__":
    claims = generate_claims()
    print(claims.head())
    print(f"\nTotal synthetic claims: {len(claims)}")


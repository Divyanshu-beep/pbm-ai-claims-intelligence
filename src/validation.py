import pandas as pd


def validate_claims(df):
    """
    Apply illustrative validation rules to synthetic PBM claims.
    Returns the input DataFrame with rule-check results.
    """
    df = df.copy()

    df["rule_issues"] = ""

    # Quantity must be positive.
    invalid_quantity = df["quantity"] <= 0
    df.loc[invalid_quantity, "rule_issues"] += "Invalid quantity; "

    # Claim amount must be positive.
    invalid_amount = df["claim_amount"] <= 0
    df.loc[invalid_amount, "rule_issues"] += "Invalid claim amount; "

    # Days supply must be 30, 60, or 90 in this demonstration.
    invalid_days = ~df["days_supply"].isin([30, 60, 90])
    df.loc[invalid_days, "rule_issues"] += "Invalid days supply; "

    df["rule_violation"] = df["rule_issues"] != ""

    return df


if __name__ == "__main__":
    from data_generator import generate_claims

    claims = generate_claims()
    validated_claims = validate_claims(claims)

    print(validated_claims[
        ["claim_id", "quantity", "claim_amount",
         "days_supply", "rule_violation", "rule_issues"]
    ].head())

    print("\nTotal rule violations:", validated_claims["rule_violation"].sum())


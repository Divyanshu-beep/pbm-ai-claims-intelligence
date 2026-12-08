import os

def save_report(df, output_dir="outputs"):
    """Save analyzed claims and flagged claims to CSV files."""


    os.makedirs(output_dir, exist_ok=True)

    all_claims_path = os.path.join(output_dir, "analyzed_claims.csv")
    flagged_claims_path = os.path.join(output_dir, "flagged_claims.csv")

    df.to_csv(all_claims_path, index=False)

    flagged_claims = df[df["is_anomaly"] | df["rule_violation"]]
    flagged_claims.to_csv(flagged_claims_path, index=False)

    print("\n--- PBM Claims Analysis Report ---")
    print(f"Total claims analyzed: {len(df)}")
    print(f"Anomalies detected: {df['is_anomaly'].sum()}")
    print(f"Rule violations: {df['rule_violation'].sum()}")
    print(f"Claims flagged for review: {len(flagged_claims)}")
    print(f"\nReports saved in: {output_dir}")



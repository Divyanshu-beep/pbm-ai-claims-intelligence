from src.data_generator import generate_claims
from src.validation import validate_claims
from src.anomaly_detection import detect_anomalies
from src.reporting import save_report


def main():
    print("=" * 45)


    print("PBM AI CLAIMS INTELLIGENCE")
    print("=" * 45)

    # Step 1: Generate synthetic claims
    print("\nStep 1: Generating synthetic claims...")
    claims = generate_claims(n=500)
    print(f"Generated {len(claims)} synthetic claims.")

    # Step 2: Validate claims
    print("\nStep 2: Validating claims...")
    claims = validate_claims(claims)
    print(f"Rule violations: {claims['rule_violation'].sum()}")

    # Step 3: Detect unusual claims
    print("\nStep 3: Detecting anomalies...")
    claims = detect_anomalies(claims)
    print(f"Anomalies detected: {claims['is_anomaly'].sum()}")

    # Step 4: Save reports
    print("\nStep 4: Saving reports...")
    save_report(claims)

    print("\nProject completed successfully!")

if __name__ == "__main__":
    main()

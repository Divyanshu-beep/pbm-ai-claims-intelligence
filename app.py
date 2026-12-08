import streamlit as st
import pandas as pd
from pathlib import Path

# ==========================================

# 1. PAGE CONFIGURATION

# ==========================================

st.set_page_config(
    page_title="PBM AI Claims Intelligence",
    page_icon="📊",
    layout="wide"
)

# ==========================================

# 2. DASHBOARD HEADER

# ==========================================

st.title("PBM AI Claims Intelligence")
st.subheader("Claims Anomaly Detection & Review Dashboard")
st.caption("Demonstration using synthetic PBM claims data")

st.divider()

# ==========================================

# 3. LOAD CSV REPORTS

# ==========================================
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"

ALL_CLAIMS_FILE = OUTPUT_DIR / "analyzed_claims.csv"
FLAGGED_CLAIMS_FILE = OUTPUT_DIR / "flagged_claims.csv"


@st.cache_data
def load_csv(file_path):
    return pd.read_csv(file_path)



if not ALL_CLAIMS_FILE.exists():
    st.error("analyzed_claims.csv not found. Please run main.py first.")
    st.stop()

if not FLAGGED_CLAIMS_FILE.exists():
    st.error("flagged_claims.csv not found. Please run main.py first.")
    st.stop()

claims = load_csv(str(ALL_CLAIMS_FILE))
flagged_claims = load_csv(str(FLAGGED_CLAIMS_FILE))

# ==========================================

# 4. CHECK REQUIRED COLUMNS

# ==========================================

required_columns = [
    "is_anomaly",
    "rule_violation",
    "claim_amount"
]

missing_columns = [
    column for column in required_columns
    if column not in claims.columns
]

if missing_columns:
    st.error(
        "Required columns missing from analyzed_claims.csv: "
        + ", ".join(missing_columns)
        + ". Please run main.py again."
    )
    st.stop()


# Convert CSV boolean values safely.

def to_boolean(series):
    return (
        series.astype(str)
        .str.strip()
        .str.lower()
        .isin(["true", "1", "yes"])
    )


claims["is_anomaly"] = to_boolean(claims["is_anomaly"])
claims["rule_violation"] = to_boolean(claims["rule_violation"])

if "is_anomaly" in flagged_claims.columns:
    flagged_claims["is_anomaly"] = to_boolean(
        flagged_claims["is_anomaly"]
    )

if "rule_violation" in flagged_claims.columns:
    flagged_claims["rule_violation"] = to_boolean(
        flagged_claims["rule_violation"]
    )

# ==========================================

# 5. KEY PERFORMANCE INDICATORS

# ==========================================

total_claims = len(claims)
total_anomalies = int(claims["is_anomaly"].sum())
total_rule_violations = int(claims["rule_violation"].sum())
total_flagged = len(flagged_claims)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    label="Total Claims",
    value=total_claims
)

col2.metric(
    label="AI Anomalies",
    value=total_anomalies
)

col3.metric(
    label="Rule Violations",
    value=total_rule_violations
)

col4.metric(
    label="Flagged for Review",
    value=total_flagged
)

st.divider()

# ==========================================
# 6. FILTER FLAGGED CLAIMS
# ==========================================

st.header("Flagged Claims Review")

if flagged_claims.empty:

    st.success("No claims are currently flagged for review.")

else:

    filter_option = st.selectbox(
        "Select review category",
        [
            "All Flagged Claims",
            "AI Anomalies Only",
            "Rule Violations Only",
            "Both Anomaly and Rule Violation"
        ]
    )

filtered_claims = flagged_claims.copy()

if filter_option == "AI Anomalies Only":

    filtered_claims = filtered_claims[
        filtered_claims["is_anomaly"]
        & ~filtered_claims["rule_violation"]
        ]

elif filter_option == "Rule Violations Only":

    filtered_claims = filtered_claims[
        ~filtered_claims["is_anomaly"]
        & filtered_claims["rule_violation"]
        ]

elif filter_option == "Both Anomaly and Rule Violation":

    filtered_claims = filtered_claims[
        filtered_claims["is_anomaly"]
        & filtered_claims["rule_violation"]
        ]

st.write(
    "Claims displayed:",
    len(filtered_claims)
)

st.dataframe(
    filtered_claims,
    use_container_width=True,
    hide_index=True
)

# ==========================================
# 7. DOWNLOAD FILTERED CLAIMS
# ==========================================

csv_output = filtered_claims.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Flagged Claims CSV",
    data=csv_output,
    file_name="filtered_flagged_claims.csv",
    mime="text/csv"
)

st.divider()

#== == == == == == == == == == == == == == == == == == == == ==
# 8. CLAIMS VISUALIZATION
#== == == == == == == == == == == == == == == == == == == == ==

st.header("Claims Overview")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:

    st.subheader("Normal vs AI Anomalies")

    anomaly_summary = pd.Series(
        {
            "Normal Claims": int(
                (~claims["is_anomaly"]).sum()
            ),
            "AI Anomalies": total_anomalies
        }
    )

st.bar_chart(anomaly_summary)

with chart_col2:

    st.subheader("Claim Amount Distribution")

    st.bar_chart(
        claims["claim_amount"].reset_index(drop=True)
    )

    st.divider()

#== == == == == == == == == == == == == == == == == == == == ==
# 9. VIEW ALL CLAIMS
#== == == == == == == == == == == == == == == == == == == == ==

with st.expander("View All Analyzed Claims"):

    st.dataframe(
        claims,
        use_container_width=True,
        hide_index=True
    )
#== == == == == == == == == == == == == == == == == == == == ==
# 10. FOOTER
#== == == == == == == == == == == == == == == == == == == == ==

st.info(
    "Important: This dashboard uses synthetic demonstration data. "
    "An anomaly is a signal for further review, not proof of fraud. "
    "The model and illustrative validation rules have not been "
    "validated for production PBM use."
)


import streamlit as st
import pandas as pd
from datetime import date
from pathlib import Path

st.set_page_config(page_title="Groww Review Intelligence", layout="wide")

st.title("Groww – Review Intelligence Workflow")
st.caption("Version 2.0 | Preliminary product feedback analysis")
st.markdown("""
<style>
@keyframes pulse {
    0% { opacity: 0.5; transform: scale(0.98); }
    50% { opacity: 1; transform: scale(1.02); }
    100% { opacity: 0.5; transform: scale(0.98); }
}
.analysis-status {
    display: inline-block;
    padding: 8px 16px;
    border-radius: 20px;
    background: #e8f5e9;
    color: #187a35;
    font-weight: 600;
    animation: pulse 2s infinite;
}
</style>
<div class="analysis-status">● Review Intelligence Active</div>
""", unsafe_allow_html=True)
# Load review dataset
file_path = Path("data/reviews.csv")

if not file_path.exists():
    st.error("Reviews CSV not found. Check data/reviews.csv.")
    st.stop()

df = pd.read_csv(file_path)
st.subheader("1. Review Dataset")

st.write(f"Total records: {len(df)}")
st.dataframe(df, use_container_width=True)

# Scope filter
st.subheader("2. Select Product Scope")

areas = df["product_area"].fillna("").str.lower().str.strip()

relevant = df[
    areas.str.contains("f&o|mutual", regex=True)
].copy()

st.write(f"Relevant reviews found: {len(relevant)}")

if relevant.empty:
    st.warning("No Mutual Fund or F&O reviews found.")
    st.stop()

# Theme detection
def detect_themes(text):
    text = str(text).lower()
    themes = []

    if any(word in text for word in ["charge", "charges", "fee", "brokerage"]):
        themes.append("F&O charges and fees")

    if any(word in text for word in ["withdraw", "withdrawal", "money"]):
        themes.append("Withdrawal experience")

    if any(word in text for word in ["lot", "limit", "quantity"]):
        themes.append("F&O trading limits")

    if not themes:
        themes.append("Other product feedback")

    return themes

relevant["detected_themes"] = relevant["review_text"].apply(detect_themes)

theme_counts = {}
for themes in relevant["detected_themes"]:
    for theme in themes:
        theme_counts[theme] = theme_counts.get(theme, 0) + 1

top_themes = sorted(
    theme_counts.items(),
    key=lambda item: item[1],
    reverse=True
)[:3]

st.subheader("3. Review Intelligence")

for theme, count in top_themes:
    st.write(f"**{theme}:** {count} review(s)")

# Find direct charge complaints
charge_reviews = relevant[
    relevant["review_text"].str.contains(
        "charge|charges|fee|brokerage",
        case=False,
        na=False
    )
]

st.subheader("4. Fee Issue Detection")

if not charge_reviews.empty:
    st.warning(
        "Potential issue: Customer dissatisfaction with F&O charges. "
        "The current sample does not establish a recurring misunderstanding."
    )
    for _, row in charge_reviews.iterrows():
        st.write(f"Review {row['review_id']}: {row['review_text']}")
else:
    st.info("No direct fee-related review found.")

# Customer quotes
st.subheader("5. Customer Voice")

for _, row in relevant.head(3).iterrows():
    st.write(f"- {row['review_text']}")

# Product pulse
pulse = f"""# Weekly Product Pulse

**Date:** {date.today()}
**Product:** Groww
**Scope:** Mutual Funds and F&O

## Top Themes
"""

for theme, count in top_themes:
    pulse += f"- {theme}: {count} review(s)\n"

pulse += """
## Key Observation

The available sample contains limited feedback. F&O charges are a
potential concern, but one direct complaint is insufficient to establish
a recurring fee misunderstanding.

## Recommended Actions

1. Review the official F&O pricing information.
2. Improve the visibility of applicable trading charges if needed.
3. Collect more reviews to validate the issue.
"""

st.subheader("6. Generated Product Pulse")
st.markdown(pulse)

fee_explainer = """# Understanding F&O Charges

- Brokerage: Charges applicable under the broker's pricing policy.
- Exchange transaction charges: Charges levied by the exchange.
- STT: Securities Transaction Tax, where applicable.
- GST: Applicable tax on specified services.
- SEBI charges: Applicable regulatory charges.
- Stamp duty: Applicable statutory charge.

Exact charges depend on the transaction and applicable rates.

Official sources:
https://groww.in/pricing/futures-and-options
https://groww.in/help/stocks%2C-f%26o-%26ipo/searchable/how-much-is-the-brokerage

Last checked: 31 December 2026
"""

st.subheader("7. Human Approval")

st.write(
    "Review the generated content before approving any document "
    "update or email draft."
)

approved = st.checkbox(
    "I have reviewed and explicitly approve these outputs."
)

if approved:
    st.success("Approval received for this session.")

    record = f"""
# Approved Product Update

Date: {date.today()}

{pulse}

## Fee Issue

Potential F&O charge dissatisfaction. Evidence is limited.

## Customer Explanation

{fee_explainer}
"""

    email_body = f"""Subject: Weekly Product Pulse + Customer Clarification — F&O charges

{pulse}

Customer Fee Explanation:

{fee_explainer}
"""

    st.download_button(
        "Download Approved Product Update",
        record,
        file_name="approved_product_update.md"
    )

    st.download_button(
        "Download Email Draft",
        email_body,
        file_name="email_draft.txt"
    )

    st.info(
        "Files are generated for download only. No email is sent "
        "and no external document is modified."
    )
else:
    st.info("Approval is pending. No output files are available.")

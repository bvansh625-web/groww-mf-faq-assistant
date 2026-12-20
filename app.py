
import csv
from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="Groww Mutual Fund FAQ Assistant",
    page_icon="📘",
    layout="centered"
)

st.title("📘 Mutual Fund FAQ Assistant")
st.caption("A Groww-inspired product case study | Bandhan Mutual Fund")

st.info(
    "Facts-only educational assistant. No personalised investment advice. "
    "Never enter PAN, Aadhaar, folio numbers, OTPs or bank details."
)

DATA_FILE = Path(__file__).parent / "data" / "faq_knowledge_base.csv"

@st.cache_data
def load_faqs():
    with open(DATA_FILE, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))

try:
    faqs = load_faqs()
except FileNotFoundError:
    st.error("FAQ knowledge base not found. Please check the data folder.")
    st.stop()
except Exception as error:
    st.error(f"Could not load FAQ data: {error}")
    st.stop()

schemes = sorted(set(row["scheme_name"] for row in faqs))

verified_faqs = [
    row for row in faqs
    if row["verification_status"].strip().lower() == "verified"
]

col1, col2, col3 = st.columns(3)

col1.metric("Total FAQs", len(faqs))
col2.metric("Schemes Covered", len(schemes))
col3.metric("Verified FAQs", len(verified_faqs))

st.write("### Available mutual fund schemes")

for scheme in schemes:
    st.write(f"• {scheme}")

st.write("### Try asking")

sample_questions = [
    "What is the risk of ELSS?",
    "What is the benchmark of Flexi Cap?",
    "What is the minimum SIP for Mid Cap?",
    "What is the lock-in period of ELSS?",
    "What is the exit load for Nifty 50?"
]

for sample in sample_questions:
    st.write(f"💡 {sample}")

selected_scheme = st.selectbox(
    "Select a mutual fund scheme",
    ["All schemes"] + schemes
)

with st.form("faq_search_form"):
    question = st.text_input(
        "Your question",
        placeholder="Example: What is the minimum SIP?"
    )

    search_button = st.form_submit_button("Search Answer")

if search_button and question:
    st.write("Searching for your answer...")

def find_topic(text):
    q = text.lower()

    topic_keywords = {
        "Minimum SIP": [
            "sip", "systematic investment",
            "start investing", "start with"
        ],
        "Minimum Investment": [
            "lump sum", "lumpsum",
            "minimum investment", "one time investment"
        ],
        "Riskometer": [
            "risk", "riskometer", "risky",
            "safe", "risk level"
        ],
        "Benchmark": [
            "benchmark", "index", "tracks",
            "tracking", "follows"
        ],
        "Exit Load": [
            "exit load", "redemption charge",
            "withdrawal charge", "withdraw money",
            "withdrawal"
        ],
        "Lock-in": [
            "lock-in", "lock in", "lockin",
            "locked", "withdraw before"
        ],
        "Category": [
            "category", "fund type",
            "scheme type", "what type"
        ]
    }

    for topic, keywords in topic_keywords.items():
        if any(keyword in q for keyword in keywords):
            return topic

    return None


if search_button and question:
    q = question.lower()

    blocked_terms = [
        "pan number", "aadhaar", "otp",
        "account number", "folio number",
        "bank account", "password"
    ]

    advice_terms = [
        "should i buy", "should i sell",
        "should i invest", "which fund is best",
        "recommend a fund", "where should i invest"
    ]

    if any(term in q for term in blocked_terms):
        st.warning(
            "Please do not enter personal or financial account information."
        )

    elif any(term in q for term in advice_terms):
        st.warning(
            "I can explain scheme facts, but I cannot recommend "
            "buying, holding or selling mutual funds."
        )
        st.markdown(
            "[SEBI Investor Education](https://investor.sebi.gov.in/)"
        )

    else:
       
        scheme_aliases = {
            "Bandhan ELSS Tax Saver Fund": ["elss", "tax saver"],
            "Bandhan Flexi Cap Fund": ["flexi cap", "flexicap"],
            "Bandhan Mid Cap Fund": ["mid cap", "midcap"],
            "Bandhan Nifty 50 Index Fund": ["nifty 50", "nifty index"]
        }

        matched_scheme = None

        if selected_scheme != "All schemes":
            matched_scheme = selected_scheme

        else:
            for scheme in schemes:
                aliases = scheme_aliases.get(scheme, [])
                if scheme.lower() in q or any(alias in q for alias in aliases):
                    matched_scheme = scheme
                    break

        topic = find_topic(q)

        if not matched_scheme:
            st.warning(
                "Please include the full Bandhan scheme name in your question."
            )

        elif not topic:
            st.warning(
                "Please ask about the category, benchmark, minimum SIP, "
                "minimum investment, risk level, exit load or lock-in."
            )

        else:
            result = next(
                (
                    row for row in faqs
                    if row["scheme_name"] == matched_scheme
                    and row["topic"].lower() == topic.lower()
                ),
                None
            )

           
            if result:
                st.success("Answer found")

                with st.container(border=True):
                    st.subheader("Your Answer")
                    st.write(result["answer"])

                    st.divider()

                    st.markdown(
                        f"**Source:** [View official source]({result['source_url']})"
                    )

                    st.caption(
                        f"Source date: {result['source_date']}"
                    )

                    st.caption(
                        f"Verification status: {result['verification_status']}"
                    )


                with st.container(border=True):
                    st.subheader("Your Answer")
                    st.write(result["answer"])

                    st.divider()

                    st.markdown(
                        f"**Source:** [View official source]({result['source_url']})"
                    )

                    st.caption(
                        f"Source date: {result['source_date']}"
                    )

                    st.caption(
                        f"Verification status: {result['verification_status']}"
                    )


st.divider()
st.subheader("Was this answer helpful?")

feedback = st.radio(
    "Share your feedback",
    ["Select an option", "Yes", "No"],
    horizontal=True
)

if feedback == "Yes":
    st.success("Thank you for your feedback!")

elif feedback == "No":
    st.info("Thank you. We'll work on improving the answer experience.")

st.caption(
    "Prototype only. This assistant does not connect to Groww accounts, "
    "access portfolios or execute transactions. Always verify current "
    "scheme information with the official AMC."
)
st.divider()

st.caption(
    "Product Case Study | Mutual Fund FAQ Assistant"
)

st.caption(
    "Designed to demonstrate product thinking, "
    "user experience, information retrieval and financial safety."
)

st.caption("Version 1.0")

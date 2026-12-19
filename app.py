
import streamlit as st

st.set_page_config(
    page_title="Groww Mutual Fund FAQ Assistant",
    page_icon="📊",
    layout="centered"
)

st.title("Groww Mutual Fund FAQ Assistant")

st.write(
    "Welcome! Ask questions about mutual funds "
    "and get answers based on official public sources."
)

st.info(
    "This assistant provides factual information only. "
    "It does not provide investment advice."
)

question = st.text_input("Enter your mutual fund question")

if st.button("Submit"):
    if question.strip():
        st.write("Your question:", question)
        st.warning("The FAQ knowledge base will be connected in a later step.")
    else:
        st.warning("Please enter a question.")

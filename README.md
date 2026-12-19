
# Groww Mutual Fund FAQ Assistant

## 1. Project Overview

The Groww Mutual Fund FAQ Assistant is an AI-powered assistant designed to answer common mutual fund questions using verified official public information.

The goal is to help users understand mutual fund concepts, scheme-related information and platform-related FAQs through simple, factual answers with source citations.

## 2. Problem Statement

Investors often struggle to find reliable and understandable answers to mutual fund questions.

This project aims to make official mutual fund information easier to access through a conversational interface.

## 3. Target Users

- Beginner mutual fund investors
- Existing mutual fund investors
- Users looking for basic scheme information
- Users who need help understanding mutual fund terminology

## 4. Technology Stack

- Python
- Streamlit
- Retrieval-Augmented Generation (RAG)
- Large Language Model (LLM)
- GitHub

## 5. Information Sources

The project will use official public information from:

- HDFC Mutual Fund
- Securities and Exchange Board of India (SEBI)
- Association of Mutual Funds in India (AMFI)
- Groww Help Centre

Individual source documents and URLs will be verified before being used in the knowledge base.

## 6. Key Features

- Conversational FAQ interface
- Answers based on official public sources
- Source citations
- Simple and understandable responses
- Protection against unsupported answers
- Investment-advice restrictions

## 7. Product Safety and Disclaimer

This assistant is for educational and informational purposes only.

It does not provide personalised financial advice or recommendations to buy, sell or hold any mutual fund.

Users should verify scheme-related information using the latest official documents.

The assistant will not request sensitive personal information such as PAN, Aadhaar, OTP or bank account details.

## 8. Project Status

Currently in development.

The initial application structure and source tracking file have been created. Knowledge-base integration, RAG functionality, testing and deployment are planned next.

## 9. Repository Structure

```text
groww-mf-faq-assistant/
├── app.py
├── requirements.txt
├── README.md
└── data/
    └── source_list.csv
```

## 10. Future Improvements

- Expand the official information knowledge base
- Implement document retrieval and RAG
- Add source-linked answers
- Improve answer accuracy and safety
- Deploy the application using Streamlit Community Cloud
- Measure answer accuracy and user satisfaction


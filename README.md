
[# Groww Mutual Fund FAQ Assistant](https://groww-mf-faq-assistant-bcpgzy3ooxyslez4clkge5.streamlit.app)

## Application Preview

![Mutual Fund FAQ Assistant Homepage](docs/homepage.png)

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


## 1. Project Overview

The Mutual Fund FAQ Assistant is a Groww-inspired product case study built using Streamlit and Python.

It helps users find factual information about selected Bandhan Mutual Fund schemes through a simple question-and-answer interface.

## 2. Problem Statement

Mutual fund investors often need to search multiple pages to find basic scheme information, such as:

- Minimum SIP amount
- Fund category
- Benchmark
- Risk level
- Exit load
- Lock-in period

This project aims to make this information easier to find through a single, user-friendly interface.

## 3. Target Users

- First-time mutual fund investors
- Existing mutual fund investors
- Users researching mutual fund schemes

## 4. Product Objective

To provide a simple, accessible and source-backed FAQ experience while maintaining financial safety and avoiding personalised investment recommendations.


## 5. Key Features

- Search-based mutual fund FAQ assistant
- Four Bandhan Mutual Fund schemes
- Scheme selection dropdown
- Keyword-based question matching
- FAQ coverage dashboard
- Official source links for answers
- Source dates and verification status
- User feedback interaction
- Financial safety warnings
- Investment-advice restriction

## 6. Product Decisions

| Product Decision | Reason |
|---|---|
| Source-backed answers | Improve transparency and trust |
| Scheme selection dropdown | Simplify user experience |
| Keyword-based matching | Support common question variations |
| Safety restrictions | Avoid personalised investment advice |
| Feedback interaction | Demonstrate a user feedback loop |
| FAQ coverage dashboard | Track available information |

## 7. Success Metrics

The following metrics could be tracked in a production version:

- FAQ answer success rate
- Search-to-answer completion rate
- Helpful feedback percentage
- Unanswered question rate
- Source verification coverage


## 8. Technology Stack

- Python
- Streamlit
- CSV-based FAQ knowledge base
- GitHub
- Streamlit Community Cloud

## 9. Project Structure

```text
groww-mf-faq-assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── disclaimer.txt
│
└── data/
    ├── source_list.csv
    ├── scheme_research.md
    └── faq_knowledge_base.csv
```

## 10. Current Limitations

- Uses predefined FAQ data rather than a live AI model.
- Answers are limited to available knowledge-base entries.
- Does not connect to Groww accounts.
- Does not access investor portfolios.
- Does not execute financial transactions.
- FAQ accuracy depends on source verification and updates.

## 11. Future Improvements

- Semantic search for natural-language questions.
- Automated FAQ updates from official AMC sources.
- Persistent user feedback analytics.
- More mutual fund schemes and AMCs.
- Improved unanswered-question tracking.


## 12. Sample Questions

The assistant supports questions such as:

1. What is the minimum SIP for Bandhan Mid Cap Fund?
2. What is the benchmark of Bandhan Flexi Cap Fund?
3. What is the lock-in period for Bandhan ELSS Tax Saver Fund?
4. What is the risk level of Bandhan Nifty 50 Index Fund?
5. What is the exit load for Bandhan Mid Cap Fund?

Each supported answer is retrieved from the curated FAQ knowledge base and displayed with its source link.

## 13. Data Sources

The project uses publicly available information from:

- Bandhan Mutual Fund official scheme pages.
- Bandhan Mutual Fund factsheets and scheme documents.
- SEBI investor education resources.

The detailed source references are maintained in `data/source_list.csv`.

## 14. Disclaimer

This is an educational product prototype, not an official Groww product or financial advisory service.

It does not provide personalised investment recommendations. Always verify current scheme information using official AMC documents before making financial decisions.

## How to Run Locally

1. Clone this repository.
2. Install the required dependencies:

   `pip install -r requirements.txt`

3. Start the Streamlit application:

   `streamlit run app.py`

The application will open in your browser.

## Version 2.0 — Review Intelligence Workflow

The Version 2.0 prototype analyses a small CSV sample of public Groww app-review excerpts and groups relevant Mutual Fund and F&O feedback into preliminary themes. It highlights potential fee concerns, prepares a weekly product pulse (maximum 250 words), and provides a factual F&O fee explainer with official source links.

### How to run
1. Open the Streamlit demo.
2. Select **Review Intelligence** from the sidebar.
3. Review the CSV, detected themes, fee signal, and generated product pulse.
4. Review the fee explainer and official sources.
5. Select the human approval checkbox to enable downloads of the product update and email draft text.

### Human approval and external actions
The Streamlit checkbox gates downloadable output files only. It does not itself write to Notion or Gmail. For this project demonstration, after explicit approval in ChatGPT, the connected Notion integration appended the structured update to the project page and the connected Gmail integration created an email draft. The email was not sent. Direct Notion and Gmail integration from the Streamlit app is not implemented.

### Fee issue identified
One public review excerpt mentioned high F&O and exchange charges. This is a low-confidence signal from one direct complaint, not proof of recurring fee confusion. The sample contains two F&O-tagged reviews and no confirmed Mutual Fund review. It is a small sample, not a complete export or internal customer data. Review excerpts are shortened summaries, not verbatim quotes. Ratings were not verified and remain blank.

### Animation
The Review Intelligence page includes a subtle pulsing “Review Intelligence Active” status indicator.

## Milestone 2.0 – Workflow Evidence

### Gmail Draft
![Gmail Draft](docs/gmail_draft.png)

### Notion Product Update
[View Approved Product Update](https://app.notion.com/4478bdd71ddd81bd86edefd6ec8d22b3)

Note: The email was created as a draft and was not sent.

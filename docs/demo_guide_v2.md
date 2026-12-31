# Groww Review Intelligence — 3-Minute Demo Guide

## 1. Introduction (30 seconds)

This project extends my Mutual Fund FAQ Assistant into a Review Intelligence workflow.

The goal is to turn public customer-review feedback into structured product insights and customer communication.

## 2. Review Intelligence (45 seconds)

- Open the Review Intelligence page in the Streamlit app.
- Show the sample reviews CSV.
- Explain the Mutual Fund and F&O scope.
- Show the detected themes:
  - F&O charges and fees
  - Withdrawal experience
  - F&O trading limits

The workflow uses preliminary rule-based theme detection, not an AI model.

## 3. Key Insight (30 seconds)

One review excerpt mentioned high F&O and exchange charges.

This is a potential concern, but one complaint is not enough to establish a recurring issue.

The sample contains two F&O-tagged reviews and no confirmed Mutual Fund review.

## 4. Product Pulse and Fee Explainer (45 seconds)

Show the generated weekly product pulse and the factual fee explainer.

Explain that the fee information is based on official Groww sources and should be checked against current published rates.

## 5. Human Approval and MCP Actions (30 seconds)

Show the approval checkbox in Streamlit. It enables downloads of the product update and email draft text.

Separately, after explicit approval in ChatGPT:
- The structured update was appended to the Notion project page.
- A Gmail draft was created.
- No email was sent.

The Streamlit app does not directly trigger those external MCP actions.

## 6. Closing (15 seconds)

The project demonstrates how review signals can be converted into product insights, a customer-facing explanation, and approval-gated communication.

## Important Limitations

- Small public review sample.
- No verified recurring fee confusion.
- No confirmed Mutual Fund review.
- Rule-based analysis rather than AI-powered clustering.
- No direct Notion or Gmail integration inside the Streamlit app.

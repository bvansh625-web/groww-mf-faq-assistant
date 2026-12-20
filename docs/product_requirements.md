# Product Requirements Document (PRD)

## 1. Product Overview

**Product Name:** Mutual Fund FAQ Assistant

**Product Type:** Web-based FAQ application

**Case Study:** Groww-inspired product concept using Bandhan Mutual Fund scheme information.

**Platform:** Streamlit Web Application

## 2. Problem Statement

Mutual fund investors often need to visit multiple pages to find basic scheme information, such as minimum SIP amount, investment requirements, risk level, benchmark, exit load and lock-in period.

Finding this information can be time-consuming, particularly for first-time investors.

## 3. Product Objective

Build a simple, user-friendly FAQ application that helps users find factual mutual fund scheme information quickly, with links to official sources.

The application aims to improve information accessibility without providing personalised investment advice.

## 4. Target Users

- First-time mutual fund investors.
- Existing investors researching mutual fund schemes.
- Users who want quick access to basic scheme information.

## 5. User Stories

1. As a user, I want to select a mutual fund scheme so that I can find information about that specific scheme.
2. As a user, I want to search a question so that I can quickly find an answer.
3. As a user, I want to see official source links so that I can verify the information.
4. As a user, I want to understand the risk level of a scheme before researching it further.
5. As a user, I want to provide feedback so that the FAQ experience can be improved.

## 6. Functional Requirements

- The application must display the four supported Bandhan Mutual Fund schemes.
- Users must be able to select a scheme.
- Users must be able to search predefined FAQs using keywords.
- Answers must display their source links and available verification details.
- The application must identify unsupported or advice-related questions.
- The application must display a financial disclaimer.
- Users must be warned not to enter sensitive personal or financial information.

## 7. Non-Functional Requirements

- Simple and easy-to-use interface.
- Responsive web experience.
- Reliable display of predefined FAQ information.
- Clear source attribution.
- Privacy-conscious user experience.

## 8. Success Metrics

The following are proposed metrics for evaluating the product after user testing. They have not yet been measured.

| Metric | What it measures |
|---|---|
| Answer Success Rate | Percentage of searches that return a relevant answer |
| Search Completion Rate | Percentage of users who find an answer |
| Helpful Feedback Rate | Percentage of positive user feedback |
| Unanswered Question Rate | Percentage of searches without a suitable answer |
| Source Verification Coverage | Percentage of FAQs with verified official sources |

## 9. Acceptance Criteria

- Users can access all four supported schemes.
- Users can search supported FAQ topics.
- Relevant answers display source links.
- Unsupported questions receive an appropriate response.
- Advice-related questions are not answered with personalised recommendations.
- The disclaimer and privacy warning are visible.
- The application works without requiring users to sign in.

## 10. Out of Scope

- Buying or selling mutual funds.
- Accessing Groww user accounts.
- Viewing personal investment portfolios.
- Providing personalised financial advice.
- Real-time portfolio tracking.

## 11. Product Roadmap

### Phase 1 — MVP (Completed)
- Build the FAQ application.
- Add four Bandhan Mutual Fund schemes.
- Implement keyword-based FAQ search.
- Display official source links.
- Add safety and disclaimer messages.
- Deploy the application using Streamlit Community Cloud.

### Phase 2 — Improvements
- Improve keyword matching.
- Add more mutual fund schemes.
- Expand the FAQ knowledge base.
- Improve unanswered-question handling.
- Conduct usability testing with real users.

### Phase 3 — Advanced Features
- Explore semantic search.
- Add persistent feedback analytics.
- Introduce automated source verification.
- Build a product analytics dashboard.

## 12. Risks and Mitigation

| Risk | Mitigation |
|---|---|
| Outdated scheme information | Review official AMC sources regularly |
| Incorrect keyword matching | Test different question variations |
| Unsupported questions | Clearly communicate when an answer is unavailable |
| Users misunderstanding answers as advice | Display financial disclaimers |

## 13. Product Disclaimer

This is an independent product case study and is not an official Groww or Bandhan Mutual Fund application. Information is provided for educational purposes only. Users should verify scheme details using official AMC sources.

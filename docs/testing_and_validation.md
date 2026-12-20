# Product Testing and Validation

## 1. Testing Objective

Validate that the Mutual Fund FAQ Assistant provides relevant answers, displays source links correctly and handles unsupported questions safely.

## 2. Test Scenarios

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC01 | Open the application | Application loads successfully |
| TC02 | Select Bandhan ELSS Tax Saver Fund | Scheme is selected |
| TC03 | Search for minimum SIP | Relevant FAQ answer appears if available |
| TC04 | Search for risk level | Relevant risk information appears if available |
| TC05 | Search for exit load | Relevant answer appears if available |
| TC06 | Enter an unsupported question | Application communicates that no suitable answer is available |
| TC07 | Enter a personalised investment advice question | Application refuses to provide personalised advice |
| TC08 | Review an answer | Source link is displayed where available |
| TC09 | Submit feedback | Feedback response is displayed |
| TC10 | Select All Schemes | Search covers the supported schemes |

## 3. Usability Testing

Proposed usability testing with first-time mutual fund researchers:

- Can users understand the application's purpose?
- Can users select a scheme easily?
- Can users find an answer without assistance?
- Can users identify and open the official source?
- Do users understand that the application does not provide investment advice?

## 4. Validation Approach

- Test each supported scheme.
- Test different keyword variations.
- Verify FAQ answers against official AMC sources.
- Check unsupported and advice-related questions.
- Review the application on desktop and mobile screens.

## 5. Current Testing Status

The application has been deployed and manually tested by the developer.

Formal user testing with external participants and quantitative usability measurement are still pending.

## 6. Future Improvements

- Create a structured test dataset.
- Track unanswered questions.
- Collect persistent user feedback.
- Measure answer success rate.
- Conduct usability testing with real users.

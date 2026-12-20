# Product Flow — Mutual Fund FAQ Assistant

## 1. User Flow Diagram

```mermaid
flowchart TD
    A[Open Application] --> B[Read Disclaimer]
    B --> C[Select Mutual Fund Scheme]
    C --> D[Enter Question]
    D --> E[Click Search Answer]
    E --> F{Relevant FAQ Found?}
    F -->|Yes| G[Display Answer]
    F -->|No| H[Display No Suitable Answer]
    G --> I[Review Official Source]
    H --> J[Try Another Question]
    I --> K[Submit Feedback]
    J --> D
    K --> L[End]
```

## 2. Flow Explanation

| Step | User Action | System Behaviour |
|---|---|---|
| 1 | Opens application | Displays application interface |
| 2 | Reads disclaimer | Communicates product limitations |
| 3 | Selects scheme | Sets the scheme filter |
| 4 | Enters question | Accepts the user's query |
| 5 | Clicks Search Answer | Searches the predefined FAQ dataset |
| 6 | Reviews result | Displays a matching answer or fallback message |
| 7 | Checks source | Provides an official source link where available |
| 8 | Gives feedback | Displays a feedback response |

## 3. Key Decision Point

**Does a relevant FAQ exist?**

- Yes: Display the matching answer and available source information.
- No: Communicate that no suitable answer was found and allow another search.

## 4. Product Experience Goal

Keep the journey simple, transparent and easy to understand while avoiding unsupported financial claims.

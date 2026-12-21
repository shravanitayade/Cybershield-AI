# CyberShield AI — Software Requirements Specification (SRS)

**Project:** CyberShield AI — Explainable Cyber Fraud Detection and Prevention Platform  
**Document version:** 1.0 (initial draft)  
**Status:** Proposed requirements; implementation not yet started  
**Project type:** Final-year engineering major project  

> **Safety note:** CyberShield AI provides a risk estimate, not proof that a URL or message is fraudulent or safe. Users should independently verify important requests.

## 1. Introduction

### 1.1 Purpose

This document defines the initial requirements for CyberShield AI. It explains what the software must do, who it serves, what constraints apply, and how we will verify that the finished application meets its requirements.

### 1.2 Problem statement

Phishing URLs and deceptive text messages may persuade people to share credentials, provide personal information, or send money. People need a simple way to inspect suspicious text or URLs and receive understandable evidence-based warnings.

### 1.3 Proposed solution

CyberShield AI will be a web application where a user pastes a URL or suspicious message, requests an analysis, and receives a risk category, relevant indicators, and advice. The initial system will use separately evaluated machine-learning models for URL and text analysis, coordinated by a backend API.

### 1.4 Scope

**In scope for the minimum viable product (MVP):**
- Submit one URL or one text message for analysis.
- Validate and normalize inputs without automatically browsing a submitted URL.
- Classify submitted URLs and messages using trained baseline models.
- Display a clearly labeled risk assessment and useful explanation.
- Handle invalid inputs and service errors gracefully.
- Collect reproducible model-evaluation results.

**Later milestones (not required for MVP):**
- User accounts and optional scan history.
- OCR to extract text from uploaded screenshots.
- Multilingual text analysis and UPI-related scam patterns.
- Model monitoring and additional threat-intelligence sources.

**Out of scope for the initial release:**
- Guaranteed scam detection, automatic banking checks, live payment monitoring, and autonomous takedown of websites.
- Automatically opening or crawling arbitrary user-submitted URLs.

### 1.5 Intended readers

Developers, project guide, academic evaluators, testers, and future contributors.

## 2. Definitions

| Term | Meaning |
|---|---|
| SRS | Software Requirements Specification: what the system must do and the constraints it must satisfy. |
| Stakeholder | A person or group affected by or interested in the project. |
| Functional requirement | A capability or behavior the system must provide. |
| Non-functional requirement | A quality or constraint, such as security, performance, or usability. |
| MVP | Minimum Viable Product: the smallest useful, testable initial version. |
| API | Application Programming Interface: an agreed way for software components to communicate. |
| ML inference | Using an already trained model to make a prediction for new input. |
| False positive | A benign item incorrectly flagged as suspicious. |
| False negative | A suspicious item incorrectly classified as benign. |
| Acceptance criterion | A testable condition that shows a requirement has been met. |

## 3. Stakeholders and user roles

- **Guest user (MVP):** Submits a URL or a text message and views its analysis.
- **Registered user (later):** Optionally signs in and accesses their saved scan history.
- **Administrator (later):** Reviews system health and model versions; does not automatically see sensitive scan contents.
- **Project developer/tester:** Trains models, tests APIs, evaluates performance, and maintains the application.

## 4. Operating environment and proposed architecture

- **User interface:** Browser-based frontend, planned in React.
- **Application API:** Node.js and Express for validation and request handling.
- **ML inference API:** Python and FastAPI for serving trained models.
- **Persistence:** MongoDB for account metadata and optional scan records in later milestones.
- **Development:** Windows 11, VS Code, Git, and GitHub.
- **Deployment (later):** Containerized services and cloud hosting, subject to budget and feasibility.

**Expected flow:** User -> Frontend -> Express API -> Python model API -> Express API -> Frontend. Storage is added only when needed.

## 5. Functional requirements

Each requirement has a unique ID so we can connect it to implementation and tests later.

| ID | Priority | Requirement | Acceptance criterion |
|---|---|---|---|
| FR-01 | Must (MVP) | The system shall accept a user-entered URL for analysis. | A valid URL can be submitted through the interface and reaches the backend. |
| FR-02 | Must (MVP) | The system shall accept a user-entered text message for analysis. | Non-empty text can be submitted and reaches the backend. |
| FR-03 | Must (MVP) | The backend shall validate input type and length and reject malformed or unsupported input. | Invalid requests receive a clear 4xx response without invoking the ML model. |
| FR-04 | Must (MVP) | The system shall return a URL risk prediction from a trained baseline model. | A valid URL produces a model response containing a label and model version. |
| FR-05 | Must (MVP) | The system shall return a text risk prediction from a trained baseline model. | A valid message produces a model response containing a label and model version. |
| FR-06 | Must (MVP) | The interface shall show a risk category and understandable indicators or limitations. | A sample analysis shows the prediction and an explanation without claiming certainty. |
| FR-07 | Must (MVP) | The system shall handle ML-service failures and timeouts gracefully. | A simulated failure shows a helpful error rather than crashing or presenting a false safe result. |
| FR-08 | Must (MVP) | The project shall document model datasets and evaluation results. | Reproducible experiment notes include data source, split method, precision, recall, and F1-score. |
| FR-09 | Should (later) | Registered users may save and view their own scan history. | A signed-in user can view their own records but not another user's records. |
| FR-10 | Could (later) | The system may extract text from user-uploaded screenshots. | A supported image yields text for review before analysis. |
| FR-11 | Could (later) | The system may support selected additional languages. | Language-specific test cases are evaluated and limitations documented. |

## 6. Non-functional requirements

These are initial engineering targets, not performance claims. They can be revised after prototypes and measurement.

| ID | Category | Requirement / measurable check |
|---|---|---|
| NFR-01 | Security | The server must validate all inputs, limit request size, and apply rate limiting to public endpoints before public deployment. |
| NFR-02 | URL safety | The MVP must not automatically fetch, execute, or open user-supplied URLs. |
| NFR-03 | Privacy | Avoid storing raw scan content by default; if history is introduced, define consent, access control, and deletion behavior. |
| NFR-04 | Reliability | A temporary ML-service outage must return a controlled error response, not a fabricated low-risk result. |
| NFR-05 | Usability | A first-time user should be able to submit a sample URL or message and understand the result without reading technical documentation. |
| NFR-06 | Performance | Set a provisional target of 3 seconds or less for 95% of warm, single-item inference requests under a documented local test load; measure and revise after integration. |
| NFR-07 | Maintainability | Keep UI, application API, model training, and inference code in clearly separated modules. |
| NFR-08 | Reproducibility | Record dependency versions, dataset sources, random seeds, split strategy, training commands, and evaluation metrics. |
| NFR-09 | Accessibility | Use labeled input controls, readable error messages, and keyboard-operable core interactions. |
| NFR-10 | Honest output | Results must state that predictions are estimates, and a low-risk result does not guarantee safety. |

## 7. Main use cases

### UC-01: Analyze a suspicious URL

- **Actor:** Guest user
- **Precondition:** Application and ML service are available.
- **Trigger:** User selects URL scanning and enters a link.
- **Main flow:** (1) User pastes URL. (2) Frontend sends it to backend. (3) Backend validates it and extracts approved features without opening the URL. (4) ML service returns a prediction. (5) UI displays a risk assessment, explanation, and limitations.
- **Alternative flow:** Invalid URL -> validation message. Model unavailable -> controlled error and no risk score.
- **Postcondition:** User receives a result or a clear error; no external website is visited by the MVP.

### UC-02: Analyze a suspicious message

- **Actor:** Guest user
- **Precondition:** Application and text model are available.
- **Trigger:** User selects message scanning and pastes text.
- **Main flow:** (1) User enters text. (2) Backend checks size and type. (3) ML service preprocesses text and predicts. (4) UI shows the result, observed indicators, and guidance.
- **Alternative flow:** Empty or oversized input -> validation error. Model unavailable -> controlled error.
- **Postcondition:** User receives a result or a clear error.

## 8. Data and ML requirements

- Use datasets with known provenance and appropriate permitted use.
- Check for duplicate records, label errors, leakage, and class imbalance.
- Keep training and test sets separate, ideally with leakage-resistant splitting suitable for each dataset.
- Start with interpretable baseline models; add more complex models only if evaluation supports them.
- Report precision, recall, F1-score, confusion matrix, and relevant false-positive/false-negative examples.
- A spam dataset must not automatically be described as ground truth for scams or fraud.
- Record each deployed model's version and any known limitations.

## 9. Constraints, assumptions, and dependencies

- Development is planned on a Windows 11 laptop.
- Budget and cloud service availability are not yet finalized.
- Public datasets may not represent current or India-specific fraud patterns.
- Predictions depend on the quality and representativeness of training data.
- A local model and the cloud-deployed model may have different latency.
- The initial system will not integrate with users' banks, inboxes, or payment accounts.

## 10. Verification and acceptance plan

| Test ID | Requirement IDs | Test description | Expected outcome |
|---|---|---|---|
| T-01 | FR-01, FR-03 | Enter a valid and an invalid URL. | Valid input is accepted; invalid input is rejected clearly. |
| T-02 | FR-02, FR-03 | Enter normal, empty, and excessively long text. | Valid input is accepted; invalid input is rejected. |
| T-03 | FR-04, FR-05 | Run requests against versioned, pre-trained models. | Responses include prediction label and model version. |
| T-04 | FR-06, NFR-10 | Inspect a displayed result. | Clear risk category, explanation, and uncertainty statement are shown. |
| T-05 | FR-07, NFR-04 | Stop the ML service and submit a request. | Graceful error with no misleading risk result. |
| T-06 | FR-08, NFR-08 | Reproduce an evaluation from documented steps. | Recorded metrics and dataset split can be checked. |
| T-07 | NFR-02 | Analyze a URL with outbound network calls disabled. | URL analysis requires no fetch of the target website. |

## 11. Open decisions

- Final maximum input sizes for URLs and messages.
- Whether scan history will be opt-in, and how long records will be retained.
- Which phishing and message datasets meet our use and quality criteria.
- Which model family offers the best measured balance of precision, recall, latency, and interpretability.
- Which cloud provider and hosting configuration fit the budget.

## 12. Change log

| Version | Change | Status |
|---|---|---|
| 1.0 | Initial SRS covering MVP, future features, and acceptance criteria. | Draft |

---

**Next documentation milestone:** Review this draft, resolve open decisions, and create an initial architecture diagram before implementing model training or APIs.

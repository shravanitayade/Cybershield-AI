# CyberShield AI — System Architecture and Design

**Document version:** 0.1  
**Status:** Proposed design; not yet implemented  
**Project:** CyberShield AI — Explainable Cyber Fraud Detection and Prevention Platform

## 1. Purpose

This document explains the initial design of CyberShield AI, its components, how they communicate, and important technical decisions. It complements `docs/SRS.md`: the SRS states **what the system must do**, while this document describes **how we plan to organize the system**.

## 2. Initial scope

The minimum viable product (MVP) will let a guest user submit either a URL or a text message, receive validation feedback, and—when a model is available—see a risk assessment and explanation. Predictions are decision-support signals, **not proof of fraud or safety**.

User accounts, scan history, OCR, multilingual support, and advanced dashboards are later phases.

## 3. High-level architecture

```mermaid
flowchart TD
    U[User using browser] --> F[React frontend]
    F -->|HTTPS / JSON requests| B[Node.js + Express backend]
    B -->|Internal HTTP / JSON| M[Python + FastAPI ML service]
    M --> P[Versioned trained models]
    M -->|Prediction + explanation| B
    B -->|Response / error| F
    B -.->|Later: authorized scan metadata| D[(MongoDB)]
```

**Key:** Solid arrows are the planned MVP request path. Dashed arrow indicates a later phase.

## 4. Component responsibilities

| Component | Main responsibility | What it should not do |
|---|---|---|
| React frontend | Gather input, display validation errors and predictions | Hold private server secrets or make final trust decisions |
| Node.js / Express backend | Validate input, enforce limits, coordinate prediction requests, return consistent responses | Train models for every request |
| Python / FastAPI service | Load trained models, preprocess input consistently, run inference | Manage user accounts or public-facing authorization |
| MongoDB (later) | Store optional authorized account and scan metadata | Store sensitive user input by default without a retention policy |
| Offline training scripts | Clean datasets, train/evaluate models, produce versioned artifacts | Execute during every user scan |

## 5. URL analysis: proposed request flow

1. User pastes a URL and clicks **Analyze URL**.
2. Frontend sends a `POST` request to `/api/v1/scans/url` on the Express backend.
3. Backend validates the URL syntax, length, and request size. In the MVP it **does not visit or fetch the URL**.
4. Backend sends permitted URL features/input to the internal ML service.
5. ML service applies the same preprocessing used during training and predicts a risk category.
6. Backend converts the result into a stable public response, without claiming certainty.
7. Frontend displays risk, available reasons, and recommended caution.
8. If any component fails, the frontend shows a clear error rather than inventing a safe result.

### Example request (proposed, not implemented)

```http
POST /api/v1/scans/url
Content-Type: application/json
```

```json
{"url":"https://example.com/login"}
```

### Example response (illustrative only)

```json
{
  "scanType": "url",
  "riskCategory": "unknown",
  "message": "This is an example response format, not a model prediction.",
  "modelVersion": null,
  "indicators": []
}
```

`example.com` is a documentation example, not a suspicious website. The final response schema will be finalized and tested during implementation.

## 6. Suspicious message analysis

The message workflow follows the same structure, but calls a separate endpoint, proposed as `/api/v1/scans/message`, and a different text classifier. The system must distinguish *spam* from *fraud*; an ordinary spam dataset alone cannot validate fraud-detection claims.

## 7. API and HTTP basics

- **API:** A defined way for software components to communicate.
- **Endpoint:** A specific URL path representing an API operation.
- **HTTP:** The request/response protocol used by web applications.
- **POST:** An HTTP method commonly used to submit data for processing.
- **JSON:** A text format for structured data, commonly exchanged between services.
- **Status code:** A number communicating the outcome, such as `200` success, `400` invalid request, `429` rate limited, or `503` service unavailable.

## 8. Security and privacy principles

- Validate all submitted data on the server; client-side checks are supplementary.
- Do not fetch or automatically visit submitted URLs in the MVP (reduces SSRF risk).
- Apply request-size limits, timeouts, and rate limiting.
- Do not store raw scanned messages or URLs by default; define consent, access, deletion, and retention before adding persistence.
- Keep credentials and secrets in environment variables, never in Git commits.
- Do not expose the internal ML service publicly unless properly protected.
- Avoid labeling a prediction as guaranteed safe, and provide useful errors for service failures.

## 9. Chosen architecture and trade-offs

**Initial choice:** Modular React frontend, Express backend, separate FastAPI ML service, optional MongoDB persistence later.

**Benefits:** Clear separation of responsibilities; Python ML ecosystem; independent model testing; easier to revise UI and backend.

**Costs:** More processes to run; cross-service communication; network failures; slightly more complex deployment than a single application.

**Alternative:** A single FastAPI application could be simpler for a small prototype. We are retaining Node/Express to build on existing backend skills and to practice service integration.

## 10. Planned local development arrangement

- React development server (port determined by chosen tooling, often `5173`).
- Express API (example local port `3000`).
- FastAPI service (example local port `8000`).
- MongoDB introduced only when we implement persistence.

These are **illustrative ports**, not running services. Frontend-to-backend communication will need an explicit development configuration (proxy or allowed origin). The backend-to-ML connection will use a server-side configuration setting.

## 11. Testing the architecture

- Unit tests: input validation, preprocessing, and risk response formatting.
- Integration tests: Express calls FastAPI and handles timeouts/errors.
- Model tests: held-out data, recall, precision, F1, confusion matrix, and possible data leakage.
- Security tests: malformed input, oversized payloads, rate limiting, and unsafe URL handling.
- End-to-end tests: browser input through result/error display.

## 12. Design decisions to revisit

- Final API request/response schemas and error codes.
- Dataset selection and model output calibration.
- Whether to implement accounts and history; consent and retention if implemented.
- Hosting provider, cost, and secret management.
- Whether the extra service boundary remains justified after benchmarking.

## 13. Development status

- GitHub repository: set up.
- README and initial SRS: completed in earlier lessons.
- Architecture: proposed in this document.
- Frontend/backend/ML/database implementation: **not started**.

---

This document should be updated through Git commits as architectural decisions are confirmed.

# CyberShield AI

### An Explainable AI-Powered Cyber Fraud Detection and Prevention Platform

CyberShield AI is a final-year engineering major project aimed at developing an intelligent web application that helps users identify potentially fraudulent URLs and suspicious messages using Machine Learning (ML), Natural Language Processing (NLP), and explainable risk assessment.

**Project Status:** In Development — Foundation Phase

> **Important:** CyberShield AI is a decision-support tool. A low-risk prediction does not guarantee that a website or message is safe.

---

## 1. Problem Statement

Cyber fraud, phishing attacks, impersonation messages, and fraudulent job offers pose serious risks to internet users.

Attackers may create deceptive website links or messages to trick users into sharing sensitive information, making payments, or revealing credentials.

Many users have difficulty identifying these threats using basic visual inspection.

CyberShield AI aims to provide a single platform for analyzing suspicious URLs and text messages, estimating their risk, and explaining the factors that contribute to the assessment.

## 2. Project Objectives

- Develop a web application for analyzing suspicious URLs and messages.
- Train and evaluate Machine Learning models for phishing URL detection.
- Use Natural Language Processing to classify suspicious text.
- Provide understandable explanations for model predictions.
- Store user scan history securely.
- Compare model performance using appropriate evaluation metrics.
- Deploy the application to a cloud environment.

## 3. Planned Features

### Core Features

- **Phishing URL Detection:** Analyze URL-based features to estimate phishing risk.
- **Suspicious Message Analysis:** Examine text messages for scam-related indicators.
- **Risk Assessment:** Display an interpretable risk category and supporting evidence.
- **Scan History:** Allow users to review their previous scans.
- **User Authentication:** Support secure account access where required.
- **Explainable Results:** Show important factors behind predictions.

### Advanced Features (Future Scope)

- Screenshot-based text extraction using OCR.
- Multilingual scam message analysis.
- UPI scam pattern identification from user-provided text.
- Additional threat intelligence integration.
- Model monitoring and performance tracking.

These features are planned and will be implemented incrementally.

## 4. Proposed Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| Frontend | React, HTML, CSS, JavaScript | Build the user interface |
| Backend | Node.js, Express.js | Handle application APIs |
| ML Service | Python, FastAPI | Serve ML predictions |
| Machine Learning | scikit-learn | Train baseline classifiers |
| NLP | TF-IDF and classification algorithms | Analyze text patterns |
| Explainable AI | SHAP (planned) | Interpret predictions |
| Database | MongoDB | Store application data |
| Version Control | Git, GitHub | Track changes |
| Deployment | Docker and cloud hosting (planned) | Run the application online |

The technology stack may evolve based on testing, project needs, and deployment constraints.

## 5. Proposed System Architecture

User
  |
  v
React Frontend
  |
  v
Node.js / Express Backend
  |                  |
  v                  v
Python ML Service   MongoDB Database
  |
  v
Trained ML Models
  |
  v
Prediction and Explanation
  |
  v
Result Displayed to User

The frontend collects input, the backend validates and coordinates requests, and the Python service performs model inference.

## 6. Repository Structure

```text
cybershield-ai/
├── frontend/
├── backend/
├── ml-service/
│   ├── training/
│   └── inference/
├── data/
├── tests/
├── docs/
├── .gitignore
└── README.md
```

### Folder Responsibilities

- `frontend/` — User interface.
- `backend/` — Application API and server-side logic.
- `ml-service/training/` — Data preprocessing, training, and model evaluation.
- `ml-service/inference/` — Loading models and generating predictions.
- `data/` — Dataset documentation and permitted local data.
- `tests/` — Automated testing.
- `docs/` — Technical and academic documentation.

## 7. Machine Learning Approach

The initial project will focus on two classification tasks:

**Task 1: Phishing URL Classification**

Analyze appropriate URL features and compare baseline algorithms such as Logistic Regression and tree-based models.

**Task 2: Suspicious Message Classification**

Use text preprocessing, TF-IDF vectorization, and a supervised classification algorithm to study suspicious message patterns.

Models will be evaluated using metrics such as:

- Precision
- Recall
- F1-score
- Confusion matrix
- Inference latency

We will consider class imbalance, data leakage, and the difference between spam and actual fraud.

No performance claims will be made before controlled experiments.

## 8. Development Roadmap

| Phase | Work | Status |
|---|---|---|
| 1 | Project setup, GitHub, documentation, requirements | In Progress |
| 2 | Dataset research and preprocessing | Planned |
| 3 | ML model development and evaluation | Planned |
| 4 | Backend API and ML service integration | Planned |
| 5 | React frontend and user experience | Planned |
| 6 | Explainability and advanced features | Planned |
| 7 | Testing, security, and evaluation | Planned |
| 8 | Cloud deployment and final documentation | Planned |

## 9. Getting Started

The project is currently in its foundation phase.

### Prerequisites

- Git
- Visual Studio Code
- Node.js
- Python

### Clone the Repository

```bash
git clone https://github.com/shravanitayade/cybershield-ai.git
cd cybershield-ai

Installation commands for the frontend, backend, database, and ML service will be added as those components are developed.

## 10. Security and Privacy Principles

- Do not commit passwords, API keys, or private credentials.
- Validate user input on the server.
- Avoid automatically visiting untrusted URLs.
- Minimize storage of sensitive scanned content.
- Apply appropriate authentication and authorization controls.
- Treat model predictions as risk indicators, not proof of fraud or safety.
- Evaluate false positives and false negatives.

## 11. Testing Strategy

Planned tests include:

- Unit testing
- API integration testing
- Input validation testing
- Machine Learning model evaluation
- Basic security testing
- End-to-end user workflow testing

Actual test results will be documented once implementation begins.

## 12. Project Documentation

Technical documentation, architecture decisions, experiment results, and academic deliverables will be maintained in the `docs/` directory as development progresses.

## 13. Project Scope

**Academic Type:** Final-Year Engineering Major Project

**Current Stage:** Foundation and Documentation

**Development Method:** Incremental development with Git-based version control

---

CyberShield AI is being developed as an educational software engineering and applied machine learning project.


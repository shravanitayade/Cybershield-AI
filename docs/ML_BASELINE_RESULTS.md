# CyberShield AI — SMS Spam Baseline Results

## Objective
Train an initial SMS spam-versus-ham classification baseline.

## Dataset
- Source: UCI SMS Spam Collection
- Original records: 5,572
- Exact duplicate records: 403
- Records after deduplication: 5,169
- Conflicting labels detected: 0

## Data Split
- Method: Stratified random 80/20 split
- Random state: 42
- Training records: 4,135
- Testing records: 1,034

## Model
- Text feature extraction: TF-IDF
- Classifier: Logistic Regression
- Framework: scikit-learn

## Test Results
- Overall accuracy: 96.4%
- Spam precision: 96.1%
- Spam recall: 74.8%
- Spam F1-score: 84.1%

## Confusion Matrix
Rows: Actual ham, spam
Columns: Predicted ham, spam

[[899, 4],
 [33, 98]]

## Observations
- Correctly identified 98 of 131 spam messages.
- Missed 33 spam messages.
- Incorrectly flagged 4 ham messages.
- Model has higher precision than recall for spam.

## Limitations
- This is a spam classifier, not a validated fraud detector.
- A single random test split does not establish real-world reliability.
- Near-duplicate messages and distribution shift need further study.
- Model selection and tuning should use validation data
  rather than repeatedly optimizing against the test set.

## Status
Initial baseline completed. Not approved for production deployment.

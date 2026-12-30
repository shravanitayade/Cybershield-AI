# CyberShield AI — SMS Model Comparison

## Objective
Compare classification algorithms and thresholds
to improve SMS spam detection.

## Dataset
- Source: UCI SMS Spam Collection
- Cleaned records: 5,169
- Original training records: 4,135
- Original test records: 1,034

## Validation Experiment
- Development training: 3,308 messages
- Validation: 827 messages
- Validation ham messages: 723
- Validation spam messages: 104

## Algorithms Compared

| Model | Spam Precision | Spam Recall | Spam F1 |
|---|---:|---:|---:|
| Logistic Regression | 0.986 | 0.654 | 0.786 |
| Multinomial Naive Bayes | 1.000 | 0.471 | 0.641 |

## Logistic Regression Threshold Comparison

| Threshold | Precision | Recall | F1 |
|---|---:|---:|---:|
| 0.30 | 0.956 | 0.827 | 0.887 |
| 0.40 | 0.976 | 0.769 | 0.860 |
| 0.50 | 0.986 | 0.654 | 0.786 |

## Selected Experimental Configuration
- Feature extraction: TF-IDF
- Algorithm: Logistic Regression
- Classification threshold: 0.30

## Reason
Threshold 0.30 achieved the highest spam recall and
F1-score among the tested validation configurations.

## Limitations
- This is SMS spam classification, not verified fraud detection.
- Results are based on one validation split.
- The original test set was already evaluated in Lesson 10.
- Near-duplicates and distribution shift need further investigation.
- Model is not approved for production use.
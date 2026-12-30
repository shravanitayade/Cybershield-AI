from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import precision_score, recall_score, f1_score

# Locate the CyberShield AI project folder.
project_root = Path(__file__).resolve().parents[2]

# Load only the existing training dataset.
train_path = project_root / "data" / "processed" / "sms_train.csv"
df = pd.read_csv(train_path)

# Divide this dataset into training and validation.
dev_train, validation = train_test_split(
    df,
    test_size=0.20,
    random_state=42,
    stratify=df["label"]
)

print("Development training messages:", len(dev_train))
print("Validation messages:", len(validation))

print("\nDevelopment training labels:")
print(dev_train["label"].value_counts())

print("\nValidation labels:")
print(validation["label"].value_counts())

# Messages are inputs (X).
X_dev = dev_train["message"]
X_val = validation["message"]

# Labels are the correct answers (y).
y_dev = dev_train["label"]
y_val = validation["label"]

models = {
    "Logistic Regression": Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("classifier", LogisticRegression(max_iter=1000))
    ]),

    "Naive Bayes": Pipeline([
        ("tfidf", TfidfVectorizer()),
        ("classifier", MultinomialNB())
    ])
}

for name, model in models.items():

    print("\nEvaluating:", name)

    # Learn patterns using development training data.
    model.fit(X_dev, y_dev)

    # Make predictions on validation messages.
    predictions = model.predict(X_val)

    # Calculate metrics for the spam class.
    precision = precision_score(
        y_val, predictions, pos_label="spam"
    )

    recall = recall_score(
        y_val, predictions, pos_label="spam"
    )

    f1 = f1_score(
        y_val, predictions, pos_label="spam"
    )

    print("Spam precision:", round(precision, 3))
    print("Spam recall:", round(recall, 3))
    print("Spam F1-score:", round(f1, 3))

# Use the Logistic Regression model trained above.
logistic_model = models["Logistic Regression"]

# Find the position of the spam class.
spam_index = list(logistic_model.classes_).index("spam")

# Get spam scores for validation messages only.
spam_probabilities = logistic_model.predict_proba(X_val)[:, spam_index]

print("\nLogistic Regression threshold comparison")

for threshold in [0.30, 0.40, 0.50]:

    # Convert scores into spam/ham predictions.
    predictions = [
        "spam" if probability >= threshold else "ham"
        for probability in spam_probabilities
    ]

    precision = precision_score(
        y_val, predictions, pos_label="spam"
    )

    recall = recall_score(
        y_val, predictions, pos_label="spam"
    )

    f1 = f1_score(
        y_val, predictions, pos_label="spam"
    )

    print("\nThreshold:", threshold)
    print("Precision:", round(precision, 3))
    print("Recall:", round(recall, 3))
    print("F1-score:", round(f1, 3))